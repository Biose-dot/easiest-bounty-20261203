"""Entri make.fun: "The Easiest Bounty in the World".

Menulis tepat satu kata ke /output/entry.txt (atau $MAKEFUN_OUTPUT_DIR/entry.txt).

Turnamen 10 kandidat (satu lawan satu, kriteria juri: satu kata persis,
menghantam dalam satu tarikan napas, bermuatan, segar/tak terduga, berdiri sendiri):
  Babak 1: petrichor > serendipity | limerence > saudade | hiraeth > apricity
           defenestration > zugzwang | numinous > syzygy
  Babak 2: limerence > petrichor | numinous > defenestration | hiraeth (bye)
  Semifinal: limerence > hiraeth
  Final: limerence > numinous

Pemenang: limerence.
Kata yang menamai perasaan yang semua orang pernah rasakan tapi hampir tak
ada yang bisa menamainya: ketertarikan obsesif yang tak disengaja, rindu yang
berdenyut. Bunyinya lembut dan mengalir, maknanya gelap dan berdenyut --
cantik sekaligus mengejutkan, dan jauh dari kata generik seperti "love"
atau "hope" yang akan dipilih semua orang.
"""

import os

WORD = "limerence"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
