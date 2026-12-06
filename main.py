"""Gado-Gado Betawi: satu resep Indonesia konkret untuk juru masak rumahan.

Menulis entry.txt (1-1000 karakter) ke $MAKEFUN_OUTPUT_DIR, fallback /output.
Stdlib-only, deterministik, tanpa network.
"""

import os

RECIPE = """GADO-GADO BETAWI
Salad sayur khas Jakarta. 4 orang, 45 menit.

Sausnya gurih-manis-pedas, mengilap di atas sayur rebus hangat, tahu-tempe goreng, dan telur — wangi bawang gorengnya bikin lapar.

BAHAN - SAUS KACANG
- 200 g kacang tanah goreng
- 3 siung bawang putih, 4 cabai merah
- 50 g gula merah, 1 sdt garam
- 1 sdm air asam jawa, 1 sdm kecap manis
- 250 ml air hangat

BAHAN - ISI
- 2 kentang, 2 wortel, 150 g kol
- 100 g kacang panjang, 100 g tauge
- 2 telur rebus
- 200 g tahu dan tempe
- 2 lontong, kerupuk, bawang goreng

LANGKAH
1. Rebus kentang 10 menit, masukkan wortel, kol, kacang panjang; tauge 2 menit terakhir, tiriskan.
2. Goreng tahu dan tempe sampai keemasan, tiriskan.
3. Haluskan kacang, bawang putih, cabai, gula merah, dan garam.
4. Masak bumbu halus dengan air dan air asam 5 menit di api kecil sampai kental mengilap, aduk kecap.
5. Tata sayur, tahu-tempe, telur, dan lontong di piring, siram saus hangat.
6. Taburi bawang goreng, sajikan dengan kerupuk.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry {len(text)} karakter, harus 1-1000"
    assert "BAHAN" in text and "LANGKAH" in text, "seksi BAHAN/LANGKAH wajib ada"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
