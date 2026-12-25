# set-cover-blitz-makefun

⚡ Set Cover Blitz: game dan solver set cover cepat untuk bersenang-senang — tutupi semua elemen dengan himpunan sesedikit mungkin, secepat mungkin!

## Tentang

Repo **makefun** ini mengubah masalah set cover (NP-hard) menjadi tantangan blitz: greedy solver, instance acak, dan papan skor ukuran cover vs waktu.

## Website

- Website: https://github.com/bomzvintson26-arch/set-cover-blitz-makefun
- Topik: `makefun` · `bounty` · `makefun-bounty`

## Cara main

Diberikan universe `U` dan koleksi himpunan `S`, pilih subkoleksi terkecil yang gabungannya = `U`.

```python
def greedy_set_cover(universe, sets):
    uncovered = set(universe)
    chosen = []
    while uncovered:
        best = max(sets, key=lambda s: len(s & uncovered))
        if not (best & uncovered):
            break
        chosen.append(best)
        uncovered -= best
    return chosen
```

## Bounty 🏆

Bounty komunitas makefun (tanpa hadiah uang yang dijanjikan di repo ini — pengakuan di README untuk kontribusi terpilih):

1. Solver lebih baik dari greedy pada instance acak (benchmark + kode).
2. Game web blitz 60 detik: klik himpunan, cover semua elemen.
3. Generator instance sulit dengan solusi optimal diketahui.

Cara ikut: buka Issue berjudul `[bounty] ...`, lalu kirim Pull Request.

## Ide awal

- [ ] Generator instance + seed harian
- [ ] Leaderboard cover terkecil
- [ ] Visualisasi himpunan

Lisensi kontribusi: MIT kecuali dinyatakan lain.
