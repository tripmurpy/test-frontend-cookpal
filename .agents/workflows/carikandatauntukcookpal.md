---
description: Mencari link download data gratis (PDF, DOCX, CSV, HTML, dll) untuk ingredients, nutrition, dan recipes yang bisa diakses publik untuk keperluan CookPal.
---

# /carikandatauntukcookpal — Cari Data Publik untuk CookPal

## Tujuan
Skill ini membantu mencari **link download data gratis dan publik** dalam format PDF, DOCX, CSV, HTML, JSON, XML, dll. Data yang dicari meliputi:
- **Ingredients** (bahan makanan, daftar bahan, food composition)
- **Nutrition** (nutrisi, gizi, kalori, vitamin, mineral)
- **Recipes** (resep masakan, cara memasak)

## Cara Kerja

Ketika command `/carikandatauntukcookpal` dipanggil, lakukan langkah-langkah berikut:

### Step 1: Tanya Kategori Data
Tanyakan ke user kategori apa yang ingin dicari. Berikan pilihan:
1. **Ingredients** — Data bahan makanan, food items, food composition
2. **Nutrition** — Data nutrisi, kalori, vitamin, mineral, gizi
3. **Recipes** — Resep masakan, cooking instructions
4. **Semua** — Cari data untuk ketiga kategori sekaligus

### Step 2: Tanya Preferensi Regional
Tanyakan preferensi regional:
1. **Indonesia** — Data makanan & gizi khas Indonesia
2. **Global / International** — Data dari sumber internasional (USDA, FAO, dll)
3. **Keduanya** — Data Indonesia + International

### Step 3: Cari dan Kompilasi Data
Gunakan `search_web` untuk mencari sumber data yang gratis dan bisa diakses publik. Gunakan query yang spesifik per kategori.

#### Query untuk Ingredients:
- "free food ingredients dataset download CSV"
- "food composition database download PDF"
- "USDA food data central download"
- "Indonesian food composition table download"
- "daftar bahan makanan Indonesia download PDF"
- "FooDB food ingredient database download"
- "Open Food Facts data export download"

#### Query untuk Nutrition:
- "free nutrition dataset download CSV PDF"
- "USDA nutrient database download"
- "nutrition facts database free download"
- "tabel komposisi pangan Indonesia TKPI download"
- "FAO food composition database download"
- "nutritionvalue.org data download"
- "MyFitnessPal nutrition data API"

#### Query untuk Recipes:
- "free recipe dataset download CSV JSON"
- "open source recipe database download"
- "RecipeNLG dataset download"
- "cooking recipe dataset Kaggle download"
- "resep masakan Indonesia dataset download"
- "recipe1M dataset download"
- "food.com recipe dataset download"

### Step 4: Validasi dan Filter
Untuk setiap sumber yang ditemukan, validasi:
- [ ] Apakah benar-benar gratis?
- [ ] Apakah bisa diakses publik tanpa login wajib?
- [ ] Apakah format file sesuai (PDF, CSV, DOCX, HTML, JSON, XML)?
- [ ] Apakah data masih aktif/tersedia (bukan link mati)?
- [ ] Apakah ada lisensi yang memperbolehkan penggunaan?

### Step 5: Presentasikan Hasil
Tampilkan hasil dalam format tabel yang rapi per kategori. Gunakan format berikut:

```markdown
## 📦 Hasil Pencarian Data CookPal

### 🥬 INGREDIENTS
| No | Nama Sumber | Format | Ukuran | Deskripsi | Link Download | Lisensi |
|----|------------|--------|--------|-----------|--------------|---------|
| 1  | ...        | CSV    | ~50MB  | ...       | [Download]() | CC-BY   |

### 🥗 NUTRITION
| No | Nama Sumber | Format | Ukuran | Deskripsi | Link Download | Lisensi |
|----|------------|--------|--------|-----------|--------------|---------|
| 1  | ...        | CSV    | ~30MB  | ...       | [Download]() | Public  |

### 🍳 RECIPES
| No | Nama Sumber | Format | Ukuran | Deskripsi | Link Download | Lisensi |
|----|------------|--------|--------|-----------|--------------|---------|
| 1  | ...        | JSON   | ~1GB   | ...       | [Download]() | CC-BY   |
```

