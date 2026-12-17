#!/usr/bin/env python3
"""Add min_os to macOS .app ZIP assets in the public AppCat release index.

AppCat (internal/core/discover.go) reads assets[].min_os to avoid offering a
release that needs a newer macOS than the one running, and keeps the newest
older release that still runs there. The value is the LSMinimumSystemVersion of
the .app inside the ZIP. Only the ZIP's central directory and Info.plist are
fetched, using HTTP range requests.

Usage: appcat_min_os.py <new releases.json> [<previous releases.json>]

Values from the previous index are reused for the same URL and size, so each
asset is read once. An asset that has no readable value gets min_os "" (checked,
no restriction) so it is not read again. Network errors leave the asset without
min_os; the next run retries it.
"""
import json
import plistlib
import re
import sys
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

MIN_OS = re.compile(r"^[0-9]+(\.[0-9]+){0,3}$")
DARWIN_TOKENS = {"macos", "darwin", "osx", "mac"}
CHUNK = 256 * 1024
TIME_BUDGET = 20 * 60
WORKERS = 8


def is_mac_zip(name):
    lower = name.lower()
    tokens = set(re.split(r"[-_. ]", lower))
    return lower.endswith(".zip") and bool(tokens & DARWIN_TOKENS)


class RangeFile:
    """Seekable read-only file over HTTP range requests."""

    def __init__(self, url, size):
        self.url, self.size, self.pos = url, size, 0
        self.cache_start, self.cache = 0, b""
        self.requests = 0

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        base = {0: 0, 1: self.pos, 2: self.size}[whence]
        self.pos = max(0, base + offset)
        return self.pos

    def _fetch(self, start, length):
        end = min(self.size, start + max(length, CHUNK)) - 1
        request = urllib.request.Request(self.url, headers={
            "Range": f"bytes={start}-{end}", "User-Agent": "appcat-release-index"})
        with urllib.request.urlopen(request, timeout=60) as response:
            # Reuse the signed redirect target for the rest of this asset.
            self.url = response.geturl()
            if response.status != 206:
                raise IOError(f"range request returned HTTP {response.status}")
            self.cache_start, self.cache = start, response.read()
        self.requests += 1

    def read(self, n=-1):
        if n is None or n < 0:
            n = self.size - self.pos
        n = min(n, self.size - self.pos)
        if n <= 0:
            return b""
        out = b""
        while n > 0:
            offset = self.pos - self.cache_start
            if not (0 <= offset < len(self.cache)):
                self._fetch(self.pos, n)
                offset = 0
            piece = self.cache[offset:offset + n]
            if not piece:
                raise IOError("short read")
            out += piece
            self.pos += len(piece)
            n -= len(piece)
        return out


def app_info_plist(names):
    """Info.plist of the outermost .app (Foo.app/ or wrapper/Foo.app/)."""
    candidates = []
    for name in names:
        parts = name.split("/")
        if (len(parts) in (3, 4) and parts[-2:] == ["Contents", "Info.plist"]
                and parts[-3].endswith(".app")):
            candidates.append(name)
    return min(candidates, key=len) if candidates else None


def read_min_os(url, size):
    with zipfile.ZipFile(RangeFile(url, size)) as archive:
        path = app_info_plist(archive.namelist())
        if path is None:
            return ""
        info = plistlib.loads(archive.read(path))
    value = str(info.get("LSMinimumSystemVersion", "")).strip()
    return value if MIN_OS.match(value) else ""


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    path = sys.argv[1]
    with open(path, encoding="utf-8") as handle:
        index = json.load(handle)
    known = {}
    if len(sys.argv) == 3:
        try:
            with open(sys.argv[2], encoding="utf-8") as handle:
                previous = json.load(handle)
            for release in previous.get("releases", []):
                for asset in release.get("assets", []):
                    if "min_os" in asset:
                        known[(asset["browser_download_url"], asset["size"])] = asset["min_os"]
        except (OSError, ValueError) as error:
            print(f"previous index not used: {error}", file=sys.stderr)
    pending = []
    for release in index["releases"]:
        for asset in release["assets"]:
            if not is_mac_zip(asset["name"]):
                continue
            key = (asset["browser_download_url"], asset["size"])
            if key in known:
                asset["min_os"] = known[key]
            else:
                pending.append(asset)
    started, read, failed = time.monotonic(), 0, 0

    def work(asset):
        if time.monotonic() - started > TIME_BUDGET:
            return None
        return read_min_os(asset["browser_download_url"], asset["size"])

    with ThreadPoolExecutor(WORKERS) as pool:
        futures = {pool.submit(work, asset): asset for asset in pending}
        for future in as_completed(futures):
            asset = futures[future]
            try:
                value = future.result()
            except (OSError, zipfile.BadZipFile, plistlib.InvalidFileException, ValueError) as error:
                failed += 1
                print(f"{asset['name']}: not read: {error}", file=sys.stderr)
                continue
            if value is None:
                continue
            asset["min_os"] = value
            read += 1
            print(f"{asset['name']}: min_os={value or '(none)'}")
    output = json.dumps(index, ensure_ascii=False, indent=2) + "\n"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(output)
    print(f"min_os: read {read}, known {len(known)}, failed {failed}, left {len(pending) - read - failed}")


if __name__ == "__main__":
    main()
