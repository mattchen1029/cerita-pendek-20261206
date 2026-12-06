#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original short story (at most 1000 characters) to
/output/entry.txt for make.fun's "Cerita Pendek Terbaik untuk Animasi AI"
bounty. The story is embedded below so the program is fully
self-contained: it reads nothing from the network, the environment or
any file outside this repository, and it is deterministic.

The story: "Penyapu Bintang" (The Star Sweeper). Every dawn, an old
man sweeps the stars that fell overnight off the tin roofs of Jakarta
and throws them back into the sky — until one small star refuses to go
home, because it has fallen in love with a little girl's laughter.
"""

import os
import sys

STORY = (
    "Setiap fajar, sebelum Jakarta bangun, Pak Darma menyapu "
    "bintang-bintang yang jatuh semalam. Dengan sapu lidi dan ember "
    "kaleng, ia mengumpulkan cahaya yang berceceran di atap-atap seng, "
    "lalu melemparkannya kembali ke langit, satu per satu.\n"
    "\n"
    "Pagi ini, satu bintang menolak pulang. Bintang itu berguling "
    "mengikuti langkahnya, bersembunyi di balik ember, dan berdenyut "
    "seperti jantung kecil setiap kali terdengar tawa dari jendela "
    "lantai dua\u2014tawa Sari, gadis kecil yang tak pernah bisa tidur "
    "sebelum fajar.\n"
    "\n"
    "Pak Darma mengerti. Ia tidak melempar bintang itu ke langit. Ia "
    "memasukkannya ke dalam botol kaca, menggantungkannya di jendela "
    "Sari, dan berkata, \"Simpan dia. Kalau kau takut gelap, dia akan "
    "menyala untukmu.\"\n"
    "\n"
    "Malam itu, untuk pertama kalinya dalam empat puluh tahun, langit "
    "kehilangan satu bintang\u2014dan sebuah jendela kecil bersinar "
    "paling terang di seluruh kota."
)

MAX_CHARS = 1000


def main() -> int:
    text = STORY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"story is {len(text)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back and confirm the file on disk is exactly the story:
    # the gate scores /output/entry.txt, so a silent encoding slip here
    # would cost the entry even though the in-memory text is valid.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != text:
        print("round-trip check failed: file differs from story",
              file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
