"""Apply Solo Crisis English v1.0-rc1 to a Japanese 1M disc dump.

Place the release .xdelta beside this script and install xdelta3 on PATH.
The original files stay in place. A sibling folder holds the English disc.
"""

import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


BASE = "Solo Crisis (Japan) (1M)"
PATCH = Path(__file__).resolve().with_name("Solo-Crisis-English-v1.0-rc1.xdelta")
PATCH_SHA = "31b06e75e89204ece778ce13ce74a87ef6e24366574bc15bf97f629d4bb8ce8a"
SOURCE = "08af7244e94ed5659047b6d95500745c535ac0c06d7924578706d030f5767016"
TARGET = "2611f5de6a9a631baf1a0af4d68f92ec3ccc26ea0d2efb1724f9c719cf6f6c98"
AUDIO = "865c567214bc3e10ede3e02360202bd36f06ffe3089b75c840ace4b3596a0a87"
CUE = "6611e675cecd2e60dbe6312f6114a88d69b1a6b06fc11b5078681aac5b6733fb"


def verify(path, expected):
    if not path.is_file():
        raise SystemExit(f"Missing file at {path}")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if digest.hexdigest() != expected:
        raise SystemExit(
            f"SHA-256 mismatch for {path.name}.\n"
            f"Expected {expected}\nReceived {digest.hexdigest()}"
        )


def check_destination(path):
    if path.exists() or path.is_symlink():
        raise SystemExit(f"Move or rename the existing destination first.\n{path}")


def install(source):
    if not source.is_dir():
        raise SystemExit("Please supply the folder containing both BIN files and the CUE.")
    output = source.parent / "Solo Crisis English"
    check_destination(output)
    data = source / f"{BASE} (Track 1).bin"
    audio = source / f"{BASE} (Track 2).bin"
    cue = source / f"{BASE}.cue"

    print("Checking the patch and all three disc files...")
    verify(PATCH, PATCH_SHA)
    verify(data, SOURCE)
    verify(audio, AUDIO)
    verify(cue, CUE)
    tool = shutil.which("xdelta3")
    if not tool:
        raise SystemExit("Install xdelta3 and add it to PATH, then try again.")

    print("Patching Track 1 and checking the English disc...")
    with tempfile.TemporaryDirectory(dir=source.parent) as tmp:
        stage = Path(tmp) / output.name
        stage.mkdir()
        target = stage / data.name
        env = os.environ.copy()
        env.pop("XDELTA", None)
        subprocess.run([tool, "-d", "-s", data, PATCH, target], env=env, check=True)
        verify(target, TARGET)
        verify(shutil.copyfile(audio, stage / audio.name), AUDIO)
        launch = stage / "Solo Crisis - English test.cue"
        verify(shutil.copyfile(cue, launch), CUE)
        check_destination(output)
        stage.rename(output)
    print("Verified. Open", output / launch.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="folder containing the Japanese 1M dump")
    args = parser.parse_args()
    try:
        install(args.source.expanduser().resolve())
    except subprocess.CalledProcessError as error:
        raise SystemExit(f"xdelta3 failed with exit code {error.returncode}.") from None
    except OSError as error:
        raise SystemExit(f"Installation failed. {error}") from None


if __name__ == "__main__":
    main()