### Step 6: Simpan Hasil
Simpan hasil pencarian sebagai artifact di:
`doc/data-sources/YYYY-MM-DD-data-sources.md`

Dan buat juga ringkasan di:
`data/README.md`

---

## 🌐 Sumber Data Terpercaya (Referensi Utama)

Berikut daftar sumber data yang sudah terverifikasi gratis dan publik. SELALU mulai pencarian dari sumber-sumber ini:

### Ingredients & Food Composition
1. **USDA FoodData Central** — https://fdc.nal.usda.gov/download-datasets
   - Format: CSV, JSON
   - Deskripsi: Database makanan terlengkap dari USDA, 300K+ food items
   - Lisensi: Public Domain

2. **Open Food Facts** — https://world.openfoodfacts.org/data
   - Format: CSV, JSON, MongoDB dump
   - Deskripsi: Database produk makanan crowdsourced, 3M+ produk
   - Lisensi: ODbL (Open Database License)

3. **FooDB** — https://foodb.ca/downloads
   - Format: CSV
   - Deskripsi: Database komprehensif komponen kimia makanan
   - Lisensi: CC-BY-NC 4.0

4. **TKPI (Tabel Komposisi Pangan Indonesia)** — Cari di Kemenkes RI
   - Format: PDF
   - Deskripsi: Data komposisi pangan khas Indonesia
   - Lisensi: Pemerintah Indonesia (publik)

### Nutrition
5. **USDA National Nutrient Database (SR Legacy)** — https://fdc.nal.usda.gov/download-datasets
   - Format: CSV
   - Deskripsi: Data nutrisi per 100g untuk 7.000+ makanan
   - Lisensi: Public Domain

6. **FAO/INFOODS Food Composition Database** — https://www.fao.org/infoods/infoods/tables-and-databases/en/
   - Format: PDF, Excel
   - Deskripsi: Database nutrisi dari berbagai negara
   - Lisensi: FAO Open Access

7. **Nutrient Data Laboratory** — https://www.ars.usda.gov/northeast-area/beltsville-md-bhnrc/beltsville-human-nutrition-research-center/
   - Format: Various
   - Deskripsi: Data nutrisi dari riset USDA
   - Lisensi: Public Domain

### Recipes
8. **RecipeNLG** — https://recipenlg.cs.put.poznan.pl/
   - Format: CSV
   - Deskripsi: 2.2M resep untuk NLP research
   - Lisensi: Research / Academic

9. **Food.com Recipes (Kaggle)** — https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions
   - Format: CSV
   - Deskripsi: 230K+ resep dengan rating dan review
   - Lisensi: CC0 Public Domain

10. **Recipe1M+** — http://pic2recipe.csail.mit.edu/
    - Format: JSON
    - Deskripsi: 1M+ resep dengan gambar
    - Lisensi: Research / Academic

11. **Epicurious Recipes (Kaggle)** — https://www.kaggle.com/datasets/hugodarwood/epirecipes
    - Format: CSV
    - Deskripsi: 20K+ resep dengan nutrisi
    - Lisensi: CC0 Public Domain

12. **Indian Food Dataset (Kaggle)** — https://www.kaggle.com/datasets/nehaprabhavalkar/indian-food-101
    - Format: CSV
    - Deskripsi: 255 resep masakan India
    - Lisensi: CC0 Public Domain

13. **Cookpad Open Data** — Cari di developer.cookpad.com
    - Format: JSON
    - Deskripsi: Resep dari platform Cookpad
    - Lisensi: Varies

14. **Resep Masakan Indonesia (GitHub)** — Cari di github.com dengan keyword "resep masakan indonesia dataset"
    - Format: JSON, CSV
    - Deskripsi: Kumpulan resep Indonesia dari berbagai kontributor
    - Lisensi: Varies


15. cari dari web scrib . 


---

## Tips Penggunaan
- Untuk data besar (>100MB), sarankan user download manual dan taruh di folder `data/`
- Untuk data kecil (<100MB), bisa bantu download langsung jika user mau
- Selalu cek tanggal terakhir update dataset
- Prioritaskan data dengan lisensi terbuka (CC0, Public Domain, ODbL)
- Untuk data Indonesia, TKPI dari Kemenkes adalah sumber paling otoritatif