# Website HMTI — Institut Teknologi dan Bisnis Nobel Indonesia

Website statis multi-halaman: HTML + CSS + JavaScript. Tidak butuh instalasi apa pun,
tinggal dibuka di browser. Data pengurus Periode 2026-2027 sudah diisi sesuai SK.

## Cara membuka di Visual Studio Code
1. Extract folder `hmti-website`, lalu buka foldernya di VS Code (`File > Open Folder`).
2. Install extension **Live Server** (by Ritwick Dey) di VS Code.
3. Klik kanan pada `index.html` → **Open with Live Server**.

⚠️ Jangan pakai tab "Preview" bawaan VS Code — tampilannya akan polos tanpa styling.
Selalu gunakan Live Server atau buka file-nya langsung di Chrome/Edge/Firefox.

## Struktur halaman
```
hmti-website/
├── index.html                # Beranda: logo, ucapan selamat datang, ticker bagian
├── pembina-penasehat.html     # Pembina & Penasehat
├── dpo.html                   # Dewan Pertimbangan Organisasi (DPO)
├── ketua-wakil.html           # Ketua Umum, Wakil, Sekretaris, Bendahara
├── kaderisasi.html            # Dept. Pendidikan dan Kaderisasi
├── litbang.html                # Dept. Litbang
├── humas.html                  # Dept. Humas
├── infokom.html                 # Dept. Infokom
├── danus.html                    # Dept. Kewirausahaan (Dana Usaha)
├── css/style.css               # Semua styling + animasi
├── js/script.js                # Navbar scroll, scroll-reveal, back-to-top
├── generate_site.py            # Script generator — SEMUA data pengurus ada di sini
├── PHOTO_LIST.md               # Daftar nama file foto yang perlu disiapkan
└── assets/
    ├── logo.png                # Logo HMTI (background transparan)
    └── photos/
        ├── placeholder.png     # Foto default kalau file asli belum ada
        └── (taruh foto asli pengurus di sini)
```

## 📸 Cara ganti foto (HANYA lewat kode, sesuai permintaan)
Foto **tidak bisa** diganti dari tampilan browser — ini disengaja supaya data pengurus
tidak bisa diubah sembarangan oleh pengunjung situs. Cara menggantinya:

1. Siapkan foto pengurus dalam format **JPG**, idealnya rasio potret (mis. 3:4).
2. Beri nama file **persis** sesuai daftar di `PHOTO_LIST.md` — misalnya foto Ketua Umum
   harus bernama `ketua.jpg`.
3. Taruh file itu di dalam folder `assets/photos/`.
4. Refresh browser — foto otomatis muncul menggantikan placeholder.

Kalau mau pakai format lain (PNG/WEBP) atau nama file lain, edit langsung atribut
`src="assets/photos/....jpg"` pada tag `<img>` di file HTML terkait.

## 🔁 Kalau mau ubah data pengurus (nama/jabatan/tambah halaman)
Semua data pengurus (nama, jabatan, deskripsi bidang) terkumpul di satu file:
**`generate_site.py`** — edit bagian `PEMBINA`, `PENASEHAT`, `DPO`, `LEADERS`, atau
`DIVISIONS` di bagian atas file, lalu jalankan ulang:
```bash
python3 generate_site.py
```
Semua 9 halaman HTML akan otomatis ditulis ulang dengan data terbaru — kamu tidak perlu
edit HTML satu-satu.

## Link media sosial
Cari `hmti` di `generate_site.py` bagian `SOCIAL_LINKS` untuk ganti link Instagram,
TikTok, dan alamat email ke akun asli HMTI, lalu jalankan ulang generator.
Link ini tampil di sidebar melayang (kanan layar, desktop) dan ikon di footer.

## ✨ Elemen animasi & modern yang ada
- **Latar belakang foto pabrik industri** asli (lisensi bebas pakai, Unsplash) di hero
  beranda & setiap page-header, dengan overlay gradasi gelap.
- **Navbar glassmorphism** — blur transparan begitu halaman di-scroll.
- **Animasi entrance hero** — logo, judul, teks, tombol muncul bertahap (fade-up)
  begitu halaman dibuka.
- **Teks gradient** pada judul "Teknik Industri".
- **Marquee/ticker berjalan** menampilkan daftar bagian organisasi di beranda.
- **Scroll-reveal dengan stagger** — kartu-kartu pengurus muncul satu per satu (bukan
  bersamaan) saat di-scroll ke posisinya.
- **Hover animasi bingkai foto** — miring + membesar halus + foto sedikit zoom saat
  disorot kursor.
- **Sidebar sosial media melayang** (desktop) + ikon sosmed di footer.
- **Tombol kembali ke atas** yang muncul otomatis setelah scroll ke bawah.
- **Divider diagonal** modern antar-section, menggantikan garis lurus biasa.

## Palet warna
| Warna              | Kode Hex   | Kegunaan                        |
|---------------------|-----------|----------------------------------|
| Sky Blue            | `#4FA8D8` | Warna dominan (hero, aksen)     |
| Sky Light           | `#8FD0F0` | Highlight, hover                |
| Navy                | `#0B3C5D` | Header, footer, teks judul      |
| Navy Deep           | `#082A42` | Latar footer                     |
| Orange (Industrial) | `#FF6B35` | Tombol CTA & aksen kontras      |
| Sky Pale            | `#EAF6FC` | Latar belakang halaman          |

Selamat berkarya! 🏭🔧
