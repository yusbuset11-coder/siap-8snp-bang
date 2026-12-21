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

RUBRIK_INDIKATOR = {
    # 1. STANDAR ISI (1.1 - 1.5)
    "1.1": {
        0: "Tidak ada dokumen KOSP/KTSP maupun SK Tim Pengembang Kurikulum.",
        1: "Hanya draf/arsip lama; belum disahkan atau tidak sesuai tahun pelajaran berjalan.",
        2: "Dokumen sah ada, tetapi SK tim, berita acara, atau daftar hadir penyusunan belum lengkap.",
        3: "Dokumen sah dan tim pengembang terdokumentasi, namun peninjauan berbasis evaluasi masih terbatas.",
        4: "Dokumen lengkap, disahkan pihak berwenang, melibatkan pemangku kepentingan, dan direviu berkala.",
    },
    "1.2": {
        0: "Struktur kurikulum dan pembagian jam pelajaran tidak tersedia.",
        1: "Struktur belum memuat intrakurikuler, kokurikuler, dan ekstrakurikuler secara jelas.",
        2: "Memuat ketiganya, tetapi alokasi waktu belum sesuai regulasi pada sebagian rombel/jurusan.",
        3: "Sesuai regulasi untuk mayoritas rombel/konsentrasi keahlian, dengan catatan penyesuaian kecil.",
        4: "Seluruh alokasi intrakurikuler, kokurikuler (P5/projek), dan ekstrakurikuler sesuai regulasi dan jadwal.",
    },
    "1.3": {
        0: "Kalender pendidikan sekolah tidak tersedia.",
        1: "Kalender pendidikan belum mengacu pada kalender dinas atau tidak memuat rincian hari efektif.",
        2: "Mengacu kalender dinas, tetapi pemetaan pekan efektif/jeda/ujian belum seragam antar-tingkat.",
        3: "Lengkap dan relevan untuk mayoritas tingkat, namun pembaruan saat perubahan jadwal masih lambat.",
        4: "Lengkap, disahkan, selaras dengan kalender dinas, dan menjadi rujukan baku penyusunan jadwal/KBM.",
    },
    "1.4": {
        0: "Dokumen CP/ATP/silabus tidak tersedia untuk mata pelajaran/konsentrasi.",
        1: "Hanya sebagian kecil mapel yang memiliki dokumen lama tanpa penyesuaian.",
        2: "Tersedia untuk sebagian besar mapel, tetapi keselarasan rumusan capaian dan alur masih perlu perbaikan.",
        3: "Lengkap dan selaras pada mayoritas mapel/rombel, namun integrasi muatan lokal/vokasi masih terbatas.",
        4: "Lengkap, mutakhir, selaras lintas mapel/konsentrasi, dan terdokumentasi dengan baik.",
    },
    "1.5": {
        0: "Tidak ada dokumen muatan lokal atau penyelarasan kurikulum vokasi/DUDIKA.",
        1: "Hanya wacana/arsip lama tanpa kesepakatan atau bukti keterlibatan pihak terkait.",
        2: "Ada dokumen/MoU/catatan penyelarasan, tetapi implementasi pada mapel/projek masih parsial.",
        3: "Diterapkan pada mayoritas konsentrasi/kelas, namun dokumentasi umpan balik DUDIKA belum rutin.",
        4: "Terintegrasi sah, relevan dengan kebutuhan lokal/DUDIKA, terdokumentasi, dan dievaluasi berkala.",
    },
    # 2. STANDAR PROSES (2.1 - 2.5)
    "2.1": {
        0: "Tidak ada dokumen perencanaan pembelajaran (modul ajar/RPP) yang terdokumentasi.",
        1: "Hanya sebagian kecil guru yang memiliki draf perencanaan tanpa telaah.",
        2: "Sebagian besar guru memiliki perencanaan, tetapi komponen tujuan, langkah, dan asesmen belum utuh.",
        3: "Perencanaan lengkap dan relevan pada mayoritas guru, dengan variasi kualitas penelaahan.",
        4: "Seluruh guru memiliki perencanaan terstruktur, terdokumentasi, selaras CP/ATP, dan ditelaah berkala.",
    },
    "2.2": {
        0: "Tidak ada bukti pelaksanaan pembelajaran aktif/interaktif maupun jurnal mengajar.",
        1: "Jurnal/bukti mengajar sangat terbatas dan didominasi pola satu arah.",
        2: "Pembelajaran berjalan, tetapi keterlibatan aktif murid/diskusi/praktik baru tampak di sebagian kelas.",
        3: "Pembelajaran aktif dan terarah pada mayoritas kelas, namun pemanfaatan media/TIK belum merata.",
        4: "Pembelajaran berpusat pada murid, interaktif, kontekstual, dan memadukan media/TIK secara efektif.",
    },
    "2.3": {
        0: "Tidak ada pengelolaan kelas, tata tertib pembelajaran, maupun catatan pendampingan.",
        1: "Pengelolaan kelas belum konsisten; gangguan disiplin masih sering menghambat KBM.",
        2: "Aturan kelas ada dan diterapkan sebagian, tetapi penanganan perbedaan kebutuhan belajar masih terbatas.",
        3: "Suasana belajar kondusif dan tertib di mayoritas kelas, dengan diferensiasi yang cukup konsisten.",
        4: "Lingkungan belajar aman, inklusif, tertib, serta mengakomodasi diferensiasi kebutuhan belajar siswa.",
    },
    "2.4": {
        0: "Tidak ada program, instrumen, maupun laporan supervisi akademik kepala sekolah/tim.",
        1: "Observasi hanya dilakukan insidental tanpa program atau instrumen yang jelas.",
        2: "Supervisi berjalan pada sebagian guru, tetapi jadwal dan dokumentasi laporannya belum lengkap.",
        3: "Supervisi akademik terlaksana berkala pada mayoritas guru dengan dokumen yang cukup tertib.",
        4: "Program, pelaksanaan, dan laporan supervisi akademik berjalan sistematis, terjadwal, dan terdokumentasi.",
    },
    "2.5": {
        0: "Tidak ada tindak lanjut hasil supervisi akademik, umpan balik, maupun kegiatan Kombel.",
        1: "Catatan umpan balik sangat minim dan belum mengarah pada perbaikan KBM.",
        2: "Tindak lanjut dilakukan pada sebagian guru, tetapi dokumentasi coaching/Kombel belum rapi.",
        3: "Umpan balik dan aktivitas Kombel berjalan cukup konsisten dengan catatan perbaikan yang terukur.",
        4: "Siklus umpan balik, coaching, dan Kombel terdokumentasi penuh serta berdampak nyata pada mutu KBM.",
    },
    # 3. STANDAR KOMPETENSI LULUSAN (SKL) (3.1 - 3.5)
    "3.1": {
        0: "Tidak ada program penguatan karakter, budaya positif, maupun integrasi profil lulusan.",
        1: "Kegiatan karakter sangat terbatas/insidental tanpa keterkaitan dengan intrakurikuler/kokurikuler.",
        2: "Program berjalan pada sebagian kegiatan, tetapi dokumentasi pembiasaan dan proyek belum merata.",
        3: "Penguatan karakter dan profil lulusan terintegrasi baik pada mayoritas kelas/kegiatan.",
        4: "Budaya positif dan karakter terinternalisasi kuat, terintegrasi penuh, serta terdokumentasi berkelanjutan.",
    },
    "3.2": {
        0: "Tidak ada program literasi dan numerasi maupun pemanfaatan Rapor Pendidikan.",
        1: "Kegiatan baca/hitung sangat terbatas tanpa pemetaan capaian atau tindak lanjut.",
        2: "Program berjalan sebagian, tetapi keterkaitan dengan indikator Rapor Pendidikan belum jelas.",
        3: "Program literasi-numerasi terarah berbasis Rapor Pendidikan dengan hasil yang cukup konsisten.",
        4: "Program literasi-numerasi terstruktur, berbasis Rapor Pendidikan, termonitor, dan menunjukkan peningkatan.",
    },
    "3.3": {
        0: "Tidak ada data atau rekap prestasi akademik maupun nonakademik peserta didik.",
        1: "Dokumentasi prestasi sangat minim dan tidak terverifikasi bukti.",
        2: "Ada beberapa capaian di tingkat sekolah/lokal, tetapi pembinaan dan arsip sertifikat belum rapi.",
        3: "Prestasi terdokumentasi baik di tingkat lokal/regional dengan pembinaan yang cukup terarah.",
        4: "Prestasi konsisten dan terdokumentasi lengkap hingga tingkat regional/nasional/internasional.",
    },
    "3.4": {
        0: "Tidak ada bukti praktik/proyek, portofolio karya, maupun laporan PKL/keterampilan lulusan.",
        1: "Dokumentasi keterampilan sangat terbatas dan belum mencerminkan kolaborasi/berpikir kritis.",
        2: "Praktik/proyek/PKL berjalan pada sebagian rombel, tetapi penilaian portofolio belum seragam.",
        3: "Keterampilan berpikir kritis, kolaborasi, dan komunikasi terfasilitasi baik pada mayoritas murid.",
        4: "Portofolio, proyek, dan PKL terstandar, terdokumentasi lengkap, serta selaras standar kompetensi.",
    },
    "3.5": {
        0: "Tidak ada penelusuran tamatan (tracer study) maupun rekap data kelanjutan/kebekerjaan.",
        1: "Data lulusan sangat minim dan tidak dimanfaatkan untuk evaluasi sekolah.",
        2: "Tracer study dilakukan sebagian, tetapi cakupan responden dan pemetaannya masih rendah.",
        3: "Tracer study terdokumentasi cukup baik dengan pemetaan studi lanjut/kerja/wirausaha.",
        4: "Tracer study komprehensif, mutakhir, terverifikasi, dan menjadi dasar perbaikan kurikulum/BKK.",
    },
    # 4. STANDAR PENDIDIK DAN TENAGA KEPENDIDIKAN (PTK) (4.1 - 4.5)
    "4.1": {
        0: "Tidak ada data kualifikasi akademik pendidik maupun kesesuaian penugasan.",
        1: "Data tidak mutakhir; banyak guru belum memenuhi kualifikasi S1/D4 atau tidak sesuai mapel.",
        2: "Mayoritas memenuhi kualifikasi dasar, tetapi masih ada kekurangan kesesuaian pada mapel/kejuruan tertentu.",
        3: "Kualifikasi dan kesesuaian penugasan baik pada mayoritas pendidik dengan arsip yang cukup lengkap.",
        4: "Seluruh pendidik memenuhi kualifikasi dan kesesuaian penugasan, data mutakhir dan terverifikasi.",
    },
    "4.2": {
        0: "Tidak ada data kepemilikan sertifikat pendidik maupun sertifikat kompetensi keahlian.",
        1: "Bukti sertifikasi sangat terbatas dan belum dipetakan per mapel/konsentrasi.",
        2: "Sebagian guru memiliki serdik/sertifikat kompetensi, tetapi distribusi antar-jurusan belum merata.",
        3: "Kepemilikan sertifikasi cukup baik pada mayoritas pendidik dengan rencana pengembangan yang jelas.",
        4: "Kepemilikan serdik dan sertifikat kompetensi tinggi, relevan, serta terpetakan optimal.",
    },
    "4.3": {
        0: "Tidak ada SK pembagian tugas mengajar maupun rekap rasio/beban JP pendidik.",
        1: "Pembagian tugas tidak merata; banyak pelanggaran ketentuan beban kerja/JP.",
        2: "SK tersedia, tetapi rasio atau penyesuaian beban mengajar pada beberapa mapel masih perlu perbaikan.",
        3: "Rasio dan pembagian beban mengajar sesuai ketentuan pada mayoritas pendidik.",
        4: "Rasio, jadwal, dan beban mengajar proporsional, sesuai regulasi, dan terdokumentasi rapi.",
    },
    "4.4": {
        0: "Tidak ada tenaga kependidikan maupun SK/uraian tugas tendik.",
        1: "Kekurangan tendik sangat berdampak pada administrasi, pustaka, lab, atau keamanan/kebersihan.",
        2: "Sebagian fungsi tendik terpenuhi, tetapi perangkapan tugas masih tinggi pada unit tertentu.",
        3: "Mayoritas fungsi tendik terpenuhi dan berjalan baik dengan pembagian tugas yang jelas.",
        4: "Kebutuhan tendik terpenuhi lengkap sesuai bidang, terlatih, dan mendukung layanan prima.",
    },
    "4.5": {
        0: "Tidak ada bukti keikutsertaan PTK dalam diklat, workshop, PMM, MGMP/MGBK, atau PKB.",
        1: "Keaktifan PKB sangat rendah dan tidak memiliki sertifikat/catatan pengembangan diri.",
        2: "Sebagian PTK aktif mengikuti kegiatan, tetapi diseminasi hasil pelatihan belum berjalan.",
        3: "PKB aktif pada mayoritas PTK dengan bukti sertifikat dan laporan pengembangan diri.",
        4: "PKB terencana, merata, terdokumentasi penuh, dan berdampak pada peningkatan mutu layanan.",
    },
    # 5. STANDAR SARANA DAN PRASARANA (5.1 - 5.5)
    "5.1": {
        0: "Tidak ada ruang kelas yang layak atau data kondisi/denah ruang tidak tersedia.",
        1: "Banyak ruang kelas mengalami kerusakan berat atau tidak memenuhi standar dasar.",
        2: "Ruang kelas tersedia, tetapi sebagian memerlukan perbaikan luas, pencahayaan, ventilasi, atau mebel.",
        3: "Mayoritas ruang kelas layak, aman, terang, berventilasi baik, dan terinventarisasi.",
        4: "Seluruh ruang kelas memenuhi standar kelayakan, kenyamanan, keselamatan, dan kapasitas.",
    },
    "5.2": {
        0: "Tidak ada ruang perpustakaan maupun koleksi buku/layanan literasi.",
        1: "Ruang/koleksi sangat terbatas, tidak terkelola, atau tidak ada catatan layanan.",
        2: "Perpustakaan ada, tetapi koleksi buku teks/pengayaan belum lengkap atau kunjungan masih rendah.",
        3: "Perpustakaan aktif dengan koleksi memadai, inventaris tertib, dan layanan literasi berjalan.",
        4: "Perpustakaan lengkap, mutakhir, terkelola digital/tertib, dan menjadi pusat literasi aktif.",
    },
    "5.3": {
        0: "Tidak ada laboratorium/bengkel praktik maupun daftar peralatan standar.",
        1: "Peralatan sangat kurang/rusak sehingga menghambat praktikum peserta didik.",
        2: "Lab/bengkel tersedia, tetapi rasio alat/bahan terhadap siswa atau jadwal pemanfaatan belum optimal.",
        3: "Lab/bengkel berfungsi baik pada mayoritas kompetensi dengan inventaris dan jadwal yang cukup tertib.",
        4: "Lab/bengkel lengkap, terkalibrasi/siap pakai, memenuhi rasio siswa, dan dikelola profesional.",
    },
    "5.4": {
        0: "Tidak ada fasilitas sanitasi layak, UKS, tempat ibadah, maupun area olahraga.",
        1: "Fasilitas penunjang sangat terbatas dan banyak yang tidak berfungsi/tidak higienis.",
        2: "Fasilitas tersedia, tetapi kebersihan toilet/air bersih, perlengkapan UKS, atau perawatan belum merata.",
        3: "Fasilitas penunjang bersih, berfungsi, dan terceklist rutin pada mayoritas unit.",
        4: "Seluruh fasilitas sanitasi, UKS, ibadah, dan olahraga lengkap, higienis, aman, dan terawat.",
    },
    "5.5": {
        0: "Tidak ada perlengkapan keselamatan (APAR/P3K/jalur evakuasi) maupun buku induk inventaris/KIB.",
        1: "Inventaris/KIB tidak mutakhir dan perlengkapan K3 sangat minim/kedaluwarsa.",
        2: "Sebagian K3 dan inventaris tersedia, tetapi pembaruan KIB atau penempatan rambu belum lengkap.",
        3: "K3 berfungsi memadai dan buku induk inventaris/KIB cukup mutakhir.",
        4: "Standar K3 diterapkan konsisten, rambu jelas, dan buku induk inventaris/KIB mutakhir serta teraudit.",
    },
    # 6. STANDAR PEMBIAYAAN (6.1 - 6.5)
    "6.1": {
        0: "Tidak ada dokumen RKAS/ARKAS maupun berita acara penyusunan.",
        1: "RKAS disusun tanpa keterkaitan dengan Rapor Pendidikan atau minim partisipasi.",
        2: "RKAS tersedia dan berbasis data sebagian, tetapi prioritas mutu belum terpetakan jelas.",
        3: "RKAS/ARKAS partisipatif, selaras Rapor Pendidikan, dan terdokumentasi baik.",
        4: "RKAS/ARKAS berbasis Rapor Pendidikan, partisipatif, disahkan tepat waktu, dan terukur.",
    },
    "6.2": {
        0: "Tidak ada BKU, buku pembantu, maupun bukti pengelolaan dana BOS/BOP/sumber sah.",
        1: "Pencatatan tidak lengkap dan banyak ketidaksesuaian dengan juknis/ketentuan.",
        2: "BKU dan buku pembantu ada, tetapi rekonsiliasi atau ketepatan pos masih perlu perbaikan.",
        3: "Pengelolaan dana tertib sesuai juknis pada mayoritas transaksi dengan pencatatan memadai.",
        4: "Pengelolaan dana sepenuhnya sesuai juknis, akurat, terverifikasi, dan bebas temuan material.",
    },
    "6.3": {
        0: "Tidak ada publikasi rencana maupun realisasi anggaran kepada warga sekolah/komite.",
        1: "Informasi anggaran sangat tertutup atau hanya berupa arsip internal terbatas.",
        2: "Publikasi dilakukan terbatas pada forum tertentu tanpa ringkasan yang mudah diakses.",
        3: "Rencana dan realisasi anggaran dipublikasikan secara berkala kepada komite/warga sekolah.",
        4: "Transparansi anggaran konsisten, terbuka, mudah diakses, dan terdokumentasi dengan baik.",
    },
    "6.4": {
        0: "Tidak ada LPJ keuangan maupun bukti transaksi yang sah.",
        1: "LPJ terlambat/tidak rapi dan banyak kuitansi/faktur/nota yang hilang.",
        2: "LPJ tersedia, tetapi kelengkapan bukti pendukung pada beberapa pos masih parsial.",
        3: "LPJ disusun tepat waktu dengan bukti transaksi sah pada mayoritas kegiatan.",
        4: "LPJ lengkap, akurat, tepat waktu, lolos verifikasi, dan terarsip rapi.",
    },
    "6.5": {
        0: "Tidak ada mekanisme pembebasan/keringanan biaya maupun data bantuan siswa kurang mampu.",
        1: "Informasi keringanan tidak jelas dan tidak memiliki dasar/kriteria penetapan.",
        2: "Keringanan/bantuan diberikan terbatas, tetapi pendataan dan SK/daftar penerima belum rapi.",
        3: "Mekanisme keringanan jelas dan penyaluran bantuan/PIP terdokumentasi cukup baik.",
        4: "Kebijakan keringanan inklusif, tepat sasaran, transparan, dan terdokumentasi lengkap.",
    },
    # 7. STANDAR PENGELOLAAN (7.1 - 7.5)
    "7.1": {
        0: "Tidak ada rumusan Visi, Misi, dan Tujuan yang terdokumentasi.",
        1: "Visi-misi tersedia tetapi usang, tidak pernah ditinjau, atau tidak disosialisasikan.",
        2: "Visi-misi jelas, tetapi sosialisasi dan keterkaitannya dengan program sekolah masih terbatas.",
        3: "Visi-misi disosialisasikan baik dan ditinjau berkala bersama pemangku kepentingan.",
        4: "Visi-misi tajam, partisipatif, terpublikasi luas, dan menjadi acuan nyata seluruh program.",
    },
    "7.2": {
        0: "Tidak ada dokumen RKJM maupun RKT.",
        1: "Dokumen hanya berupa draf lama tanpa keselarasan target tahunan.",
        2: "RKJM dan RKT tersedia, tetapi indikator sasaran dan jadwal pelaksanaannya belum selaras.",
        3: "RKJM dan RKT selaras dengan kebutuhan sekolah serta terdokumentasi dengan baik.",
        4: "RKJM dan RKT terintegrasi penuh, berbasis evaluasi, termonitor, dan dievaluasi berkala.",
    },
    "7.3": {
        0: "Tidak ada peraturan akademik, tata tertib, maupun SOP layanan sekolah.",
        1: "Pedoman tidak mutakhir atau tidak dijalankan dalam operasional harian.",
        2: "Sebagian SOP/tata tertib tersedia, tetapi konsistensi penerapan antar-unit masih rendah.",
        3: "Pedoman dan SOP dijalankan cukup konsisten pada mayoritas layanan administrasi/akademik.",
        4: "Pedoman dan SOP mutakhir, dipatuhi seluruh warga sekolah, dan ditinjau berkala.",
    },
    "7.4": {
        0: "Tidak ada pengelolaan SIM sekolah (Dapodik, e-Rapor, sistem administrasi).",
        1: "Pembaruan data sering terlambat dan banyak inkonsistensi antar-aplikasi.",
        2: "SIM berjalan sebagian, tetapi sinkronisasi dan validasi data belum rutin.",
        3: "Dapodik, e-Rapor, dan sistem informasi dikelola mutakhir dan cukup tertib.",
        4: "SIM terkelola terintegrasi, valid, mutakhir, aman, dan mendukung pengambilan keputusan.",
    },
    "7.5": {
        0: "Tidak ada kemitraan dengan Komite, orang tua, instansi, maupun DUDIKA.",
        1: "Komunikasi sangat terbatas tanpa SK komite, MoU, atau catatan pertemuan.",
        2: "Ada kerja sama/komite, tetapi keterlibatan aktif dalam program sekolah/PKL masih terbatas.",
        3: "Kemitraan aktif dan terdokumentasi dengan komite, wali murid, serta mitra relevan.",
        4: "Kemitraan strategis berkelanjutan (termasuk DUDIKA) dengan bukti MoU, rapat, dan dampak nyata.",
    },
    # 8. STANDAR PENILAIAN PENDIDIKAN (8.1 - 8.5)
    "8.1": {
        0: "Tidak ada kisi-kisi, instrumen asesmen formatif/sumatif, maupun rubrik penilaian.",
        1: "Instrumen sangat terbatas dan banyak yang tidak selaras dengan tujuan pembelajaran.",
        2: "Instrumen tersedia pada sebagian mapel, tetapi rubrik penskoran belum merata.",
        3: "Kisi-kisi, instrumen, dan rubrik selaras tujuan pembelajaran pada mayoritas mapel.",
        4: "Instrumen dan rubrik lengkap, valid, selaras tujuan pembelajaran, dan ditelaah berkala.",
    },
    "8.2": {
        0: "Tidak ada bukti penilaian pengetahuan, keterampilan/praktik, maupun sikap/karakter.",
        1: "Penilaian didominasi satu teknik saja tanpa instrumen observasi/praktik.",
        2: "Tiga aspek mulai dinilai, tetapi variasi teknik dan dokumentasinya belum merata.",
        3: "Pengetahuan, keterampilan, dan sikap dinilai bervariasi dan terdokumentasi baik.",
        4: "Penilaian komprehensif, berimbang, objektif, dan terdokumentasi pada seluruh rombel.",
    },
    "8.3": {
        0: "Tidak ada analisis hasil asesmen maupun pemetaan ketercapaian tujuan pembelajaran.",
        1: "Analisis sangat minim dan tidak memuat rincian per indikator/siswa.",
        2: "Analisis dilakukan pada sebagian mapel, tetapi pemanfaatan pemetaannya belum konsisten.",
        3: "Analisis hasil asesmen berjalan teratur pada mayoritas mapel untuk memetakan capaian.",
        4: "Analisis sistematis, akurat, dan menjadi dasar langsung perencanaan remedial/pengayaan.",
    },
    "8.4": {
        0: "Tidak ada program maupun bukti pelaksanaan remedial dan pengayaan.",
        1: "Tindak lanjut hanya berupa catatan informal tanpa jadwal atau daftar hadir.",
        2: "Remedial/pengayaan berjalan pada sebagian mapel, tetapi evaluasi hasilnya belum terdokumentasi.",
        3: "Program remedial dan pengayaan terlaksana cukup konsisten berdasarkan analisis hasil.",
        4: "Remedial dan pengayaan terstruktur, terdokumentasi penuh, dan terukur peningkatannya.",
    },
    "8.5": {
        0: "Tidak ada pelaporan hasil belajar (Rapor/leger) maupun komunikasi ke orang tua/wali.",
        1: "Pelaporan sering terlambat atau arsip leger/tanda terima tidak lengkap.",
        2: "Rapor tersampaikan, tetapi dokumentasi komunikasi/umpan balik ke wali murid masih terbatas.",
        3: "Pelaporan objektif, tepat waktu, dan terdokumentasi baik pada mayoritas tingkat.",
        4: "Pelaporan transparan, akurat, tepat waktu, disertai komunikasi aktif dan arsip tanda terima lengkap.",
    },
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


def get_pedoman_indikator(kode: str, snp: str = "") -> dict[int, str]:
    kode_clean = str(kode or "").strip()
    rubrik_butir = RUBRIK_INDIKATOR.get(kode_clean)
    if rubrik_butir:
        return {s: str(rubrik_butir.get(s, RUBRIK_SKOR.get(s, ""))) for s in range(5)}
    if snp:
        return get_pedoman_snp(snp)
    return {s: str(RUBRIK_SKOR.get(s, "")) for s in range(5)}


def ringkas_contoh_bukti(bukti_dukung: str, max_len: int = 75) -> str:
    teks = (bukti_dukung or "").strip()
    if not teks:
        return "Contoh: bukti fisik tersedia"
    potongan = teks.split(",")[0].strip().rstrip(".")
    if len(potongan) > max_len:
        potongan = potongan[: max_len - 3].rsplit(" ", 1)[0] + "..."
    return f"Contoh: {potongan} tersedia"
