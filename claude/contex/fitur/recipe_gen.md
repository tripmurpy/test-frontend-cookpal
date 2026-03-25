name :AI Recipe Generator

baca md ini setiap kali kamu ingin generata code untuk fitur recipe generator .


 AI secara cerdas dan instan merekomendasikan resep masakan lezat hanya berdasarkan ketersediaan sisa bahan yang saat ini ada di kulkas atau dapur pengguna untuk meminimalkan limbah.


 # 📄 Product Requirements Document (PRD)
## Cook With What You Have — AI Recipe Generator
**CookPal · Feature PRD v1.0**

---

| Field | Detail |
|---|---|
| **Feature Name** | Cook With What You Have (AI Recipe Generator) |
| **Product** | CookPal |
| **Document Version** | v1.0 |
| **Status** | 🟡 Draft — Under Review |
| **Author** | Product Team — CookPal |
| **Last Updated** | 2025 |
| **Stakeholders** | Product, Engineering, AI/ML, Design, QA |

---

## 1. Executive Summary

**Cook With What You Have** adalah fitur inti CookPal yang memungkinkan pengguna mendapatkan rekomendasi resep masakan lezat secara instan dan cerdas, hanya berdasarkan bahan-bahan yang saat ini tersedia di dapur atau kulkas mereka. Fitur ini ditenagai oleh AI generatif yang memahami konteks bahan, preferensi pengguna, dan kondisi nutrisi — sehingga meminimalkan food waste sekaligus menghilangkan kebingungan dalam memutuskan menu sehari-hari.

---

## 2. Problem Statement

### 2.1 Masalah yang Diselesaikan

Setiap hari, jutaan orang menghadapi pertanyaan yang sama:

> **"Ada bahan ini di kulkas, mau masak apa ya?"**

Namun hampir selalu, jawaban yang ditemukan tidak relevan karena:

- Resep online mengharuskan bahan tambahan yang tidak dimiliki pengguna
- Pengguna membuang bahan makanan karena tidak tahu cara mengolahnya sebelum kedaluwarsa
- Keputusan memasak memakan waktu dan energi yang tidak perlu (*decision fatigue*)
- Tidak ada sistem yang memahami kombinasi bahan spesifik yang dimiliki pengguna secara real-time

### 2.2 Data & Konteks

- **30–40%** bahan makanan rumah tangga terbuang setiap tahun karena tidak diolah tepat waktu *(FAO, 2023)*
- Rata-rata pengguna menghabiskan **15–20 menit** setiap hari hanya untuk memutuskan menu makan
- **67%** pengguna memasak berhenti menggunakan aplikasi resep karena resep yang disarankan membutuhkan bahan yang tidak mereka miliki

---

## 3. Goals & Success Metrics

### 3.1 Tujuan Bisnis

- Meningkatkan **daily active usage (DAU)** CookPal melalui fitur yang digunakan setiap hari
- Menjadi produk andalan dalam kategori *AI-powered kitchen assistant* di pasar Asia Tenggara
- Mendorong **retensi pengguna** jangka panjang dengan memberikan nilai nyata setiap kali membuka aplikasi

### 3.2 Tujuan Pengguna

- Pengguna dapat memasak makanan lezat tanpa harus membeli bahan tambahan
- Pengguna mengurangi jumlah bahan makanan yang terbuang
- Pengguna merasa lebih percaya diri dan terinspirasi saat memasak

### 3.3 Key Performance Indicators (KPI)

| Metrik | Baseline | Target (3 Bulan) | Target (6 Bulan) |
|---|---|---|---|
| Feature adoption rate | — | 60% DAU | 80% DAU |
| Avg. resep di-generate per user/hari | — | ≥ 2 resep | ≥ 3 resep |
| Recipe satisfaction rating | — | ≥ 4.0 / 5.0 | ≥ 4.3 / 5.0 |
| Food waste reduction (self-reported) | — | 20% | 35% |
| Time-to-first-recipe (onboarding) | — | < 90 detik | < 60 detik |
| 7-day retention (fitur ini) | — | 45% | 60% |

