# perbandingan-umr-biaya-hidup

Perbandingan UMK dengan biaya hidup bulanan per provinsi: rasio kecukupan, surplus/defisit, peringkat, dan peta interaktif Plotly.

## Struktur Proyek

```
perbandingan-umr-biaya-hidup/
├── .gitignore
├── requirements.txt
├── assets/
├── data/
│   ├── living_cost.csv
│   ├── umk_indonesia.csv
├── src/
│   ├── interactive_map.py
│   ├── ratio_calc.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/ratio_calc.py
python src/interactive_map.py
```

Peta interaktif tersimpan di `assets/umk_interaktif.html`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
