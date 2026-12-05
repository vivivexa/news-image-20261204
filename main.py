# Entry program for the make.fun bounty "Sum up 4 December's world news
# in one image" (news-image-20261204), final-edition entry.
#
# The repository carries one finished front page, entry.png: a 1024x1024
# summary of Friday 4 December 2026 built from 31 stories dated to that
# day across six continents. Kyiv's day of mourning for 14 killed leads,
# India's surprise half-point rate hike to 6.00% and Iran's unverified
# Hormuz mine claims follow, and a date-check strip names the 3 December
# stories deliberately left out.
#
# This program only proves the image is a complete PNG inside the
# contest limits (at most 1 MiB, at most 1024 pixels an edge, every
# chunk checksum intact) and then writes the same bytes to the output
# directory. It reads no clock, no network and no randomness, so
# repeated runs agree byte for byte.

import os
import struct
import zlib

SIGNATURE = b"\x89PNG\r\n\x1a\n"
LIMIT_BYTES = 1024 * 1024
LIMIT_EDGE = 1024


def here():
    return os.path.dirname(os.path.abspath(__file__))


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(folder):
        folder = os.path.join(here(), folder)
    return os.path.join(folder, "entry.png")


def load_image():
    with open(os.path.join(here(), "entry.png"), "rb") as handle:
        return handle.read()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_png(data):
    require(data.startswith(SIGNATURE), "entry image is not a PNG")
    require(len(data) <= LIMIT_BYTES, "entry image is larger than 1 MiB")
    offset = len(SIGNATURE)
    seen_image_data = False
    seen_end = False
    first_chunk = True
    while offset + 8 <= len(data):
        (length,) = struct.unpack(">I", data[offset:offset + 4])
        kind = data[offset + 4:offset + 8]
        body = data[offset + 8:offset + 8 + length]
        require(len(body) == length, "entry image has a truncated chunk")
        (checksum,) = struct.unpack(
            ">I", data[offset + 8 + length:offset + 12 + length])
        require(zlib.crc32(kind + body) & 0xFFFFFFFF == checksum,
                "entry image chunk checksum mismatch")
        if first_chunk:
            require(kind == b"IHDR", "first PNG chunk is not IHDR")
            width, height = struct.unpack(">II", body[:8])
            require(0 < width <= LIMIT_EDGE and 0 < height <= LIMIT_EDGE,
                    "entry image dimensions out of range")
        if kind == b"IDAT":
            seen_image_data = True
        offset += 12 + length
        first_chunk = False
        if kind == b"IEND":
            seen_end = True
            break
    require(seen_image_data and seen_end and offset == len(data),
            "entry image is incomplete")


def main():
    image = load_image()
    validate_png(image)
    target = destination()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(image)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