---

## 4. User Personas

### 👩‍🍳 Persona 1 — "Rina, Ibu Rumah Tangga Aktif"
> Usia 32, ibu 2 anak, bekerja part-time dari rumah. Selalu ingin memasak sehat tapi sibuk dan tidak mau membuang bahan sisa.

**Pain points:** Tidak sempat mencari resep, sering beli bahan tapi tidak terpakai.
**Kebutuhan:** Resep cepat, bahan minimal, cocok untuk keluarga.

---

### 🧑‍💼 Persona 2 — "Dimas, Profesional Muda"
> Usia 26, tinggal sendiri di kos/apartemen. Memasak sesekali, sering bingung mau masak apa dari bahan seadanya.

**Pain points:** Kulkas isi setengah-setengah, malas belanja, tidak tahu kombinasi bahan bisa jadi apa.
**Kebutuhan:** Resep simpel, 1 porsi, bisa dibuat dalam 30 menit.

---

### 🌱 Persona 3 — "Anisa, Health-Conscious Millennial"
> Usia 29, aktif di media sosial, peduli dengan gaya hidup sehat dan keberlanjutan lingkungan.

**Pain points:** Sering dapat bahan organik tapi tidak tahu cara mengolahnya secara kreatif.
**Kebutuhan:** Resep bergizi, opsi vegetarian/vegan, info kalori langsung tersedia.

---

## 5. Feature Scope

### 5.1 In Scope (v1.0)

- [x] Input bahan manual oleh pengguna (teks/pilih dari daftar)
- [x] Input bahan melalui scan pantry (integrasi Pantry Tracker)
- [x] AI generate resep berdasarkan bahan yang tersedia
- [x] Tampilan resep lengkap: nama, estimasi waktu, porsi, langkah memasak, info nutrisi dasar
- [x] Filter preferensi: vegetarian, halal, bebas gluten, rendah kalori
- [x] Simpan resep ke favorit
- [x] Rating resep (thumbs up/down + bintang 1–5)
- [x] Regenerate resep (minta saran lain dengan bahan yang sama)
- [x] Integrasi dengan Automatic Shopping List (bahan kurang otomatis masuk daftar belanja)

### 5.2 Out of Scope (v1.0 — Pertimbangkan untuk v2.0)

- [ ] Video step-by-step memasak berbasis AI
- [ ] Deteksi bahan otomatis melalui kamera (computer vision)
- [ ] Rekomendasi berbasis riwayat mood (dijadwalkan di fitur Mood-Based Recipes)
- [ ] Integrasi kalender masak (dijadwalkan di Smart Meal Planner)
- [ ] Mode memasak bersama (multiplayer/shared cooking session)

---

## 6. User Stories & Acceptance Criteria

### US-001 — Input Bahan & Generate Resep

> **Sebagai** pengguna CookPal,
> **Saya ingin** memasukkan daftar bahan yang ada di dapur saya,
> **Agar** saya mendapatkan rekomendasi resep yang bisa saya buat sekarang juga.

**Acceptance Criteria:**

- [ ] Pengguna dapat mengetik nama bahan secara manual (minimum 1 bahan)
- [ ] Sistem mendukung autocomplete dan koreksi typo nama bahan
- [ ] AI menghasilkan minimal 3 rekomendasi resep berbeda dalam < 5 detik
- [ ] Setiap resep menampilkan: nama masakan, waktu memasak, tingkat kesulitan, dan bahan yang digunakan vs. bahan yang diperlukan tambahan

---

### US-002 — Filter & Preferensi Diet

> **Sebagai** pengguna dengan preferensi diet tertentu,
> **Saya ingin** menyaring resep berdasarkan kebutuhan diet saya,
> **Agar** rekomendasi yang muncul relevan dan aman untuk saya konsumsi.

**Acceptance Criteria:**

- [ ] Tersedia filter: vegetarian, vegan, halal, bebas laktosa, bebas gluten, rendah karbohidrat
- [ ] Filter dapat dikombinasikan (multi-select)
- [ ] AI tidak merekomendasikan resep yang mengandung bahan terlarang berdasarkan filter aktif
- [ ] Pengguna dapat menyimpan preferensi diet sebagai default

