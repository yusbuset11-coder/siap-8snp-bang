SNP_LIST = [
    "1. STANDAR ISI",
    "2. STANDAR PROSES",
    "3. STANDAR KOMPETENSI LULUSAN (SKL)",
    "4. STANDAR PENDIDIK DAN TENAGA KEPENDIDIKAN (PTK)",
    "5. STANDAR SARANA DAN PRASARANA",
    "6. STANDAR PEMBIAYAAN",
    "7. STANDAR PENGELOLAAN",
    "8. STANDAR PENILAIAN PENDIDIKAN",
]

RUBRIK_SKOR = {
    0: "Tidak ada / belum terpenuhi sama sekali",
    1: "Sangat kurang / dokumen & bukti sangat terbatas",
    2: "Kurang / terpenuhi sebagian kecil, perlu pembenahan",
    3: "Baik / terpenuhi & terdokumentasi cukup konsisten",
    4: "Sangat baik / lengkap, terstandar, terukur & berkelanjutan",
}

PEDOMAN_PENSKORAN_SNP = {
    SNP_LIST[0]: {
        0: "Tidak ada dokumen KOSP/KTSP, kalender pendidikan, maupun CP/ATP/silabus.",
        1: "Hanya berupa draf awal atau arsip lama yang belum disahkan/relevan dengan tahun pelajaran berjalan.",
        2: "Dokumen sah tersedia, tetapi cakupan mapel/rombel atau muatan lokal/vokasi belum lengkap.",
        3: "Dokumen lengkap dan berlaku untuk mayoritas mapel/rombel, namun pemutakhiran berbasis evaluasi masih terbatas.",
        4: "Dokumen lengkap, sah, selaras dengan kebutuhan sekolah/DUDIKA, serta termonitor dan dievaluasi berkala.",
    },
    SNP_LIST[1]: {
        0: "Tidak ada modul ajar/RPP, jurnal mengajar, maupun catatan supervisi akademik.",
        1: "Sebagian kecil guru memiliki perangkat ajar tanpa bukti pelaksanaan atau umpan balik.",
        2: "Perangkat ada, tetapi pembelajaran masih seragam dan tindak lanjut supervisi/Kombel belum terdokumentasi.",
        3: "Pembelajaran aktif dan supervisi berjalan konsisten pada mayoritas kelas dengan catatan perbaikan minor.",
        4: "Pembelajaran terdiferensiasi/mendalam konsisten, supervisi & coaching Kombel terdokumentasi dan berdampak.",
    },
    SNP_LIST[2]: {
        0: "Tidak ada program penguatan karakter, literasi/numerasi, data prestasi, maupun tracer study.",
        1: "Catatan atau rekap sangat terbatas tanpa pemetaan indikator lulusan atau tindak lanjut.",
        2: "Sebagian program berjalan, tetapi dokumentasi capaian, proyek/PKL, atau penelusuran lulusan belum merata.",
        3: "Capaian lulusan terukur dan terdokumentasi baik pada mayoritas aspek sikap, pengetahuan, dan keterampilan.",
        4: "Capaian tinggi dan merata, didukung portofolio/sertifikasi, tracer study aktif, serta evaluasi berkelanjutan.",
    },
    SNP_LIST[3]: {
        0: "Tidak ada rekap kualifikasi, SK pembagian tugas, maupun riwayat pengembangan PTK.",
        1: "Data PTK seadanya tanpa pemetaan kesesuaian kualifikasi, beban mengajar, atau kebutuhan tendik.",
        2: "Sebagian besar memenuhi ketentuan, tetapi sertifikasi/kompetensi atau keaktifan PKB masih terbatas.",
        3: "Pemenuhan, beban tugas, dan PKB berjalan cukup konsisten pada mayoritas pendidik dan tendik.",
        4: "Komposisi ideal, sertifikasi/kompetensi kuat, serta PKB terencana dan terdokumentasi menyeluruh.",
    },
    SNP_LIST[4]: {
        0: "Tidak ada inventaris sarpras, denah, buku induk/KIB, maupun perlengkapan keselamatan.",
        1: "Daftar aset sangat terbatas dan kondisi kerusakan/kelayakan ruang belum terdata.",
        2: "Sarpras dasar ada, tetapi sebagian ruang/lab/bengkel/sanitasi kurang layak atau pemeliharaan belum rutin.",
        3: "Sarpras utama layak, aman, dan terinventarisasi dengan jadwal perawatan yang cukup konsisten.",
        4: "Sarpras lengkap, terstandar, aman/inklusif (K3), KIB mutakhir, dan pemeliharaan terukur berkelanjutan.",
    },
    SNP_LIST[5]: {
        0: "Tidak ada RKAS/ARKAS, BKU, laporan realisasi, maupun LPJ keuangan.",
        1: "Rencana anggaran ada tanpa keterkaitan jelas dengan Rapor Pendidikan atau bukti transaksi sangat kurang.",
        2: "Pengelolaan dan LPJ berjalan sebagian, tetapi transparansi publikasi atau kelengkapan bukti masih lemah.",
        3: "Anggaran sesuai prioritas, transparan, dan LPJ disusun tepat waktu dengan bukti yang memadai.",
        4: "Berbasis data mutu, akuntabel, terdokumentasi rapi, transparan, serta ada mekanisme keringanan yang jelas.",
    },
    SNP_LIST[6]: {
        0: "Tidak ada visi-misi terdokumentasi, RKJM/RKT, SOP, SIM sekolah, maupun kemitraan.",
        1: "Dokumen tata kelola sebatas formalitas tanpa sosialisasi, pembagian tugas, atau pembaruan data.",
        2: "Perencanaan dan SIM berjalan terbatas pada beberapa unit serta kemitraan belum aktif.",
        3: "Tata kelola, SOP, SIM, dan kemitraan berjalan konsisten pada mayoritas unit kerja.",
        4: "Tata kelola adaptif berbasis data, SIM mutakhir, SOP dijalankan penuh, dan kemitraan berdampak nyata.",
    },
    SNP_LIST[7]: {
        0: "Tidak ada kisi-kisi, instrumen asesmen, analisis hasil, remedial/pengayaan, maupun leger/rapor.",
        1: "Instrumen penilaian sangat terbatas tanpa rubrik, analisis ketercapaian, atau tindak lanjut.",
        2: "Asesmen berjalan, tetapi variasi teknik, analisis hasil, atau program remedial/pengayaan belum merata.",
        3: "Penilaian objektif, berimbang, teranalisis, dan ditindaklanjuti dengan pelaporan tepat waktu.",
        4: "Sistem penilaian terstandar, transparan, terintegrasi bukti/rubrik, serta mendorong peningkatan mutu berkelanjutan.",
    },
}

