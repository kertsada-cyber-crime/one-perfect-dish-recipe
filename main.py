#!/usr/bin/env python3
"""Gado-Gado Betawi — one perfect Indonesian dish.

A small program whose output is a single concrete Indonesian recipe:
the dish, its ingredients with amounts, and clear numbered steps a home
cook can follow. Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Stdlib only, no network, deterministic."""

import os

RECIPE = """GADO-GADO BETAWI — Salad Sayur Jakarta dengan Saus Kacang
Asal: Betawi, Jakarta | Porsi: 4 orang | Waktu: sekitar 45 menit

Kenapa masakan ini: gado-gado adalah pesta kecil di atas piring — sayur
rebus yang masih renyah, telur dan tahu-tempe yang gurih, lontong yang
kenyal, semuanya disatukan saus kacang yang kental, manis-gurih, dan
sedikit pedas. Tidak ada teknik sulit, tidak ada bahan yang susah dicari,
dan begitu saus dituang, aromanya saja sudah membuat lapar.

BAHAN — SAUS KACANG
- 200 g kacang tanah, goreng sampai cokelat keemasan
- 3 siung bawang putih, goreng sebentar
- 3 buah cabai merah keriting (tambah 2 cabai rawit bila suka pedas)
- 1 sdm gula merah, sisir halus
- 1 sdt garam
- 1 sdm air asam jawa
- 250 ml air hangat
- 1 sdm kecap manis

BAHAN — ISI
- 300 g kentang, kupas, potong dadu, rebus sampai empuk
- 150 g kacang panjang, potong 4 cm, rebus 2 menit
- 100 g tauge, seduh air panas 1 menit
- 150 g kol, iris kasar, rebus 1 menit
- 1 buah wortel, iris serong tipis, rebus 2 menit
- 2 butir telur ayam, rebus 10 menit, kupas, belah dua
- 200 g tahu putih, potong dadu, goreng sampai berkulit keemasan
- 150 g tempe, potong dadu, goreng sampai garing
- 2 buah lontong, potong-potong
- 2 sdm bawang merah goreng, untuk taburan
- Kerupuk, secukupnya, untuk pelengkap

LANGKAH
1. Haluskan kacang tanah goreng, bawang putih goreng, dan cabai sampai
   agak kasar — sedikit tekstur membuat saus lebih nikmat daripada yang
   terlalu lembut.
2. Pindahkan ke wajan, tambahkan gula merah, garam, air asam jawa, dan
   air hangat. Masak dengan api kecil sambil terus diaduk sampai saus
   mengental dan mengilap, sekitar 8 menit.
3. Masukkan kecap manis, aduk rata, cicipi: saus yang pas terasa gurih
   dulu, lalu manis, dengan pedas yang datang belakangan. Angkat.
4. Sambil saus dimasak, rebus sayuran satu per satu dalam air mendidih
   yang sudah diberi sedikit garam, lalu tiriskan. Sayur harus matang
   tapi tetap renyah — jangan direbus sampai layu.
5. Tata lontong, kentang, kacang panjang, tauge, kol, dan wortel di
   piring saji. Susun tahu dan tempe goreng di atasnya, lalu telur rebus.
6. Siram saus kacang hangat secara merata sampai semua tertutup tipis
   tapi masih terlihat warna sayurnya.
7. Taburi bawang merah goreng, sajikan segera dengan kerupuk di samping.

Tips: bila saus terlalu kental, encerkan dengan sesendok air hangat;
bila terlalu encer, masak sebentar lagi. Untuk versi lebih ringan,
ganti setengah kacang dengan kacang mete sangrai. Gado-gado paling
nikmat dimakan selagi saus masih hangat.
"""


def main() -> None:
    assert RECIPE.strip(), "recipe must not be empty"
    for section in ("BAHAN", "LANGKAH", "GADO-GADO"):
        assert section in RECIPE, f"missing section {section}"
    steps = [n for n in range(1, 8)
             if any(line.startswith(f"{n}. ") for line in RECIPE.splitlines())]
    assert len(steps) == 7, f"expected 7 steps, got {len(steps)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