---

### US-003 — Tampilan Detail Resep

> **Sebagai** pengguna yang ingin memasak,
> **Saya ingin** melihat instruksi memasak yang jelas dan lengkap,
> **Agar** saya bisa mengikuti resep dengan mudah tanpa kebingungan.

**Acceptance Criteria:**

- [ ] Halaman resep menampilkan: foto masakan (AI-generated/stock), bahan lengkap dengan takaran, langkah memasak step-by-step, estimasi waktu total, dan nilai nutrisi (kalori, protein, karbohidrat, lemak)
- [ ] Langkah memasak dapat di-swipe satu per satu dalam mode "Cooking Mode"
- [ ] Ukuran porsi dapat disesuaikan (1x, 2x, 4x) dengan auto-adjust bahan dan takaran

---

### US-004 — Regenerate & Eksplorasi Resep

> **Sebagai** pengguna yang ingin variasi,
> **Saya ingin** meminta resep lain dari bahan yang sama,
> **Agar** saya tidak bosan dengan masakan yang itu-itu saja.

**Acceptance Criteria:**

- [ ] Tombol "Coba Resep Lain" tersedia di halaman hasil
- [ ] AI tidak mengulang resep yang sudah ditampilkan dalam satu sesi
- [ ] Pengguna dapat memberikan feedback teks singkat ("terlalu pedas", "tidak punya wajan") untuk memandu AI regenerate

---

### US-005 — Integrasi Pantry Tracker

> **Sebagai** pengguna yang sudah menggunakan Pantry Tracker,
> **Saya ingin** bahan di inventaris saya otomatis terbaca sebagai input,
> **Agar** saya tidak perlu memasukkan bahan secara manual setiap hari.

**Acceptance Criteria:**

- [ ] Tombol "Gunakan Bahan di Pantry" tersedia di halaman utama fitur
- [ ] Sistem hanya menampilkan bahan yang belum kedaluwarsa
- [ ] Pengguna dapat menghapus atau menambah bahan dari daftar sebelum generate resep
- [ ] Setelah resep dipilih, sistem opsional mengurangi stok bahan di Pantry Tracker

---

## 7. Functional Requirements

### 7.1 AI Engine Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-AI-01 | Model harus mampu memproses kombinasi 1–30 bahan masukan | P0 |
| FR-AI-02 | Response time generate resep ≤ 5 detik (p95) | P0 |
| FR-AI-03 | Output resep harus relevan secara kuliner (bahan kompatibel satu sama lain) | P0 |
| FR-AI-04 | Model mendukung bahan dalam Bahasa Indonesia dan nama lokal (misal: "tempe", "kangkung") | P0 |
| FR-AI-05 | Model mempertimbangkan konteks budaya kuliner Indonesia dan Asia Tenggara | P1 |
| FR-AI-06 | AI dapat menjelaskan substitusi bahan jika bahan tertentu tidak ada | P1 |
| FR-AI-07 | Model dapat diupdate preferensi dari riwayat rating pengguna (personalisasi) | P2 |

### 7.2 Backend Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-BE-01 | API endpoint `POST /recipes/generate` menerima array bahan + filter parameter | P0 |
| FR-BE-02 | Hasil resep di-cache per kombinasi bahan unik selama 24 jam | P1 |
| FR-BE-03 | Rate limiting: maksimum 20 request generate per pengguna per hari (Free plan) | P1 |
| FR-BE-04 | Logging semua input bahan dan output resep untuk model improvement | P1 |
| FR-BE-05 | Sinkronisasi real-time dengan Pantry Tracker API | P1 |

### 7.3 Frontend Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-FE-01 | Input bahan menggunakan tag/chip UI yang mudah ditambah dan dihapus | P0 |
| FR-FE-02 | Loading state dengan animasi yang menarik selama AI memproses | P0 |
| FR-FE-03 | Kartu resep menampilkan preview: thumbnail, nama, waktu, dan badge bahan yang cocok | P0 |
| FR-FE-04 | Cooking Mode: layar penuh, step-by-step, dengan timer terintegrasi | P1 |
| FR-FE-05 | Aksesibilitas: mendukung font besar dan high-contrast mode | P2 |

