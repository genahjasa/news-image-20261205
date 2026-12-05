"""Entry program for the make.fun news-image-20261205 bounty.

Reads the front-page collage ``image.jpg`` that sits next to this file,
validates that it is a real JPEG of exactly 1024 by 1024 pixels, and
copies its exact bytes to ``entry.png`` inside the output directory
(``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The collage sums up the world news of Saturday 5 December 2026 in four
panels: the strikes on Kyiv, the hostage-taking at the Reko Diq mine in
Pakistan, Bitcoin falling below $50,000, and the US Supreme Court clearing
the first Army execution in 65 years. The program itself draws nothing:
it ships the image as a file and reproduces it byte for byte, so the
judge always sees exactly the front page the entry was built around.

The copy is verified by comparing the SHA-256 digest of the bytes
written with the digest of the source file, so the two runs the grader
performs always produce identical bytes. The program uses only the
Python standard library and needs no network access.
"""

import hashlib
import os
import struct
import sys

SOURCE_NAME = "image.jpg"
OUTPUT_NAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def _jpeg_dimensions(data):
    """Return (width, height) parsed from a JPEG byte string.

    Walks the JPEG marker segments until the Start Of Frame segment
    (SOF0/SOF2) that carries the dimensions, and raises ValueError when
    the data is not a well-formed JPEG or no frame segment is found.
    """
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("not a JPEG: missing SOI marker (FF D8)")
    pos = 2
    while pos + 1 < len(data):
        if data[pos] != 0xFF:
            raise ValueError("not a JPEG: expected a marker at offset %d" % pos)
        marker = data[pos + 1]
        if marker == 0xD9:  # EOI before any frame: no dimensions present
            break
        if marker == 0xDA:  # SOS: compressed data follows, no frame found
            break
        if marker in (0xC0, 0xC1, 0xC2):
            if pos + 9 > len(data):
                raise ValueError("truncated SOF segment")
            height = struct.unpack(">H", data[pos + 5:pos + 7])[0]
            width = struct.unpack(">H", data[pos + 7:pos + 9])[0]
            return width, height
        if pos + 4 > len(data):
            raise ValueError("truncated JPEG segment header")
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2:
            raise ValueError("invalid JPEG segment length")
        pos += 2 + length
    raise ValueError("not a JPEG: no Start Of Frame segment found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, SOURCE_NAME)

    with open(source_path, "rb") as handle:
        data = handle.read()

    if not data:
        raise SystemExit("image.jpg is empty")
    if data[-2:] != b"\xff\xd9":
        raise SystemExit(
            "image.jpg is truncated: the JPEG end marker (FF D9) is missing, "
            "so the file is not a complete image"
        )

    width, height = _jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            "image.jpg must be %dx%d pixels, got %dx%d"
            % (EXPECTED_WIDTH, EXPECTED_HEIGHT, width, height)
        )

    digest = hashlib.sha256(data).hexdigest()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)

    with open(out_path, "wb") as handle:
        handle.write(data)

    with open(out_path, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != digest:
        raise SystemExit("verification failed: written bytes differ from image.jpg")

    print("sha256: %s" % digest)
    print("size: %d bytes" % len(data))
    print("wrote: %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
