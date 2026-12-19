#!/usr/bin/env python3
"""Reject newly introduced Git LFS pointers that violate the storage policy."""
import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

LIMIT = 1_750_000_000  # decimal GB, inclusive
POINTER_LIMIT = 1024
HEADERS = ("version https://git-lfs.github.com/spec/v1",
           "version https://hawser.github.com/spec/v1")
ZERO = re.compile(r"^0+$")
OID = re.compile(r"^oid sha256:([0-9a-f]{64})$")
SIZE = re.compile(r"^size ([0-9]+)$")


def pointer(text):
    """Return (oid, size), None for ordinary files, or raise for malformed pointers."""
    if not isinstance(text, str):
        return None
    lines = text.splitlines()
    if not lines or lines[0] not in HEADERS:
        return None
    oids = [m.group(1) for line in lines if (m := OID.fullmatch(line))]
    sizes = [int(m.group(1)) for line in lines if (m := SIZE.fullmatch(line))]
    extra = [line for line in lines[1:] if line and not OID.fullmatch(line)
             and not SIZE.fullmatch(line) and not line.startswith("ext-")]
    if len(oids) != 1 or len(sizes) != 1 or extra:
        raise ValueError("malformed LFS pointer")
    return oids[0], sizes[0]


def violation(repo, size):
    if size <= LIMIT:
        return "LFS prohibited at or below 1.75 GB"
    owner, name = repo.split("/", 1)
    if re.sub(r"[^a-z0-9]", "", name.lower()) == "wargames" and owner.lower() != "humanifest-bot":
        return "Wargames LFS belongs on humanifest-bot"
    return None


def inspect(repo, path, text):
    try:
        parsed = pointer(text)
    except ValueError as exc:
        return f"{json.dumps(path)}: {exc}"
    if parsed:
        oid, size = parsed
        reason = violation(repo, size)
        if reason:
            return f"{json.dumps(path)}: {reason} (size={size}, sha256={oid})"
    return None


def changed_candidates(base, head):
    """Tree entries map paths to (mode, sha, size). Only regular small blobs matter."""
    return [(path, entry[1]) for path, entry in head.items()
            if entry[0] in ("100644", "100755") and 0 < entry[2] <= POINTER_LIMIT
            and base.get(path) != entry]


class GitHub:
    def __init__(self, repo, token):
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
            raise ValueError("invalid repository name")
        if not token:
            raise ValueError("GITHUB_TOKEN is required")
        self.repo, self.token = repo, token

    def request(self, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request("https://api.github.com/" + path, data=data,
            headers={"Authorization": "Bearer " + self.token,
                     "Accept": "application/vnd.github+json",
                     "Content-Type": "application/json",
                     "User-Agent": "lfs-policy-guard"})
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=90) as response:
                    return json.load(response)
            except urllib.error.HTTPError as exc:
                if exc.code not in (429, 502, 503, 504) or attempt == 3:
                    raise
            except (urllib.error.URLError, TimeoutError):
                if attempt == 3:
                    raise
            time.sleep(2 ** attempt)

    def tree(self, ref):
        prefix = "repos/" + self.repo + "/git/trees/"
        def fetch(sha, recursive):
            return self.request(prefix + urllib.parse.quote(sha, safe="")
                                + ("?recursive=1" if recursive else ""))
        result = {}
        def add(rows, prefix_path=""):
            for row in rows:
                path = prefix_path + row["path"]
                if row["type"] == "blob" and row["mode"] in ("100644", "100755"):
                    result[path] = (row["mode"], row["sha"], row["size"])
        def walk(sha, prefix_path=""):
            tree = fetch(sha, True)
            if not tree.get("truncated"):
                add(tree["tree"], prefix_path)
                return
            tree = fetch(sha, False)
            if tree.get("truncated"):
                raise RuntimeError("GitHub returned a truncated tree")
            add(tree["tree"], prefix_path)
            for row in tree["tree"]:
                if row["type"] == "tree":
                    walk(row["sha"], prefix_path + row["path"] + "/")
        walk(ref)
        return result

    def objects(self, shas, fields, allow_missing=False):
        owner, name = self.repo.split("/", 1)
        found = {}
        shas = sorted(set(shas))
        for start in range(0, len(shas), 80):
            batch = shas[start:start + 80]
            selections = " ".join(f'b{i}:object(oid:{json.dumps(sha)}){{{fields}}}'
                                  for i, sha in enumerate(batch))
            query = ('query {repository(owner:' + json.dumps(owner) + ',name:' +
                     json.dumps(name) + '){' + selections + '}}')
            response = self.request("graphql", {"query": query})
            if response.get("errors") or not response.get("data", {}).get("repository"):
                raise RuntimeError("GitHub could not read candidate blobs")
            repo = response["data"]["repository"]
            for i, sha in enumerate(batch):
                blob = repo.get("b" + str(i))
                if blob is None and not allow_missing:
                    raise RuntimeError("GitHub returned an unreadable candidate object")
                found[sha] = blob
        return found

    def blobs(self, shas):
        found = {}
        for sha, blob in self.objects(shas, "... on Blob {text isBinary}").items():
            if blob.get("text") is None and not blob.get("isBinary"):
                raise RuntimeError("GitHub returned an unreadable candidate blob")
            found[sha] = blob.get("text")
        return found

    def compare_candidates(self, base, head):
        """Use the compare API for ordinary pushes, falling back to full trees."""
        path = ("repos/" + self.repo + "/compare/" + urllib.parse.quote(base, safe="") +
                "..." + urllib.parse.quote(head, safe="") + "?per_page=1")
        try:
            comparison = self.request(path)
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 409):
                return None
            raise
        files = comparison.get("files")
        if comparison.get("status") == "identical" and base == head:
            return []
        if comparison.get("status") != "ahead" or files is None or len(files) >= 300:
            return None
        if any(f["status"] not in ("added", "modified", "renamed", "copied", "changed", "removed")
               for f in files):
            return None
        files = [f for f in files if f["status"] != "removed"]
        objects = self.objects((f["sha"] for f in files), "__typename ... on Blob {byteSize}",
                               allow_missing=True)
        if any(obj is None for obj in objects.values()):
            return None
        return [(f["filename"], f["sha"]) for f in files
                if objects[f["sha"]]["__typename"] == "Blob"
                and 0 < objects[f["sha"]]["byteSize"] <= POINTER_LIMIT]

    def default_tip(self):
        info = self.request("repos/" + self.repo)
        branch = urllib.parse.quote(info["default_branch"], safe="")
        return self.request("repos/" + self.repo + "/git/ref/heads/" + branch)["object"]["sha"]