---

## 8. Non-Functional Requirements

| Kategori | Requirement |
|---|---|
| **Performance** | Latency generate resep ≤ 5 detik untuk 95% request |
| **Availability** | Uptime AI service ≥ 99.5% per bulan |
| **Scalability** | Mampu menangani 10.000 request concurrent saat launch |
| **Security** | Data input bahan pengguna tidak disimpan tanpa consent eksplisit |
| **Privacy** | Pengguna dapat menghapus semua riwayat input bahan dari akun mereka |
| **Localization** | Mendukung Bahasa Indonesia sebagai bahasa utama, English sebagai sekunder |
| **Offline** | Resep yang sudah pernah dibuka dapat diakses offline (cached) |

---

## 9. User Journey & Flowchart

```
┌────────────────────────────────────────────────────────────────┐
│                    COOK WITH WHAT YOU HAVE                     │
│                        User Journey                            │
└────────────────────────────────────────────────────────────────┘

  [Buka CookPal]
       │
       ▼
  [Tap "Cook With What You Have"]
       │
       ├──── Punya Pantry Tracker? ──Yes──► [Auto-load bahan dari Pantry]
       │                                           │
       No                                          ▼
       │                               [Edit / Konfirmasi bahan list]
       ▼                                           │
  [Input bahan manual]                             │
  (ketik / autocomplete)                           │
       │                                           │
       ▼                                           ▼
  [Set filter diet (opsional)]◄──────────────────►[Lanjut]
       │
       ▼
  [Tap "Generate Resep 🍳"]
       │
       ▼
  [AI processing... < 5 detik]
       │
       ▼
  [Tampil 3 rekomendasi resep]
       │
       ├──► [Suka → Buka detail resep]
       │          │
       │          ├──► [Masak sekarang → Cooking Mode]
       │          ├──► [Simpan ke Favorit]
       │          └──► [Bahan kurang → Tambah ke Shopping List]
       │
       └──► [Tidak Suka → Regenerate / Ubah Filter]
```

---

## 10. Design Guidelines & UI Principles

### 10.1 Prinsip Desain

- **Speed-first**: Pengguna harus bisa dari buka app → dapat resep dalam < 90 detik
- **Zero friction input**: Autocomplete, voice input, dan import dari Pantry harus mudah dan cepat
- **Delight in discovery**: Tampilan resep harus menginspirasi, bukan hanya informatif — gunakan foto masakan yang appetizing
- **Trust the AI**: Pengguna harus yakin resep yang disarankan bisa benar-benar dibuat dari bahan mereka

### 10.2 Design Tokens (Referensi)

| Elemen | Spec |
|---|---|
| Primary CTA | `#FF6B35` (CookPal Orange) — tombol Generate |
| Success state | `#4CAF50` (Green) — saat resep berhasil dimuat |
| Card radius | 16px |
| Input chip | Rounded full, removable with × icon |
| Font heading | Poppins SemiBold |
| Font body | Inter Regular |

---

## 11. Technical Architecture (High Level)

```
┌─────────────┐     HTTP/REST      ┌──────────────────┐
│  Mobile App │◄──────────────────►│   CookPal API    │
│  (iOS/Android)│                  │   (Backend)       │
└─────────────┘                   └────────┬─────────┘
                                           │
                          ┌────────────────┼────────────────┐
                          │                │                │
                    ┌─────▼──────┐  ┌──────▼──────┐  ┌────▼──────┐
                    │  AI Engine  │  │  Pantry     │  │ Shopping  │
                    │  (LLM API)  │  │  Tracker DB │  │ List DB   │
                    └────────────┘  └─────────────┘  └───────────┘
```

**Stack yang Direkomendasikan:**

