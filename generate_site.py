#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generator halaman website HMTI - Institut Teknologi dan Bisnis Nobel Indonesia
Periode 2026-2027. Membangun seluruh file .html dari data terstruktur supaya
konsisten. Foto anggota HANYA bisa diganti lewat kode (edit src / timpa file
di assets/photos/), tidak ada lagi fitur upload dari browser.
"""

import os

BASE = os.path.dirname(os.path.abspath(__file__))

PERIODE = "2026 - 2027"

# ---------------------------------------------------------------------------
# DATA PENGURUS (sesuai SK / daftar nama pengurus)
# ---------------------------------------------------------------------------

PEMBINA = {"id": "pembina", "name": "Leyla Khairunnisa Rifai, S.T., M.T."}

PENASEHAT = [
    {"id": "penasehat-1", "name": "Ir. H. Januar Kulsaputro, S.T., M.T."},
    {"id": "penasehat-2", "name": "Gloria Natalia Christina Siahaan, S.T., M.T."},
    {"id": "penasehat-3", "name": "Mujaddid, S.T., M.T."},
]

DPO = [
    {"id": "dpo-1", "name": "Frengky Pamanda"},
    {"id": "dpo-2", "name": "Nurwindy Yanasim"},
    {"id": "dpo-3", "name": "Viner Armada Alinan"},
    {"id": "dpo-4", "name": "Muh Hidayat"},
    {"id": "dpo-5", "name": "Fadil Fahri"},
    {"id": "dpo-6", "name": "Faiz Fitrawan"},
]

LEADERS = [
    {"id": "ketua", "role": "Ketua Umum", "name": "Muhammad Syukur"},
    {"id": "wakil", "role": "Wakil Ketua", "name": "Sukma Melati"},
    {"id": "sekretaris", "role": "Sekretaris", "name": "Agus Malombasi Yusran"},
    {"id": "bendahara", "role": "Bendahara", "name": "Jelita Gustia Jafar"},
]

DIVISIONS = {
    "kaderisasi": {
        "title": "Dept. Pendidikan dan Kaderisasi",
        "short": "Kaderisasi",
        "desc": "Bertanggung jawab atas pembinaan, pendidikan, dan regenerasi anggota HMTI.",
        "koordinator": "Muhammad Farchan Batary",
        "anggota": ["Esha Adila Fauziah", "Nurismi Ashari", "Muh. Abdhillah Manaf", "Muhammad Mahendra"],
    },
    "litbang": {
        "title": "Dept. Litbang (Penelitian dan Pengembangan)",
        "short": "Litbang",
        "desc": "Bertanggung jawab atas penelitian, pengembangan keilmuan, dan inovasi program kerja HMTI.",
        "koordinator": "Muhammad Syahrul",
        "anggota": ["Nur Inzani Mutmainna", "Bintang Dwi Andi Rukka", "Nasila Amanda", "Wahyu Nur Ihwan"],
    },
    "humas": {
        "title": "Dept. Humas (Hubungan Masyarakat)",
        "short": "Humas",
        "desc": "Bertanggung jawab menjalin hubungan dengan mahasiswa, alumni, industri, dan pihak eksternal.",
        "koordinator": "Ical",
        "anggota": ["Muh. Biyandra Ramadhana", "Malik Suud S.", "Nur Indah Sariputri", "Nurul Hikmah"],
    },
    "infokom": {
        "title": "Dept. Infokom (Informasi dan Komunikasi)",
        "short": "Infokom",
        "desc": "Bertanggung jawab atas informasi, publikasi, media sosial, dan komunikasi organisasi.",
        "koordinator": "Muhammad Hasyim Musadi",
        "anggota": ["Muh Isnan Hartono", "Muhammad Lukman", "Fitriana Sudirman", "Annisa Nur Muslimah"],
    },
    "danus": {
        "title": "Dept. Kewirausahaan (Dana Usaha)",
        "short": "Dana Usaha",
        "desc": "Bertanggung jawab atas pengelolaan usaha, penggalangan dana, dan kemandirian finansial organisasi.",
        "koordinator": "Muhlisa Deden",
        "anggota": ["Siti Hasyifa Nurul Maulidyah", "Adibul Hadi Muhlis", "Andini Febrianti", "Ela Anugrah"],
    },
}

NAV_ITEMS = [
    ("index.html", "Beranda"),
    ("pembina-penasehat.html", "Pembina & Penasehat"),
    ("dpo.html", "DPO"),
    ("ketua-wakil.html", "Ketua & Wakil"),
    ("kaderisasi.html", "Kaderisasi"),
    ("litbang.html", "Litbang"),
    ("humas.html", "Humas"),
    ("infokom.html", "Infokom"),
    ("danus.html", "Dana Usaha"),
]

SOCIAL_ICONS = {
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.5 2h-3v13.5a2.5 2.5 0 1 1-2.5-2.5c.17 0 .34.01.5.04V9.9a5.6 5.6 0 0 0-.5-.02A5.6 5.6 0 1 0 16.5 15V8.2a7.6 7.6 0 0 0 4 1.15v-3a4.6 4.6 0 0 1-4-4.35z"/></svg>',
    "email": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
}

SOCIAL_LINKS = [
    ("https://www.instagram.com/hmti.nobelinstitute?igsh=MTB1OXpkMmRmeTlrMQ==", "instagram", "Instagram HMTI", True),
    ("tiktok.com/@hmti_ftinobel", "tiktok", "TikTok HMTI", True),
    ("hmti.nobel@gmail.com", "email", "Email HMTI", False),
]


# ---------------------------------------------------------------------------
# KOMPONEN HTML
# ---------------------------------------------------------------------------

def head(title):
    return f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<link rel="icon" href="assets/logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Rajdhani:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
'''


def navbar(active):
    links = []
    for href, label in NAV_ITEMS:
        cls = ' class="active"' if href == active else ''
        links.append(f'      <a href="{href}"{cls}>{label}</a>')
    links_html = "\n".join(links)
    return f'''<header class="navbar">
  <div class="container">
    <a href="index.html" class="brand">
      <img src="assets/logo.png" alt="Logo HMTI">
      <span class="brand-text"><strong>HMTI</strong><span>ITB Nobel Indonesia</span></span>
    </a>
    <button class="nav-toggle" aria-label="Buka menu"><span></span><span></span><span></span></button>
    <nav class="nav-links">
{links_html}
    </nav>
  </div>
</header>
'''


def page_header(kicker, title, desc):
    return f'''<section class="page-header">
  <svg class="gear-deco g1" viewBox="0 0 100 100" fill="white"><path d="M50 20a30 30 0 100 60 30 30 0 000-60zm0 45a15 15 0 110-30 15 15 0 010 30z"/></svg>
  <svg class="gear-deco g2" viewBox="0 0 100 100" fill="white"><path d="M50 20a30 30 0 100 60 30 30 0 000-60zm0 45a15 15 0 110-30 15 15 0 010 30z"/></svg>
  <div class="container">
    <span class="kicker">{kicker}</span>
    <h1>{title}</h1>
    <p>{desc}</p>
  </div>

  <div class="page-header-divider">
    <svg viewBox="0 0 1200 60" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
      <polygon points="0,60 1200,0 1200,60" fill="var(--sky-pale)"/>
    </svg>
  </div>
</section>
'''


def photo_card(person_id, role_label, name, size="normal", delay_index=0):
    """size: 'leader' (kartu besar) atau 'normal'"""
    card_class = "member-card leader-card" if size == "leader" else "member-card"
    delay_style = f' style="transition-delay:{delay_index * 0.08:.2f}s"' if delay_index else ''
    return f'''      <div class="{card_class}"{delay_style}>
        <div class="photo-frame">
          <div class="photo-inner">
            <img src="assets/photos/{person_id}.jpg" alt="Foto {name}"
                 onerror="this.onerror=null;this.src='assets/photos/placeholder.png';">
          </div>
        </div>
        <span class="member-role">{role_label}</span>
        <div class="member-name">{name}</div>
      </div>'''


def footer():
    nav_links = "\n".join(f'        <a href="{href}">{label}</a>' for href, label in NAV_ITEMS)
    social = "\n".join(
        f'        <a href="{url}" {"target=\"_blank\" rel=\"noopener\" " if new_tab else ""}aria-label="{label}">\n          {SOCIAL_ICONS[icon]}\n        </a>'
        for url, icon, label, new_tab in SOCIAL_LINKS
    )
    return f'''<footer>
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <img src="assets/logo.png" alt="Logo HMTI">
        <span><strong>HMTI</strong>Institut Teknologi dan Bisnis Nobel Indonesia</span>
      </div>
      <nav class="footer-links">
{nav_links}
      </nav>
      <div class="footer-social">
{social}
      </div>
    </div>
    <div class="footer-bottom">&copy; 2026 HMTI ITB Nobel Indonesia &mdash; Periode {PERIODE}. Foto pengurus diatur lewat kode.</div>
  </div>
</footer>
'''


def social_sidebar():
    links = "\n".join(
        f'  <a href="{url}" {"target=\"_blank\" rel=\"noopener\" " if new_tab else ""}aria-label="{label}">\n    {SOCIAL_ICONS[icon]}\n  </a>'
        for url, icon, label, new_tab in SOCIAL_LINKS
    )
    return f'''<aside class="social-sidebar" aria-label="Media sosial HMTI">
{links}
</aside>

<button class="back-to-top" aria-label="Kembali ke atas">
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></svg>
</button>
'''


def close_page():
    return '''<script src="js/script.js"></script>
</body>
</html>
'''


# ---------------------------------------------------------------------------
# HALAMAN: index.html
# ---------------------------------------------------------------------------

def build_index():
    division_cards = [
        ("pembina-penasehat.html", "Pembina & Penasehat", "Pengarah dan pemberi nasihat organisasi",
         '<path d="M12 2l2.2 5.6L20 8.5l-4.3 3.9 1.2 6.1L12 15.8 6.9 18.5l1.2-6.1L4 8.5l5.8-.9L12 2z"/>'),
        ("dpo.html", "DPO", "Dewan Pertimbangan Organisasi",
         '<path d="M9 12l2 2 4-4"/><circle cx="12" cy="12" r="9"/>'),
        ("ketua-wakil.html", "Ketua & Wakil", "Ketua Umum, Wakil, Sekretaris, Bendahara",
         '<circle cx="12" cy="8" r="4"/><path d="M4 21v-1a8 8 0 0116 0v1"/>'),
        ("kaderisasi.html", "Kaderisasi", "Pembinaan & regenerasi anggota",
         '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>'),
        ("litbang.html", "Litbang", "Penelitian & pengembangan",
         '<path d="M9 18h6"/><path d="M10 22h4"/><path d="M15.09 14c.18-.98.65-1.74 1.41-2.5A6 6 0 1 0 6.5 9.79c.5.85.5 1.5.85 2.71.35 1.21.65 1.5.65 1.5"/>'),
        ("humas.html", "Humas", "Hubungan masyarakat & relasi",
         '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'),
        ("infokom.html", "Infokom", "Informasi & komunikasi",
         '<rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8"/><path d="M12 17v4"/>'),
        ("danus.html", "Dana Usaha", "Pengelolaan usaha & pendanaan",
         '<circle cx="12" cy="12" r="9"/><path d="M12 7v10"/><path d="M15 9.5c0-1.4-1.3-2.5-3-2.5s-3 1.1-3 2.5 1.3 2.2 3 2.5c1.7.3 3 1.1 3 2.5s-1.3 2.5-3 2.5-3-1.1-3-2.5"/>'),
    ]

    cards_html = []
    for href, title, desc, icon_path in division_cards:
        cards_html.append(f'''      <a href="{href}" class="division-card">
        <div class="division-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon_path}</svg>
        </div>
        <h3>{title}</h3>
        <p>{desc}</p>
      </a>''')
    cards_block = "\n\n".join(cards_html)

    marquee_items = [label for _, label in NAV_ITEMS if label != "Beranda"]
    marquee_spans = "".join(f'<span>{m}</span><span class="dot">&#9679;</span>' for m in marquee_items * 2)

    html = head("HMTI - Himpunan Mahasiswa Teknik Industri") + navbar("index.html") + f'''
<!-- ===== HERO ===== -->
<section class="hero">
  <div class="smoke" style="left:22%; width:26px; height:26px; animation-delay:0s;"></div>
  <div class="smoke" style="left:24%; width:20px; height:20px; animation-delay:2.5s;"></div>
  <div class="smoke" style="left:70%; width:30px; height:30px; animation-delay:1.2s;"></div>
  <div class="smoke" style="left:72%; width:18px; height:18px; animation-delay:4s;"></div>

  <div class="hero-content">
    <img src="assets/logo.png" alt="Logo HMTI" class="hero-logo">
    <span class="hero-eyebrow">Selamat Datang</span>
    <h1>Himpunan Mahasiswa <span class="accent">Teknik Industri</span></h1>
    <p class="welcome">
      Institut Teknologi dan Bisnis Nobel Indonesia &mdash; Periode {PERIODE}.
      Wadah bagi mahasiswa Teknik Industri untuk berkarya, berkolaborasi, dan bertumbuh bersama.
      Selamat datang di rumah kita, mari kenali struktur kepengurusan HMTI.
    </p>
    <div class="hero-actions">
      <a href="ketua-wakil.html" class="btn btn-primary">Lihat Ketua & Wakil</a>
      <a href="#divisions" class="btn btn-outline">Jelajahi Struktur</a>
    </div>
  </div>

  <div class="hero-divider">
    <svg viewBox="0 0 1200 90" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
      <polygon points="0,90 1200,0 1200,90" fill="var(--sky-pale)"/>
    </svg>
  </div>
</section>

<div class="marquee" aria-hidden="true">
  <div class="marquee-track">
    {marquee_spans}
  </div>
</div>

<!-- ===== DIVISIONS ===== -->
<section class="divisions" id="divisions">
  <div class="container">
    <div class="section-heading">
      <span class="kicker">Struktur Organisasi</span>
      <h2>Kenali Setiap Bagian</h2>
      <p>Klik salah satu bagian di bawah untuk melihat susunan pengurus lengkap Periode {PERIODE}.</p>
    </div>

    <div class="division-grid">
{cards_block}
    </div>
  </div>
</section>

''' + footer() + social_sidebar() + close_page()

    return html


# ---------------------------------------------------------------------------
# HALAMAN: pembina-penasehat.html
# ---------------------------------------------------------------------------

def build_pembina_penasehat():
    pembina_card = photo_card(PEMBINA["id"], "Pembina", PEMBINA["name"], size="leader")
    penasehat_cards = "\n\n".join(
        photo_card(p["id"], "Penasehat", p["name"], size="normal", delay_index=i)
        for i, p in enumerate(PENASEHAT)
    )

    html = head("Pembina & Penasehat - HMTI") + navbar("pembina-penasehat.html") + page_header(
        "Struktur Organisasi", "Pembina & Penasehat",
        "Pengarah dan pemberi nasihat bagi keberlangsungan organisasi HMTI."
    ) + f'''
<section class="members">
  <div class="container">

    <div class="leader-wrap">
{pembina_card}
    </div>

    <div class="member-grid">
{penasehat_cards}
    </div>

  </div>
</section>

''' + footer() + social_sidebar() + close_page()
    return html


# ---------------------------------------------------------------------------
# HALAMAN: dpo.html
# ---------------------------------------------------------------------------

def build_dpo():
    dpo_cards = "\n\n".join(
        photo_card(d["id"], "Anggota DPO", d["name"], size="normal", delay_index=i)
        for i, d in enumerate(DPO)
    )

    html = head("DPO - HMTI") + navbar("dpo.html") + page_header(
        "Struktur Organisasi", "Dewan Pertimbangan Organisasi",
        "Mengawal arah kebijakan dan memberi pertimbangan strategis bagi jalannya organisasi."
    ) + f'''
<section class="members">
  <div class="container">
    <div class="member-grid">
{dpo_cards}
    </div>
  </div>
</section>

''' + footer() + social_sidebar() + close_page()
    return html


# ---------------------------------------------------------------------------
# HALAMAN: ketua-wakil.html
# ---------------------------------------------------------------------------

def build_ketua_wakil():
    cards = "\n\n".join(
        photo_card(p["id"], p["role"], p["name"], size="leader")
        for p in LEADERS
    )

    html = head("Ketua & Wakil - HMTI") + navbar("ketua-wakil.html") + page_header(
        "Pimpinan Organisasi", "Ketua, Wakil, Sekretaris & Bendahara",
        f"Pemegang tanggung jawab harian organisasi HMTI Periode {PERIODE}."
    ) + f'''
<section class="members">
  <div class="container">
    <div class="member-grid" style="max-width:980px; margin-inline:auto; grid-template-columns:repeat(auto-fit,minmax(210px,1fr));">
{cards}
    </div>
  </div>
</section>

''' + footer() + social_sidebar() + close_page()
    return html


# ---------------------------------------------------------------------------
# HALAMAN BIDANG (kaderisasi, litbang, humas, infokom, danus)
# ---------------------------------------------------------------------------

def build_division_page(key, data):
    koor_card = photo_card(f"{key}-koordinator", "Koordinator", data["koordinator"], size="leader")
    anggota_cards = "\n\n".join(
        photo_card(f"{key}-anggota-{i+1}", "Anggota", nama, size="normal", delay_index=i)
        for i, nama in enumerate(data["anggota"])
    )

    html = head(f'{data["title"]} - HMTI') + navbar(f"{key}.html") + page_header(
        "Bagian Organisasi", data["title"], data["desc"]
    ) + f'''
<section class="members">
  <div class="container">

    <div class="leader-wrap">
{koor_card}
    </div>

    <div class="member-grid">
{anggota_cards}
    </div>

  </div>
</section>

''' + footer() + social_sidebar() + close_page()
    return html


# ---------------------------------------------------------------------------
# EKSEKUSI
# ---------------------------------------------------------------------------

def write(filename, content):
    path = os.path.join(BASE, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"{filename} ditulis ({len(content)} bytes)")


write("index.html", build_index())
write("pembina-penasehat.html", build_pembina_penasehat())
write("dpo.html", build_dpo())
write("ketua-wakil.html", build_ketua_wakil())
for key, data in DIVISIONS.items():
    write(f"{key}.html", build_division_page(key, data))

print("\nSelesai. Total halaman:", 4 + len(DIVISIONS))