INSTRUMEN_8SNP = {
    SNP_LIST[0]: [
        {
            "kode": "1.1",
            "indikator": "Dokumen Kurikulum Satuan Pendidikan (KOSP/KTSP) disusun oleh tim pengembang kurikulum dan disahkan.",
            "bukti_dukung": "Dokumen KOSP, SK Tim Pengembang Kurikulum, Berita Acara & Daftar Hadir",
        },
        {
            "kode": "1.2",
            "indikator": "Struktur kurikulum memuat alokasi waktu intrakurikuler, kokurikuler (P5/proyek), dan ekstrakurikuler sesuai regulasi.",
            "bukti_dukung": "Tabel Struktur Kurikulum, Jadwal Pelajaran",
        },
        {
            "kode": "1.3",
            "indikator": "Kalender pendidikan satuan pendidikan disusun mencakup minggu efektif, jadwal asesmen, dan hari libur.",
            "bukti_dukung": "Dokumen Kalender Pendidikan Sekolah",
        },
        {
            "kode": "1.4",
            "indikator": "Capaian Pembelajaran (CP), Alur Tujuan Pembelajaran (ATP) / Silabus tersedia lengkap untuk seluruh mata pelajaran.",
            "bukti_dukung": "Dokumen CP, ATP / Silabus semua mapel",
        },
        {
            "kode": "1.5",
            "indikator": "Muatan lokal dan pengembangan diri/vokasi (untuk SMK/kejuruan) selaras dengan potensi daerah dan kebutuhan dunia kerja.",
            "bukti_dukung": "Dokumen Mulok / Sinkronisasi Kurikulum DUDIKA",
        },
    ],
    SNP_LIST[1]: [
        {
            "kode": "2.1",
            "indikator": "Guru menyusun perangkat perencanaan pembelajaran (Modul Ajar / RPP) yang memuat tujuan, langkah, dan asesmen.",
            "bukti_dukung": "Kumpulan Modul Ajar / RPP Guru",
        },
        {
            "kode": "2.2",
            "indikator": "Pelaksanaan pembelajaran menerapkan pendekatan aktif, berpusat pada peserta didik, dan memanfaatkan media/TIK.",
            "bukti_dukung": "Observasi Kelas, Jurnal Mengajar Guru",
        },
        {
            "kode": "2.3",
            "indikator": "Pengelolaan kelas berjalan kondusif, inklusif, aman, dan memperhatikan diferensiasi kebutuhan belajar siswa.",
            "bukti_dukung": "Catatan Observasi Kelas, Kesepakatan Kelas",
        },
        {
            "kode": "2.4",
            "indikator": "Kepala sekolah/tim melaksanakan supervisi akademik perencanaan dan pelaksanaan pembelajaran secara berkala.",
            "bukti_dukung": "Program Supervisi, Instrumen & Laporan Supervisi",
        },
        {
            "kode": "2.5",
            "indikator": "Tindak lanjut hasil supervisi akademik dilakukan melalui umpan balik, coaching, atau komunitas belajar (Kombel).",
            "bukti_dukung": "Catatan Umpan Balik, Dokumentasi Kombel",
        },
    ],
    SNP_LIST[2]: [
        {
            "kode": "3.1",
            "indikator": "Program penguatan karakter, budaya positif, dan profil lulusan terintegrasi dalam kegiatan intrakurikuler dan kokurikuler.",
            "bukti_dukung": "Program Penguatan Karakter, Dokumentasi Proyek",
        },
        {
            "kode": "3.2",
            "indikator": "Sekolah melaksanakan program peningkatan kemampuan literasi dan numerasi peserta didik berdasarkan Rapor Pendidikan.",
            "bukti_dukung": "Program Literasi-Numerasi, Pojok Baca, Hasil Asesmen",
        },
        {
            "kode": "3.3",
            "indikator": "Peserta didik menunjukkan capaian prestasi akademik maupun nonakademik di tingkat lokal, regional, atau nasional.",
            "bukti_dukung": "Daftar Prestasi Siswa, Piagam/Sertifikat",
        },
        {
            "kode": "3.4",
            "indikator": "Keterampilan berpikir kritis, kolaborasi, komunikasi, dan kemandirian terfasilitasi melalui praktik/proyek nyata.",
            "bukti_dukung": "Portofolio Karya Siswa, Laporan Praktik/PKL",
        },
        {
            "kode": "3.5",
            "indikator": "Sekolah melakukan pendataan dan penelusuran lulusan (tracer study) untuk memetakan kelanjutan studi/keterserapan kerja.",
            "bukti_dukung": "Dokumen Tracer Study / Rekap Data Lulusan",
        },
    ],
    SNP_LIST[3]: [
        {
            "kode": "4.1",
            "indikator": "Kualifikasi akademik pendidik minimal S1/D4 sesuai dengan mata pelajaran atau bidang keahlian yang diampu.",
            "bukti_dukung": "Rekap Data PTK, Fotokopi Ijazah, Dapodik",
        },
        {
            "kode": "4.2",
            "indikator": "Guru memiliki sertifikat pendidik dan/atau sertifikat kompetensi keahlian yang relevan.",
            "bukti_dukung": "Daftar Kepemilikan Serdik / Sertifikat Kompetensi",
        },
        {
            "kode": "4.3",
            "indikator": "Rasio jumlah pendidik dan pembagian beban mengajar (JP) memenuhi ketentuan standar.",
            "bukti_dukung": "SK Pembagian Tugas Mengajar, Jadwal",
        },
        {
            "kode": "4.4",
            "indikator": "Tersedia tenaga kependidikan (tata usaha, perpustakaan, laboran/teknisi, kebersihan/keamanan) sesuai kebutuhan.",
            "bukti_dukung": "SK Pembagian Tugas Tendik, Struktur Organisasi",
        },
        {
            "kode": "4.5",
            "indikator": "PTK mengikuti pengembangan keprofesian berkelanjutan (diklat, workshop, PMM, MGMP/MGBK) secara aktif.",
            "bukti_dukung": "Sertifikat Pelatihan, Laporan Pengembangan Diri",
        },
    ],
    SNP_LIST[4]: [
        {
            "kode": "5.1",
            "indikator": "Kondisi ruang kelas memadai dari segi luas, pencahayaan, ventilasi, perabot, serta kelayakan struktur bangunan.",
            "bukti_dukung": "Observasi Ruang Kelas, Denah Sekolah",
        },
        {
            "kode": "5.2",
            "indikator": "Tersedia ruang perpustakaan dengan koleksi buku teks utama, buku pengayaan, dan layanan literasi yang aktif.",
            "bukti_dukung": "Inventaris Perpustakaan, Buku Kunjungan",
        },
        {
            "kode": "5.3",
            "indikator": "Tersedia laboratorium/bengkel praktik beserta peralatan standar yang berfungsi baik dan memenuhi rasio siswa.",
            "bukti_dukung": "Inventaris Lab/Bengkel, Jadwal Penggunaan",
        },
        {
            "kode": "5.4",
            "indikator": "Tersedia fasilitas sanitasi (toilet terpisah bersih, air bersih), ruang UKS, tempat ibadah, dan area olahraga yang layak.",
            "bukti_dukung": "Observasi Lingkungan, Ceklis Kebersihan & Sanitasi",
        },
        {
            "kode": "5.5",
            "indikator": "Sekolah menerapkan standar keselamatan (APAR, jalur evakuasi, P3K) serta memiliki buku induk inventaris aset/KIB mutakhir.",
            "bukti_dukung": "Buku Induk Inventaris, KIB, Rambu K3",
        },
    ],
    SNP_LIST[5]: [
        {
            "kode": "6.1",
            "indikator": "Sekolah menyusun Rencana Kegiatan dan Anggaran Sekolah (RKAS/ARKAS) berbasis Rapor Pendidikan secara partisipatif.",
            "bukti_dukung": "Dokumen RKAS/ARKAS, Berita Acara Penyusunan",
        },
        {
            "kode": "6.2",
            "indikator": "Pengelolaan dana BOS/BOP dan sumber pembiayaan sah lainnya dilaksanakan sesuai petunjuk teknis yang berlaku.",
            "bukti_dukung": "Buku Kas Umum (BKU), Buku Pembantu Bank/Pajak",
        },
        {
            "kode": "6.3",
            "indikator": "Transparansi dan akuntabilitas anggaran diwujudkan melalui publikasi rencana dan realisasi anggaran kepada warga sekolah.",
            "bukti_dukung": "Papan Informasi Anggaran / Laporan ke Komite",
        },
        {
            "kode": "6.4",
            "indikator": "Laporan Pertanggungjawaban (LPJ) keuangan disusun tepat waktu disertai bukti transaksi (kuitansi, faktur, nota) yang sah.",
            "bukti_dukung": "Dokumen LPJ Keuangan, Bukti Transaksi Lengkap",
        },
        {
            "kode": "6.5",
            "indikator": "Sekolah memiliki mekanisme pembebasan/keringanan biaya bagi peserta didik dari keluarga kurang mampu.",
            "bukti_dukung": "SK / Daftar Penerima Keringanan / PIP",
        },
    ],
    SNP_LIST[6]: [
        {
            "kode": "7.1",
            "indikator": "Sekolah memiliki rumusan Visi, Misi, dan Tujuan yang jelas, ditinjau berkala, serta disosialisasikan kepada pemangku kepentingan.",
            "bukti_dukung": "Dokumen Visi-Misi, Media Publikasi/Display",
        },
        {
            "kode": "7.2",
            "indikator": "Tersedia dokumen Rencana Kerja Jangka Menengah (RKJM 4 tahunan) dan Rencana Kerja Tahunan (RKT) yang selaras.",
            "bukti_dukung": "Dokumen RKJM dan RKT",
        },
        {
            "kode": "7.3",
            "indikator": "Tersedia pedoman pengelolaan sekolah (peraturan akademik, tata tertib, SOP layanan administrasi/akademik) yang dijalankan.",
            "bukti_dukung": "Dokumen Peraturan Akademik, Tata Tertib, SOP",
        },
        {
            "kode": "7.4",
            "indikator": "Sistem informasi manajemen sekolah (Dapodik, e-Rapor, website/sistem administrasi) dikelola secara mutakhir dan tertib.",
            "bukti_dukung": "Tangkapan Layar Dapodik, Sistem Informasi Sekolah",
        },
        {
            "kode": "7.5",
            "indikator": "Sekolah menjalin kemitraan aktif dengan Komite Sekolah, orang tua, instansi terkait, dan/atau DUDIKA.",
            "bukti_dukung": "SK Komite, Dokumen MoU/Kemitraan, Notula Rapat",
        },
    ],
    SNP_LIST[7]: [
        {
            "kode": "8.1",
            "indikator": "Guru menyusun kisi-kisi, instrumen asesmen formatif dan sumatif, serta rubrik penilaian yang selaras dengan tujuan pembelajaran.",
            "bukti_dukung": "Kisi-kisi Soal, Naskah Asesmen, Rubrik Penilaian",
        },
        {
            "kode": "8.2",
            "indikator": "Penilaian mencakup aspek pengetahuan, keterampilan/praktik, dan sikap/karakter dengan teknik yang bervariasi.",
            "bukti_dukung": "Daftar Nilai, Instrumen Observasi & Praktik",
        },
        {
            "kode": "8.3",
            "indikator": "Guru melaksanakan analisis hasil asesmen untuk memetakan ketercapaian tujuan pembelajaran peserta didik.",
            "bukti_dukung": "Dokumen Analisis Hasil Ulangan/Asesmen",
        },
        {
            "kode": "8.4",
            "indikator": "Program tindak lanjut berupa pembelajaran remedial dan pengayaan dilaksanakan berdasarkan hasil analisis asesmen.",
            "bukti_dukung": "Program & Daftar Hadir Remedial/Pengayaan",
        },
        {
            "kode": "8.5",
            "indikator": "Pelaporan hasil belajar (Rapor) disampaikan secara objektif, tepat waktu, dan dikomunikasikan kepada orang tua/wali.",
            "bukti_dukung": "Leger Nilai, e-Rapor, Tanda Terima Rapor",
        },
    ],
}


def get_indikator_items(snp: str) -> list[dict]:
    raw = INSTRUMEN_8SNP.get(snp, [])
    return [
        {
            "kode": str(item.get("kode", "")),
            "indikator": str(item.get("indikator", "")),
            "bukti_dukung": str(item.get("bukti_dukung", "")),
        }
        for item in raw
    ]


def get_pedoman_snp(snp: str) -> dict[int, str]:
    pedoman = PEDOMAN_PENSKORAN_SNP.get(snp, {})
    return {s: str(pedoman.get(s, RUBRIK_SKOR.get(s, ""))) for s in range(5)}


def ringkas_contoh_bukti(bukti_dukung: str, max_len: int = 75) -> str:
    teks = (bukti_dukung or "").strip()
    if not teks:
        return "Contoh: bukti fisik tersedia"
    potongan = teks.split(",")[0].strip().rstrip(".")
    if len(potongan) > max_len:
        potongan = potongan[: max_len - 3].rsplit(" ", 1)[0] + "..."
    return f"Contoh: {potongan} tersedia"