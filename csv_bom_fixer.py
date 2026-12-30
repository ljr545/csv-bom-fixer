#!/usr/bin/env python3
"""Zero-dependency batch CLI to fix Excel garbled Chinese/Unicode CSV files by converting to UTF-8-BOM."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import List, Tuple


def detect_and_decode(raw: bytes, forced_encoding: str = "auto") -> Tuple[str, str, bool]:
    has_bom = False
    detected = "utf-8"
    payload = raw

    if raw.startswith(b"\xef\xbb\xbf"):
        has_bom = True
        detected = "utf-8"
        payload = raw[3:]
    elif raw.startswith(b"\xff\xfe"):
        has_bom = True
        detected = "utf-16-le"
        payload = raw[2:]
    elif raw.startswith(b"\xfe\xff"):
        has_bom = True
        detected = "utf-16-be"
        payload = raw[2:]

    if forced_encoding and forced_encoding.lower() != "auto":
        return payload.decode(forced_encoding, errors="replace"), forced_encoding, has_bom

    if has_bom:
        return payload.decode(detected, errors="replace"), detected, True

    for enc in ("utf-8", "gb18030", "cp1252"):
        try:
            return raw.decode(enc), enc, False
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace"), "utf-8-replace", False


def encode_csv_bytes(text: str, mode: str = "utf8-bom-crlf") -> bytes:
    clean = text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    if mode == "utf8-nobom-lf":
        return clean.encode("utf-8")
    return b"\xef\xbb\xbf" + clean.replace("\n", "\r\n").encode("utf-8")


def convert_file(src: Path, dst: Path, forced_encoding: str = "auto", mode: str = "utf8-bom-crlf") -> Tuple[str, bool]:
    raw = src.read_bytes()
    text, enc, has_bom = detect_and_decode(raw, forced_encoding=forced_encoding)
    out_bytes = encode_csv_bytes(text, mode=mode)
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(out_bytes)
    return enc, has_bom


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Batch-fix Excel garbled Chinese/Unicode CSV files by converting UTF-8/GB18030/UTF-16 to UTF-8-BOM (zero dependencies)."
    )
    parser.add_argument("input_path", type=Path, help="Input .csv file or directory of .csv files")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output file or output directory (never overwrites originals)")
    parser.add_argument("--encoding", default="auto", help="Force source encoding (e.g. auto, utf-8, gb18030, big5, shift_jis)")
    parser.add_argument("--mode", choices=("utf8-bom-crlf", "utf8-nobom-lf"), default="utf8-bom-crlf", help="Target export format")
    args = parser.parse_args(argv)

    src = args.input_path
    dst = args.output
    if not src.exists():
        print(f"Error: input path not found: {src}", file=sys.stderr)
        return 2

    if src.is_file():
        if src.resolve() == dst.resolve():
            print("Error: output file must differ from input file to keep originals safe.", file=sys.stderr)
            return 2
        enc, has_bom = convert_file(src, dst, forced_encoding=args.encoding, mode=args.mode)
        print(f"OK: {src.name} -> {dst} (detected={enc}, had_bom={has_bom}, mode={args.mode})")
        return 0

    if src.resolve() == dst.resolve():
        print("Error: output directory must differ from input directory to keep originals safe.", file=sys.stderr)
        return 2

    files = sorted(p for p in src.rglob("*.csv") if p.is_file())
    if not files:
        print(f"No .csv files found in {src}")
        return 0

    for f in files:
        rel = f.relative_to(src)
        out_file = dst / rel
        enc, has_bom = convert_file(f, out_file, forced_encoding=args.encoding, mode=args.mode)
        print(f"OK: {rel} (detected={enc}, had_bom={has_bom})")
    print(f"Done: converted {len(files)} CSV file(s) into {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