| Layer | Teknologi |
|---|---|
| Mobile | Flutter (iOS & Android) |
| Backend | Node.js / FastAPI |
| AI Engine | OpenAI GPT-4o / Gemini Pro (fine-tuned untuk kuliner Indonesia) |
| Database | PostgreSQL + Redis (caching) |
| CDN / Storage | AWS S3 (foto resep) |

---

## 12. Risks & Mitigations

| # | Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|---|
| R-01 | AI menghasilkan resep tidak masuk akal dari kombinasi bahan ekstrem | Medium | High | Tambahkan validation layer & fallback ke curated recipe database |
| R-02 | Latensi AI > 5 detik saat traffic tinggi | Medium | High | Caching hasil, antrian prioritas, dan rate limiting |
| R-03 | Pengguna memasukkan bahan dengan nama non-standar/typo | High | Medium | NLP preprocessing & fuzzy matching sebelum dikirim ke AI |
| R-04 | Resep tidak sesuai dengan standar halal pengguna Indonesia | Low | Very High | Filter halal wajib aktif by default untuk pasar Indonesia; validasi bahan sensitif |
| R-05 | Pengguna merasa resep yang dihasilkan repetitif setelah beberapa waktu | Medium | Medium | Diversity scoring pada output AI; rotasi resep berbasis riwayat |

---

## 13. Phased Rollout Plan

### Phase 1 — MVP (Minggu 1–6)
- Input bahan manual + generate resep
- Filter diet dasar (vegetarian, halal)
- Tampilan detail resep + langkah memasak
- Save to Favorites

### Phase 2 — Enhancement (Minggu 7–12)
- Integrasi Pantry Tracker
- Cooking Mode (step-by-step fullscreen)
- Rating & feedback resep
- Integrasi dengan Shopping List

### Phase 3 — Intelligence (Minggu 13–20)
- Personalisasi AI berbasis riwayat rating
- Substitusi bahan otomatis
- Voice input untuk bahan
- A/B testing model AI berbeda

### Phase 4 — Scale (Bulan 6+)
- Deteksi bahan via kamera (Computer Vision)
- Community recipes berbasis AI
- Integrasi penuh dengan Mood & Nutrition-Based Recipes

---

## 14. Open Questions

| # | Pertanyaan | Owner | Due |
|---|---|---|---|
| OQ-01 | Apakah AI engine akan dikembangkan in-house atau menggunakan third-party LLM? | CTO | Sprint 1 |
| OQ-02 | Berapa batas maksimal bahan yang bisa diinput dalam satu sesi? | Product + AI | Sprint 1 |
| OQ-03 | Apakah resep yang di-generate disimpan secara permanen di database atau generated on-the-fly setiap saat? | Engineering | Sprint 2 |
| OQ-04 | Bagaimana strategi moderasi konten jika AI menghasilkan resep yang tidak aman secara kesehatan? | Product + Legal | Sprint 2 |
| OQ-05 | Apakah fitur ini memerlukan akun/login atau bisa diakses sebagai guest? | Product | Sprint 1 |

---

## 15. Appendix

### Referensi & Inspirasi
- [FAO Food Waste Statistics, 2023](https://www.fao.org)
- SuperCook — Platform resep berbasis bahan yang tersedia
- Samsung Food — AI-powered recipe personalization
- CookPal Internal Research — User interview Jan 2025 (n=87)

### Glossary

| Term | Definisi |
|---|---|
| **Generate** | Proses AI membuat rekomendasi resep baru berdasarkan input bahan |
| **Pantry Tracker** | Fitur CookPal untuk mencatat inventaris bahan di dapur |
| **Cooking Mode** | Mode layar penuh untuk mengikuti langkah memasak step-by-step |
| **Decision Fatigue** | Kelelahan mental akibat terlalu banyak pilihan yang harus diputuskan |
| **Food Waste** | Pemborosan bahan makanan yang tidak diolah atau dikonsumsi |
| **P0 / P1 / P2** | Priority level: P0 = Must Have, P1 = Should Have, P2 = Nice to Have |

---

*Document ini bersifat living document dan akan diperbarui seiring perkembangan product discovery.*

**CookPal Product Team · PRD v1.0 · Confidential**