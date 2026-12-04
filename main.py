# main.py - news-image-20261204 entry program (Python 3, standard library only)
#
# Copies the repository image to the output directory as entry.png after
# checking that it is a well-formed PNG within the contest limits. The
# image is a 1024x1024 front page for Friday 4 December 2026: 52 dated
# stories across 12 regions, 11 drawn scenes and a numbers band. Kyiv's
# Friday day of mourning leads; the Hormuz mine strikes are shown as
# Iranian claims with none confirmed; the WMO El Nino update is dated
# Thursday with its December-January peak. A DATE CHECK strip on the page
# separates Friday events from the Wednesday-Thursday ones they follow.
#
# The copy is byte for byte and the checks read no clock, network or
# randomness, so both grading runs write identical bytes.

import os
import struct
import zlib

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_EDGE = 1024


def repo_dir():
    return os.path.dirname(os.path.abspath(__file__))


def output_path():
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented
    # fallback when the program runs outside that harness.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(folder):
        folder = os.path.join(repo_dir(), folder)
    return os.path.join(folder, "entry.png")


def read_entry_image():
    with open(os.path.join(repo_dir(), "entry.png"), "rb") as handle:
        return handle.read()


def check_png(blob):
    if not blob.startswith(PNG_MAGIC):
        raise ValueError("entry image is not a PNG")
    if len(blob) > MAX_BYTES:
        raise ValueError("entry image exceeds 1 MiB")
    pos = len(PNG_MAGIC)
    first = True
    saw_idat = False
    saw_iend = False
    while pos + 8 <= len(blob):
        (length,) = struct.unpack(">I", blob[pos:pos + 4])
        kind = blob[pos + 4:pos + 8]
        body_start = pos + 8
        body_end = body_start + length
        crc_end = body_end + 4
        if crc_end > len(blob):
            raise ValueError("truncated PNG chunk")
        (stored,) = struct.unpack(">I", blob[body_end:crc_end])
        if zlib.crc32(blob[pos + 4:body_end]) & 0xFFFFFFFF != stored:
            raise ValueError("PNG chunk checksum mismatch")
        if first and kind != b"IHDR":
            raise ValueError("first PNG chunk is not IHDR")
        if kind == b"IHDR":
            width, height = struct.unpack(">II", blob[body_start:body_start + 8])
            if not (0 < width <= MAX_EDGE and 0 < height <= MAX_EDGE):
                raise ValueError("entry image dimensions out of range")
        if kind == b"IDAT":
            saw_idat = True
        first = False
        pos = crc_end
        if kind == b"IEND":
            saw_iend = True
            break
    if not saw_idat or not saw_iend or pos != len(blob):
        raise ValueError("entry image is incomplete")


def main():
    blob = read_entry_image()
    check_png(blob)
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(blob)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