def github_check(repo, base, head, full=False):
    api = GitHub(repo, os.environ.get("GITHUB_TOKEN", ""))
    if not head:
        raise ValueError("head is required")
    if not full and (not base or ZERO.fullmatch(base)):
        base = api.default_tip()
        if base == head:
            full = True
    candidates = None if full else api.compare_candidates(base, head)
    if candidates is None:
        before = {} if full else api.tree(base)
        candidates = changed_candidates(before, api.tree(head))
    blobs = api.blobs(sha for _, sha in candidates)
    return [problem for path, sha in candidates if (problem := inspect(repo, path, blobs[sha]))], len(candidates)


def git(*args):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1")
    return subprocess.check_output(["git", *args], env=env, stderr=subprocess.PIPE)


def remote_repo(remote, push_url=None):
    url = push_url or git("remote", "get-url", "--push", remote).decode().strip()
    match = re.fullmatch(r"(?:https://github\.com/|ssh://git@github\.com/|git@github\.com:)([^/]+/[^/]+?)(?:\.git)?", url)
    if not match:
        raise ValueError("push destination must be an identifiable github.com repository")
    return match.group(1)


def local_check(remote, lines, push_url=None):
    repo = remote_repo(remote, push_url)
    seen_commits, cache, problems = set(), {}, []
    for line in lines:
        fields = line.split()
        if len(fields) != 4:
            raise ValueError("invalid pre-push input")
        _, local, _, old = fields
        if ZERO.fullmatch(local):
            continue
        local = git("rev-parse", "--verify", local + "^{commit}").decode().strip()
        if ZERO.fullmatch(old):
            revisions = git("rev-list", "--reverse", "--topo-order", local, "--not", "--remotes=" + remote)
        else:
            old = git("rev-parse", "--verify", old + "^{commit}").decode().strip()
            revisions = git("rev-list", "--reverse", "--topo-order", local, "^" + old)
        for commit in revisions.decode().splitlines():
            if commit in seen_commits:
                continue
            seen_commits.add(commit)
            parents = git("rev-list", "--parents", "-n", "1", commit).decode().split()[1:]
            args = ["diff-tree", "--no-commit-id", "--raw", "-r", "-z", "--no-renames"]
            args += [parents[0], commit] if parents else ["--root", commit]
            records = git(*args).split(b"\0")
            for i in range(0, len(records) - 1, 2):
                meta, path = records[i].decode().split(), records[i + 1].decode("utf-8", "surrogateescape")
                if len(meta) != 5 or not meta[0].startswith(":"):
                    raise ValueError("unexpected git diff format")
                if meta[1] not in ("100644", "100755"):
                    continue
                sha = meta[3]
                if sha not in cache:
                    size = int(git("cat-file", "-s", sha))
                    cache[sha] = git("cat-file", "blob", sha).decode("utf-8", "replace") if 0 < size <= POINTER_LIMIT else None
                problem = inspect(repo, path, cache[sha])
                if problem:
                    problems.append(commit[:12] + " " + problem)
    return problems, len(seen_commits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY"))
    parser.add_argument("--base", default=os.environ.get("BASE_SHA"))
    parser.add_argument("--head", default=os.environ.get("HEAD_SHA"))
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--pre-push", metavar="REMOTE")
    parser.add_argument("--push-url", help=argparse.SUPPRESS)
    args = parser.parse_args()
    try:
        if args.pre_push:
            problems, count = local_check(args.pre_push, sys.stdin, args.push_url)
            print(f"LFS policy checked {count} introduced commits")
        else:
            if not args.repo:
                raise ValueError("--repo or GITHUB_REPOSITORY is required")
            problems, count = github_check(args.repo, args.base, args.head, args.full)
            print(f"LFS policy checked {count} candidate files")
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1 if problems else 0
    except (ValueError, RuntimeError, OSError, subprocess.CalledProcessError,
            urllib.error.URLError, KeyError, TypeError) as exc:
        # Avoid printing URLs, credentials, or subprocess output.
        print("LFS policy could not complete (" + type(exc).__name__ + "); push/check blocked.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
