# perbandingan-umr-biaya-hidup

![Language](https://img.shields.io/badge/Language-HTML-E34F26?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Ekonomi%20%26%20UMKM-EC4899?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Perbandingan UMK dengan biaya hidup bulanan per provinsi: rasio kecukupan, surplus/defisit, peringkat, dan peta interaktif Plotly.

![Preview perbandingan-umr-biaya-hidup](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
