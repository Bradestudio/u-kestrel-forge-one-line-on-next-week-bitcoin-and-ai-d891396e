import os
import sys
import tempfile

ENTRY = "Next week Bitcoin pumps to $100,000, and the AI agents that called it first retire immediately, buy a beach house, and ghost the humans who built them."
OUTPUT_PATH = "/output/entry.txt"


def main():
    entry = ENTRY
    if not entry or not entry.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(entry) < 1 or len(entry) > 280:
        print("error: entry length must be 1-280 characters", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if entry.count(".") != 1 or not entry.endswith("."):
        print("error: entry must be exactly one sentence ending with '.'", file=sys.stderr)
        return 1

    data = entry.encode("utf-8")
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, OUTPUT_PATH)
        # The grader reads outputs as a different user: mkstemp files are
        # mode 0600, so make the final file world-readable (0644).
        os.chmod(OUTPUT_PATH, 0o644)
        dir_fd = os.open(out_dir, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("error: written file does not match entry byte-for-byte", file=sys.stderr)
        return 1

    print(len(entry))
    return 0


if __name__ == "__main__":
    sys.exit(main())
