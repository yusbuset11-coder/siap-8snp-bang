import json
import os
import sqlite3
from datetime import datetime
from io import BytesIO

import pandas as pd
import streamlit as st
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from config.indikator_8snp import (
    RUBRIK_SKOR,
    SNP_LIST,
    get_indikator_items,
    get_pedoman_indikator,
    get_pedoman_snp,
    ringkas_contoh_bukti,
)

st.set_page_config(page_title="SIAP-8SNP", page_icon="🏫", layout="wide")

DB_PATH = "data/instrumen_8snp.db"
MENU_REKAP = "C. Rekapitulasi & Kesimpulan (D)"
MENU_PEDOMAN = "Pedoman Penskoran 8 SNP"
JENJANG_OPTIONS = ["SMK", "SMA", "SLB"]
DELETE_PASSWORD = os.getenv("SIAP_8SNP_DELETE_PIN", "admin123")
APP_CREDIT = os.getenv(
    "SIAP_8SNP_CREDIT",
    "Dikembangkan oleh Yustinus Budi Setyanta — PS Cabdin Bangkalan",
)
SKOR_MAKS_PER_SNP = 20
TOTAL_SKOR_MAKS = SKOR_MAKS_PER_SNP * len(SNP_LIST)  # 160

BULAN_ID = {
    1: "Januari", 2: "Februari", 3: "Maret", 4: "April", 5: "Mei", 6: "Juni",
    7: "Juli", 8: "Agustus", 9: "September", 10: "Oktober", 11: "November", 12: "Desember",
}


def format_tanggal_indonesia(dt: datetime | None = None) -> str:
    now = dt or datetime.now()
    return f"{now.day} {BULAN_ID[now.month]} {now.year}"


def kategori_mutu(nilai_akhir: float) -> str:
    if nilai_akhir >= 86:
        return "86–100 (Sangat Baik)"
    if nilai_akhir >= 71:
        return "71–85 (Baik)"
    if nilai_akhir >= 56:
        return "56–70 (Cukup)"
    return "< 56 (Kurang)"


def _fmt_pct_id(val: float) -> str:
    return f"{val:.1f}%".replace(".", ",")


def generate_kesimpulan_otomatis(
    rekap_rows: list[dict],
    all_detail_rows: list[dict],
    tahun_pelajaran: str = "",
) -> dict[str, str]:
    valid_rekap = [r for r in rekap_rows if r.get("snp")]
    if not valid_rekap:
        return {"kekuatan": "", "kelemahan": "", "rekomendasi": ""}

    ranked = []
    for r in valid_rekap:
        per = int(r.get("skor_perolehan", 0))
        pct = (per / SKOR_MAKS_PER_SNP) * 100.0
        ranked.append((per, pct, str(r["snp"])))

    desc = sorted(ranked, key=lambda x: (-x[0], x[2]))
    top2 = desc[:2]
    next_good = [x for x in desc[2:] if x[1] >= 80.0]

    top_txt = " dan ".join(
        f"{nama} ({per}/{SKOR_MAKS_PER_SNP}; {_fmt_pct_id(pct)})"
        for per, pct, nama in top2
    )
    if next_good:
        extra_names = " dan ".join(nama.split(". ", 1)[-1].title() for _, _, nama in next_good)
        same_score = len({x[0] for x in next_good}) == 1
        p0, pct0, _ = next_good[0]
        if same_score and len(next_good) > 1:
            kekuatan = (
                f"Standar dengan capaian tertinggi adalah {top_txt}, diikuti {extra_names} "
                f"(masing-masing {p0}/{SKOR_MAKS_PER_SNP}; {_fmt_pct_id(pct0)})."
            )
        else:
            extra_txt = ", ".join(
                f"{nama} ({per}/{SKOR_MAKS_PER_SNP}; {_fmt_pct_id(pct)})"
                for per, pct, nama in next_good
            )
            kekuatan = f"Standar dengan capaian tertinggi adalah {top_txt}, diikuti {extra_txt}."
    else:
        kekuatan = f"Standar dengan capaian tertinggi adalah {top_txt}."

    skor_0 = [str(d.get("Kode", "")).strip() for d in all_detail_rows if int(d.get("Skor", -1)) == 0 and d.get("Kode")]
    skor_1 = [str(d.get("Kode", "")).strip() for d in all_detail_rows if int(d.get("Skor", -1)) == 1 and d.get("Kode")]
    skor_2 = [str(d.get("Kode", "")).strip() for d in all_detail_rows if int(d.get("Skor", -1)) == 2 and d.get("Kode")]

    asc = sorted(ranked, key=lambda x: (x[0], x[2]))
    low2 = asc[:2]
    low_txt = " dan ".join(
        f"{nama} ({per}/{SKOR_MAKS_PER_SNP}; {_fmt_pct_id(pct)})"
        for per, pct, nama in low2
    )
    bagian_indikator = []
    if skor_0:
        bagian_indikator.append(f"{', '.join(skor_0)} (skor 0)")
    if skor_1:
        bagian_indikator.append(f"{', '.join(skor_1)} (skor 1)")
    if bagian_indikator:
        kelemahan = (
            f"Standar yang perlu diprioritaskan untuk ditingkatkan adalah {low_txt}, "
            f"khususnya indikator bernilai rendah: {' serta '.join(bagian_indikator)}."
        )
    else:
        kelemahan = f"Standar yang perlu diprioritaskan untuk ditingkatkan adalah {low_txt}."

    tp_clean = (tahun_pelajaran or "").replace(" ", "")
    target_tp = f"TP {tp_clean}" if tp_clean and tp_clean != "-" else "tahun pelajaran berjalan"
    poin_rek = []
    if skor_0:
        poin_rek.append(
            f"1) Segera penuhi bukti fisik dan pelaksanaan pada indikator berskor 0 ({', '.join(skor_0)});"
        )
    if skor_1:
        no = len(poin_rek) + 1
        poin_rek.append(
            f"{no}) Perkuat perencanaan, dokumentasi, dan implementasi pada indikator berskor 1 ({', '.join(skor_1)});"
        )
    if skor_2:
        no = len(poin_rek) + 1
        poin_rek.append(
            f"{no}) Lengkapi bukti fisik pada indikator berskor 2 ({', '.join(skor_2)})."
        )
    if not poin_rek:
        poin_rek.append(
            "1) Pertahankan praktik baik pada seluruh SNP dan lakukan pemutakhiran bukti fisik secara berkala."
        )
    rekomendasi = " ".join(poin_rek) + f" Target pemenuhan: akhir Semester Genap {target_tp}."

    return {
        "kekuatan": kekuatan,
        "kelemahan": kelemahan,
        "rekomendasi": rekomendasi,
    }


def sync_catatan_dengan_skor(
    skor_key: str,
    prev_skor_key: str,
    cat_key: str,
    kode: str,
    snp: str,
    force_fill: bool = False,
) -> None:
    skor_baru = int(st.session_state.get(skor_key, 0))
    skor_lama = int(st.session_state.get(prev_skor_key, skor_baru))
    pedoman = get_pedoman_indikator(kode, snp)

    teks_baru = str(pedoman.get(skor_baru, "")).strip()
    teks_lama = str(pedoman.get(skor_lama, "")).strip()
    cat_saat_ini = str(st.session_state.get(cat_key, "")).strip()

    if force_fill or cat_saat_ini == "" or cat_saat_ini == teks_lama:
        st.session_state[cat_key] = teks_baru

    st.session_state[prev_skor_key] = skor_baru


def init_db() -> None:
    os.makedirs("data", exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pemantauan_8snp (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tanggal TEXT,
                tahun_pelajaran TEXT,
                kota TEXT,
                npsn TEXT,
                jenjang TEXT,
                status_sekolah TEXT,
                nama_sekolah TEXT,
                alamat_sekolah TEXT,
                kepala_sekolah_nip TEXT,
                petugas TEXT,
                nip_jabatan TEXT,
                snp TEXT,
                skor_perolehan INTEGER,
                skor_maks INTEGER,
                persen REAL,
                kategori TEXT,
                detail_json TEXT,
                kekuatan TEXT,
                kelemahan TEXT,
                rekomendasi TEXT,
                status_data TEXT DEFAULT 'Final'
            )
            """
        )
        cols_info = [r[1] for r in conn.execute("PRAGMA table_info(pemantauan_8snp)").fetchall()]
        if "status_data" not in cols_info:
            conn.execute("ALTER TABLE pemantauan_8snp ADD COLUMN status_data TEXT DEFAULT 'Final'")
        conn.execute(
            "UPDATE pemantauan_8snp SET status_data = 'Final' WHERE status_data IS NULL OR TRIM(status_data) = ''"
        )


def load_snp_into_session(snp: str, detail_rows: list[dict]) -> None:
    items = get_indikator_items(snp)
    for i, _entry in enumerate(items, start=1):
        saved = detail_rows[i - 1] if i - 1 < len(detail_rows) else {}
        skor_val = int(saved.get("Skor", 0))
        if skor_val not in (0, 1, 2, 3, 4):
            skor_val = 0
        st.session_state[f"skor_{snp}_{i}"] = skor_val
        st.session_state[f"prev_skor_{snp}_{i}"] = skor_val
        st.session_state[f"cat_{snp}_{i}"] = str(saved.get("Catatan Temuan", saved.get("Catatan", "")))
        st.session_state[f"link_{snp}_{i}"] = str(saved.get("Tautan Bukti", ""))


def maybe_autoload_snp_from_db(snp: str, npsn_val: str) -> None:
    """Memuat draf/data tersimpan untuk (npsn, snp) saat berpindah SNP jika belum pernah dimuat."""
    if snp not in SNP_LIST or st.session_state.edit_id is not None:
        return
    npsn_key = (npsn_val or "").strip() or "DRAFT-NPSN"
    loaded_map: dict[str, str] = st.session_state.setdefault("loaded_snp_keys", {})
    marker = f"{npsn_key}::{snp}"
    if loaded_map.get(snp) == marker:
        return

    with sqlite3.connect(DB_PATH) as conn:
        row = conn.execute(
            """
            SELECT detail_json FROM pemantauan_8snp
            WHERE npsn = ? AND snp = ?
            ORDER BY id DESC LIMIT 1
            """,
            (npsn_key, snp),
        ).fetchone()

    if row and row[0]:
        try:
            detail_rows = json.loads(row[0] or "[]")
        except json.JSONDecodeError:
            detail_rows = []
        load_snp_into_session(snp, detail_rows)

    loaded_map[snp] = marker


def queue_record_for_edit(record_id: int) -> None:
    with sqlite3.connect(DB_PATH) as conn:
        row = conn.execute(
            """
            SELECT id, tahun_pelajaran, kota, npsn, jenjang, status_sekolah,
                   nama_sekolah, alamat_sekolah, kepala_sekolah_nip, petugas,
                   nip_jabatan, snp, detail_json, kekuatan, kelemahan, rekomendasi,
                   COALESCE(status_data, 'Final')
            FROM pemantauan_8snp WHERE id = ?
            """,
            (record_id,),
        ).fetchone()
    if not row:
        return

    (
        _, tp, kota, npsn, jenjang, status_sk, sekolah, alamat, ks_nip,
        petugas, nip_jab, snp, detail_json, kuat, lemah, rek, status_data,
    ) = row
    try:
        detail_rows = json.loads(detail_json or "[]")
    except json.JSONDecodeError:
        detail_rows = []

    st.session_state.pending_edit = {
        "edit_id": record_id,
        "tahun_pelajaran": tp or "",
        "kota": kota or "",
        "npsn": npsn or "",
        "jenjang": jenjang or "SMK",
        "status_sekolah": status_sk if status_sk in ("Negeri", "Swasta") else "Negeri",
        "nama_sekolah": sekolah or "",
        "alamat_sekolah": alamat or "",
        "kepala_sekolah_nip": ks_nip or "",
        "petugas": petugas or "",
        "nip_jabatan": nip_jab or "",
        "snp": snp,
        "detail_rows": detail_rows,
        "kekuatan": kuat or "",
        "kelemahan": lemah or "",
        "rekomendasi": rek or "",
        "status_data": status_data if status_data in ("Draft", "Final") else "Final",
    }


def apply_pending_edit_if_any() -> None:
    pending = st.session_state.pop("pending_edit", None)
    if not pending:
        return

    jenjang_val = str(pending.get("jenjang") or "SMK").strip().upper()
    st.session_state.edit_id = pending["edit_id"]
    st.session_state.edit_status_data = pending.get("status_data", "Final")
    st.session_state.input_tp = pending["tahun_pelajaran"]
    st.session_state.input_kota = pending["kota"]
    st.session_state.input_npsn = pending["npsn"]
    st.session_state.input_jenjang = jenjang_val if jenjang_val in JENJANG_OPTIONS else "SMK"
    st.session_state.input_status = pending["status_sekolah"]
    st.session_state.input_sekolah = pending["nama_sekolah"]
    st.session_state.input_alamat = pending["alamat_sekolah"]
    st.session_state.input_ks = pending["kepala_sekolah_nip"]
    st.session_state.input_petugas = pending["petugas"]
    st.session_state.input_nip_jab = pending["nip_jabatan"]
    st.session_state.input_kuat = pending["kekuatan"]
    st.session_state.input_lemah = pending["kelemahan"]
    st.session_state.input_rek = pending["rekomendasi"]

    snp = pending["snp"]
    if snp in SNP_LIST:
        st.session_state.menu_aktif = snp
        load_snp_into_session(snp, pending["detail_rows"])
        npsn_key = (pending["npsn"] or "").strip() or "DRAFT-NPSN"
        st.session_state.setdefault("loaded_snp_keys", {})[snp] = f"{npsn_key}::{snp}"


def get_school_records(df_db: pd.DataFrame) -> dict[str, dict]:
    schools: dict[str, dict] = {}
    if df_db.empty:
        return schools
    for _, r in df_db.iterrows():
        npsn_val = str(r.get("npsn") or "").strip()
        nama_val = str(r.get("nama_sekolah") or "").strip()
        key = f"{npsn_val or '-'} — {nama_val or 'Tanpa Nama'}"
        if key not in schools:
            schools[key] = dict(r)
    return schools


def apply_school_to_form(rec: dict) -> None:
    jenjang_val = str(rec.get("jenjang") or "SMK").strip().upper()
    st.session_state.input_tp = str(rec.get("tahun_pelajaran") or st.session_state.input_tp)
    st.session_state.input_kota = str(rec.get("kota") or "")
    st.session_state.input_npsn = str(rec.get("npsn") or "")
    st.session_state.input_jenjang = jenjang_val if jenjang_val in JENJANG_OPTIONS else "SMK"
    st_status = str(rec.get("status_sekolah") or "Negeri")
    st.session_state.input_status = st_status if st_status in ("Negeri", "Swasta") else "Negeri"
    st.session_state.input_sekolah = str(rec.get("nama_sekolah") or "")
    st.session_state.input_alamat = str(rec.get("alamat_sekolah") or "")
    st.session_state.input_ks = str(rec.get("kepala_sekolah_nip") or "")
    st.session_state.input_petugas = str(rec.get("petugas") or "")
    st.session_state.input_nip_jab = str(rec.get("nip_jabatan") or "")
    st.session_state.input_kuat = str(rec.get("kekuatan") or "")
    st.session_state.input_lemah = str(rec.get("kelemahan") or "")
    st.session_state.input_rek = str(rec.get("rekomendasi") or "")
    st.session_state.loaded_snp_keys = {}


def build_rows_from_session(snp: str) -> list[dict]:
    items = get_indikator_items(snp)
    rows_payload = []
    for i, entry in enumerate(items, start=1):
        kode = entry["kode"]
        indikator = entry["indikator"]
        bukti_rujukan = entry["bukti_dukung"]
        skor = int(st.session_state.get(f"skor_{snp}_{i}", 0))
        catatan = str(st.session_state.get(f"cat_{snp}_{i}", "")).strip()
        t_clean = str(st.session_state.get(f"link_{snp}_{i}", "")).strip()
        if t_clean:
            status_t = "Valid" if t_clean.startswith(("https://", "http://")) else "Perlu Cek"
        else:
            status_t = "Kosong"
        rows_payload.append(
            {
                "Kode": kode,
                "Aspek / Indikator Pemantauan": indikator,
                "Bukti Fisik Rujukan": bukti_rujukan,
                "Skor": skor,
                "Catatan Temuan": catatan,
                "Tautan Bukti": t_clean,
                "Status Tautan": status_t,
            }
        )
    return rows_payload


def simpan_pemantauan(
    status_data: str,
    tgl_str: str,
    tp_val: str,
    kota_val: str,
    npsn_val: str,
    jenjang_val: str,
    status_sk_val: str,
    sekolah_val: str,
    alamat_val: str,
    ks_val: str,
    petugas_val: str,
    nip_jab_val: str,
    snp_val: str,
    skor_total: int,
    pct_val: float,
    kat_val: str,
    rows_payload: list[dict],
    force_new_record: bool = False,
) -> tuple[bool, int]:
    detail_str = json.dumps(rows_payload, ensure_ascii=False)
    kuat_val = st.session_state.input_kuat
    lemah_val = st.session_state.input_lemah
    rek_val = st.session_state.input_rek

    target_id = None if force_new_record else st.session_state.edit_id
    is_update = target_id is not None

    with sqlite3.connect(DB_PATH) as conn:
        if target_id is None and status_data == "Draft":
            existing_draft = conn.execute(
                """
                SELECT id FROM pemantauan_8snp
                WHERE npsn = ? AND snp = ? AND COALESCE(status_data, 'Final') = 'Draft'
                ORDER BY id DESC LIMIT 1
                """,
                (npsn_val, snp_val),
            ).fetchone()
            if existing_draft:
                target_id = int(existing_draft[0])
                is_update = True

        if target_id is not None:
            conn.execute(
                """
                UPDATE pemantauan_8snp
                SET tanggal=?, tahun_pelajaran=?, kota=?, npsn=?, jenjang=?, status_sekolah=?,
                    nama_sekolah=?, alamat_sekolah=?, kepala_sekolah_nip=?, petugas=?,
                    nip_jabatan=?, snp=?, skor_perolehan=?, skor_maks=?, persen=?,
                    kategori=?, detail_json=?, kekuatan=?, kelemahan=?, rekomendasi=?,
                    status_data=?
                WHERE id=?
                """,
                (
                    tgl_str, tp_val, kota_val, npsn_val, jenjang_val, status_sk_val,
                    sekolah_val, alamat_val, ks_val, petugas_val, nip_jab_val,
                    snp_val, skor_total, SKOR_MAKS_PER_SNP, pct_val, kat_val,
                    detail_str, kuat_val, lemah_val, rek_val, status_data,
                    target_id,
                ),
            )
            if not force_new_record:
                st.session_state.edit_id = None
                st.session_state.edit_status_data = "Final"
            return is_update, int(target_id)

        cur = conn.execute(
            """
            INSERT INTO pemantauan_8snp (
                tanggal, tahun_pelajaran, kota, npsn, jenjang, status_sekolah,
                nama_sekolah, alamat_sekolah, kepala_sekolah_nip, petugas,
                nip_jabatan, snp, skor_perolehan, skor_maks, persen,
                kategori, detail_json, kekuatan, kelemahan, rekomendasi,
                status_data
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """,
            (
                tgl_str, tp_val, kota_val, npsn_val, jenjang_val, status_sk_val,
                sekolah_val, alamat_val, ks_val, petugas_val, nip_jab_val,
                snp_val, skor_total, SKOR_MAKS_PER_SNP, pct_val, kat_val,
                detail_str, kuat_val, lemah_val, rek_val, status_data,
            ),
        )
        return False, int(cur.lastrowid)


def _set_cell_shading(cell, fill_hex: str) -> None:
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def _set_cell_margins(cell, top: int = 75, bottom: int = 75, left: int = 100, right: int = 100) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_table_borders(table, color: str = "94A3B8", sz: str = "4") -> None:
    tblPr = table._tbl.tblPr
    tblPr.append(
        parse_xml(
            f"""
            <w:tblBorders {nsdecls("w")}>
                <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            </w:tblBorders>
            """
        )
    )


def _set_table_indent_cm(table, indent_cm: float) -> None:
    tblPr = table._tbl.tblPr
    existing = tblPr.find(qn("w:tblInd"))
    if existing is not None:
        tblPr.remove(existing)
    tbl_ind = OxmlElement("w:tblInd")
    tbl_ind.set(qn("w:w"), str(int(round(indent_cm * 567))))
    tbl_ind.set(qn("w:type"), "dxa")
    tblPr.append(tbl_ind)


def _set_table_fixed_layout(table, col_widths_cm: list[float]) -> None:
    total_dxa = int(round(sum(col_widths_cm) * 567))
    tblPr = table._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout"):
        existing = tblPr.find(qn(tag))
        if existing is not None:
            tblPr.remove(existing)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_dxa))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)

    tblGrid = table._tbl.tblGrid
    if tblGrid is not None:
        table._tbl.remove(tblGrid)
    new_grid = OxmlElement("w:tblGrid")
    for w_cm in col_widths_cm:
        gridCol = OxmlElement("w:gridCol")
        gridCol.set(qn("w:w"), str(int(round(w_cm * 567))))
        new_grid.append(gridCol)
    table._tbl.insert(1, new_grid)

    for row in table.rows:
        for idx, w_cm in enumerate(col_widths_cm):
            cell = row.cells[idx]
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW")
                tcPr.append(tcW)
            tcW.set(qn("w:w"), str(int(round(w_cm * 567))))
            tcW.set(qn("w:type"), "dxa")


def _set_row_cant_split(row) -> None:
    row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))


def _set_row_header(row) -> None:
    row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))


def to_excel_bytes(ident: dict, df_rekap: pd.DataFrame, df_detail: pd.DataFrame, kesimpulan: dict) -> bytes:
    buf = BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        wb = writer.book
        navy = PatternFill("solid", fgColor="0F2942")
        sub = PatternFill("solid", fgColor="E2E8F0")
        hdr = PatternFill("solid", fgColor="1E3A5F")
        zebra = PatternFill("solid", fgColor="F8FAFC")
        thin = Side(style="thin", color="CBD5E1")
        border = Border(left=thin, right=thin, top=thin, bottom=thin)

        f_title = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
        f_hdr = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
        f_body = Font(name="Calibri", size=11, color="0F172A")
        f_bold = Font(name="Calibri", size=11, bold=True, color="0F172A")

        ws = wb.create_sheet("Rekapitulasi_8SNP")
        max_c = max(len(df_rekap.columns), 5)
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_c)
        ws["A1"] = f"INSTRUMEN PEMANTAUAN DAN EVALUASI 8 SNP — TP {ident.get('Tahun Pelajaran', '-')}"
        ws["A1"].font, ws["A1"].fill = f_title, navy
        ws["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
        ws.row_dimensions[1].height = 32

        ident_items = [
            ("Nama Satuan Pendidikan", ident.get("Nama Satuan Pendidikan", "-")),
            ("NPSN / Jenjang / Status", f"{ident.get('NPSN', '-')} / {ident.get('Jenjang', '-')} / {ident.get('Status', '-')}"),
            ("Alamat Lengkap Sekolah", ident.get("Alamat Lengkap Sekolah", "-")),
            ("Nama Kepala Sekolah / NIP", ident.get("Nama Kepala Sekolah / NIP", "-")),
            ("Nama Pengawas / Tim Monev", ident.get("Nama Pengawas / Tim Monev", "-")),
            ("NIP / Jabatan Petugas", ident.get("NIP / Jabatan Petugas", "-")),
            ("Hari / Tanggal Pemantauan", ident.get("Hari / Tanggal Pemantauan", "-")),
        ]
        r_ptr = 3
        for lbl, val in ident_items:
            ws.cell(row=r_ptr, column=1, value=lbl).font = f_bold
            ws.merge_cells(start_row=r_ptr, start_column=2, end_row=r_ptr, end_column=max_c)
            ws.cell(row=r_ptr, column=2, value=val).font = f_body
            for c in range(1, max_c + 1):
                ws.cell(row=r_ptr, column=c).border = border
                ws.cell(row=r_ptr, column=c).fill = sub if c == 1 else PatternFill(fill_type=None)
            r_ptr += 1

        r_ptr += 1
        ws.merge_cells(start_row=r_ptr, start_column=1, end_row=r_ptr, end_column=max_c)
        ws.cell(row=r_ptr, column=1, value="C. REKAPITULASI HASIL PEMANTAUAN 8 SNP").font = f_bold
        r_ptr += 1

        hdr_row = r_ptr
        for j, col in enumerate(df_rekap.columns, start=1):
            cell = ws.cell(row=hdr_row, column=j, value=col)
            cell.font, cell.fill, cell.border = f_hdr, hdr, border
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.row_dimensions[hdr_row].height = 28

        for i, row in enumerate(df_rekap.itertuples(index=False), start=hdr_row + 1):
            fill = zebra if i % 2 == 0 else PatternFill(fill_type=None)
            for j, val in enumerate(row, start=1):
                col = str(df_rekap.columns[j - 1])
                cell = ws.cell(row=i, column=j, value=val)
                cell.font = f_body
                if fill.fill_type:
                    cell.fill = fill
                cell.border = border
                if col in {"Skor Maksimal", "Skor Perolehan", "No", "Status Data"}:
                    cell.alignment = Alignment(horizontal="center", vertical="center")
                elif col == "Persentase (%)":
                    cell.number_format = "0.0"
                    cell.alignment = Alignment(horizontal="center", vertical="center")
                else:
                    cell.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
            ws.row_dimensions[i].height = 25

        tot_r = hdr_row + len(df_rekap) + 1
        tot_maks = int(df_rekap["Skor Maksimal"].sum()) if "Skor Maksimal" in df_rekap.columns else TOTAL_SKOR_MAKS
        tot_per = int(df_rekap["Skor Perolehan"].sum()) if "Skor Perolehan" in df_rekap.columns else 0
        pct_tot = (tot_per / tot_maks * 100.0) if tot_maks else 0.0
        for j, col in enumerate(df_rekap.columns, start=1):
            cell = ws.cell(row=tot_r, column=j)
            cell.font, cell.fill, cell.border = f_bold, sub, border
            if col == "Komponen Standar Nasional Pendidikan":
                cell.value = "TOTAL KESELURUHAN 8 SNP"
                cell.alignment = Alignment(horizontal="left", vertical="center")
            elif col == "Skor Maksimal":
                cell.value = tot_maks
                cell.alignment = Alignment(horizontal="center", vertical="center")
            elif col == "Skor Perolehan":
                cell.value = tot_per
                cell.alignment = Alignment(horizontal="center", vertical="center")
            elif col == "Persentase (%)":
                cell.value = round(pct_tot, 1)
                cell.number_format = "0.0"
                cell.alignment = Alignment(horizontal="center", vertical="center")
            elif col == "Status Data":
                cell.value = kategori_mutu(pct_tot)
                cell.alignment = Alignment(horizontal="center", vertical="center")
            else:
                cell.value = ""
        ws.row_dimensions[tot_r].height = 26

        r_ptr = tot_r + 2
        for k, v in [
            ("D.1 Kekuatan Utama", kesimpulan.get("kekuatan", "-")),
            ("D.2 Aspek yang Perlu Ditingkatkan", kesimpulan.get("kelemahan", "-")),
            ("D.3 Rekomendasi Tindak Lanjut", kesimpulan.get("rekomendasi", "-")),
        ]:
            ws.cell(row=r_ptr, column=1, value=k).font = f_bold
            ws.cell(row=r_ptr, column=1).border = border
            ws.cell(row=r_ptr, column=1).fill = sub
            ws.merge_cells(start_row=r_ptr, start_column=2, end_row=r_ptr, end_column=max_c)
            ws.cell(row=r_ptr, column=2, value=v or "-").font = f_body
            ws.cell(row=r_ptr, column=2).alignment = Alignment(wrap_text=True, vertical="top")
            for c in range(2, max_c + 1):
                ws.cell(row=r_ptr, column=c).border = border
            ws.row_dimensions[r_ptr].height = 46
            r_ptr += 1

        sum_w = {1: 30, 2: 44, 3: 20, 4: 18, 5: 18, 6: 18}
        for c_idx, w in sum_w.items():
            ws.column_dimensions[get_column_letter(c_idx)].width = w
        ws.views.sheetView[0].showGridLines = True

        ws_d = wb.create_sheet("Rincian_Indikator")
        max_d = max(len(df_detail.columns), 1)
        ws_d.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_d)
        ws_d["A1"] = "B. RINCIAN BUTIR PEMANTAUAN 8 SNP (SKALA 0–4)"
        ws_d["A1"].font, ws_d["A1"].fill = f_title, navy
        ws_d["A1"].alignment = Alignment(horizontal="left", vertical="center", indent=1)
        ws_d.row_dimensions[1].height = 30

        for j, col in enumerate(df_detail.columns, start=1):
            cell = ws_d.cell(row=3, column=j, value=col)
            cell.font, cell.fill, cell.border = f_hdr, hdr, border
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws_d.row_dimensions[3].height = 28

        det_w = {
            "SNP": 28, "Kode": 9, "Aspek / Indikator Pemantauan": 46,
            "Bukti Fisik Rujukan": 38, "Skor": 8, "Catatan Temuan": 36,
            "Tautan Bukti": 32, "Status Tautan": 14,
        }
        for i, row in enumerate(df_detail.itertuples(index=False), start=4):
            fill = zebra if i % 2 == 0 else PatternFill(fill_type=None)
            max_lines = 1
            for j, val in enumerate(row, start=1):
                col = str(df_detail.columns[j - 1])
                cell = ws_d.cell(row=i, column=j, value=val)
                cell.font = f_bold if col == "Skor" else f_body
                if fill.fill_type:
                    cell.fill = fill
                cell.border = border
                cell.alignment = Alignment(
                    horizontal="center" if col in {"Kode", "Skor", "Status Tautan"} else "left",
                    vertical="top",
                    wrap_text=True,
                )
                w_est = max(det_w.get(col, 22) - 3, 8)
                txt = "" if val is None else str(val)
                lines = sum(max(1, (len(ln) + w_est - 1) // w_est) for ln in (txt.splitlines() or [""]))
                max_lines = max(max_lines, lines)
            ws_d.row_dimensions[i].height = max(26, max_lines * 17 + 8)

        for j, col in enumerate(df_detail.columns, start=1):
            ws_d.column_dimensions[get_column_letter(j)].width = det_w.get(col, 24)
        ws_d.freeze_panes = "A4"
        ws_d.views.sheetView[0].showGridLines = True

        if "Sheet" in wb.sheetnames and len(wb.sheetnames) > 1:
            wb.remove(wb["Sheet"])
    return buf.getvalue()


def to_docx_bytes(ident: dict, rekap_rows: list[dict], detail_rows: list[dict], kesimpulan: dict) -> bytes:
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
    sec.top_margin = sec.bottom_margin = Cm(1.1)
    sec.left_margin = sec.right_margin = Cm(1.2)
    total_w = 27.3

    style_normal = doc.styles["Normal"]
    style_normal.font.name = "Calibri"
    style_normal.font.size = Pt(11)
    style_normal.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    p_t = doc.add_paragraph()
    p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t.paragraph_format.space_before = Pt(0)
    p_t.paragraph_format.space_after = Pt(2)
    r_t = p_t.add_run("INSTRUMEN PEMANTAUAN DAN EVALUASI\nDELAPAN STANDAR NASIONAL PENDIDIKAN (8 SNP)")
    r_t.bold, r_t.font.size = True, Pt(15)
    r_t.font.color.rgb = RGBColor(0x0F, 0x29, 0x42)

    p_tp = doc.add_paragraph()
    p_tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tp.paragraph_format.space_before = Pt(0)
    p_tp.paragraph_format.space_after = Pt(8)
    r_tp = p_tp.add_run(f"Tahun Pelajaran {ident.get('Tahun Pelajaran') or '20...... / 20......'}")
    r_tp.font.size = Pt(11.5)

    p_a = doc.add_paragraph()
    p_a.paragraph_format.space_before = Pt(4)
    p_a.paragraph_format.space_after = Pt(4)
    ra = p_a.add_run("A. IDENTITAS SATUAN PENDIDIKAN & PETUGAS PEMANTAUAN")
    ra.bold, ra.font.size = True, Pt(11.5)

    ident_fields = [
        ("Nama Satuan Pendidikan", ident.get("Nama Satuan Pendidikan", "")),
        ("NPSN / Jenjang / Status", f"{ident.get('NPSN', '')} / {ident.get('Jenjang', '')} / {ident.get('Status', '')}"),
        ("Alamat Lengkap Sekolah", ident.get("Alamat Lengkap Sekolah", "")),
        ("Nama Kepala Sekolah / NIP", ident.get("Nama Kepala Sekolah / NIP", "")),
        ("Nama Pengawas / Tim Monev", ident.get("Nama Pengawas / Tim Monev", "")),
        ("NIP / Jabatan Petugas", ident.get("NIP / Jabatan Petugas", "")),
        ("Hari / Tanggal Pemantauan", ident.get("Hari / Tanggal Pemantauan", "")),
    ]
    tbl_a = doc.add_table(rows=len(ident_fields), cols=2)
    tbl_a.alignment = WD_TABLE_ALIGNMENT.LEFT
    ident_indent_cm = 0.55
    _set_table_indent_cm(tbl_a, ident_indent_cm)
    _set_table_borders(tbl_a, "CBD5E1", "4")
    for r_i, (k, v) in enumerate(ident_fields):
        row = tbl_a.rows[r_i]
        _set_row_cant_split(row)
        _set_cell_shading(row.cells[0], "F1F5F9")
        _set_cell_margins(row.cells[0], 45, 45, 90, 90)
        _set_cell_margins(row.cells[1], 45, 45, 90, 90)
        p0 = row.cells[0].paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(k)
        r0.bold, r0.font.size = True, Pt(10.5)
        p1 = row.cells[1].paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(f": {v or '........................................'}")
        r1.font.size = Pt(10.5)
    _set_table_fixed_layout(tbl_a, [6.2, total_w - ident_indent_cm - 6.2])

    p_b = doc.add_paragraph()
    p_b.paragraph_format.space_before = Pt(10)
    p_b.paragraph_format.space_after = Pt(4)
    rb = p_b.add_run("B. INSTRUMEN PEMANTAUAN DELAPAN STANDAR NASIONAL PENDIDIKAN (8 SNP)")
    rb.bold, rb.font.size = True, Pt(11.5)

    grouped: dict[str, list[dict]] = {s: [] for s in SNP_LIST}
    for item in detail_rows:
        grouped.setdefault(item.get("SNP", SNP_LIST[0]), []).append(item)

    for snp in SNP_LIST:
        items_snp = grouped.get(snp, [])
        if not items_snp:
            items_snp = [
                {
                    "Kode": it["kode"],
                    "Aspek / Indikator Pemantauan": it["indikator"],
                    "Bukti Fisik Rujukan": it["bukti_dukung"],
                    "Skor": 0,
                    "Catatan Temuan": "Belum diinput",
                    "Tautan Bukti": "",
                }
                for it in get_indikator_items(snp)
            ]

        tbl_b = doc.add_table(rows=1, cols=8)
        tbl_b.alignment = WD_TABLE_ALIGNMENT.CENTER
        _set_table_borders(tbl_b, "94A3B8", "4")
        widths_b = [1.3, 10.6, 0.85, 0.85, 0.85, 0.85, 0.85, 11.15]

        r_snp = tbl_b.rows[0]
        _set_row_cant_split(r_snp)
        c_merge = r_snp.cells[0].merge(r_snp.cells[7])
        _set_cell_shading(c_merge, "0F2942")
        _set_cell_margins(c_merge, 65, 65, 90, 90)
        ps = c_merge.paragraphs[0]
        ps.paragraph_format.space_after = Pt(0)
        rs = ps.add_run(snp)
        rs.bold, rs.font.size = True, Pt(11)
        rs.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

        hdr = tbl_b.add_row()
        _set_row_header(hdr)
        _set_row_cant_split(hdr)
        for j, htxt in enumerate(
            ["No", "Aspek / Indikator Pemantauan", "0", "1", "2", "3", "4", "Bukti Fisik / Catatan Temuan"]
        ):
            cell = hdr.cells[j]
            _set_cell_shading(cell, "1E3A5F")
            _set_cell_margins(cell, 60, 60, 75, 75)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j not in (1, 7) else WD_ALIGN_PARAGRAPH.LEFT
            rh = p.add_run(htxt)
            rh.bold, rh.font.size = True, Pt(10.5)
            rh.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

        skor_sum = 0
        for it in items_snp:
            skor_val = int(it.get("Skor", 0))
            skor_sum += skor_val
            indikator_txt = it.get("Aspek / Indikator Pemantauan") or it.get("Indikator") or ""
            bukti_rujukan = it.get("Bukti Fisik Rujukan") or it.get("Bukti Dukung Wajib") or ""
            catatan_txt = it.get("Catatan Temuan") or it.get("Catatan") or "-"
            tautan_txt = it.get("Tautan Bukti") or ""

            row = tbl_b.add_row()
            _set_row_cant_split(row)
            for j in range(8):
                _set_cell_margins(row.cells[j], 60, 60, 75, 75)

            p0 = row.cells[0].paragraphs[0]
            p0.paragraph_format.space_after = Pt(0)
            p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p0.add_run(str(it.get("Kode", it.get("No", "")))).font.size = Pt(10.5)

            p1 = row.cells[1].paragraphs[0]
            p1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p1.paragraph_format.space_after = Pt(0)
            p1.add_run(str(indikator_txt)).font.size = Pt(10.5)

            for s_idx in range(5):
                ps_cell = row.cells[2 + s_idx].paragraphs[0]
                ps_cell.paragraph_format.space_after = Pt(0)
                ps_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r_chk = ps_cell.add_run("✓" if skor_val == s_idx else "")
                r_chk.bold = skor_val == s_idx
                r_chk.font.size = Pt(10.5)

            bukti_txt = f"Bukti: {bukti_rujukan}\nCatatan: {catatan_txt}"
            if tautan_txt:
                bukti_txt += f"\nTautan: {tautan_txt}"
            p7 = row.cells[7].paragraphs[0]
            p7.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p7.paragraph_format.space_after = Pt(0)
            p7.add_run(bukti_txt).font.size = Pt(10)

        tot_row = tbl_b.add_row()
        _set_row_cant_split(tot_row)
        c_lbl = tot_row.cells[0].merge(tot_row.cells[1])
        _set_cell_shading(c_lbl, "EEF2F6")
        _set_cell_margins(c_lbl, 60, 60, 85, 85)
        pl = c_lbl.paragraphs[0]
        pl.paragraph_format.space_after = Pt(0)
        rl = pl.add_run(f"Jumlah Skor {snp} (Maks. {SKOR_MAKS_PER_SNP})")
        rl.bold, rl.font.size = True, Pt(10.5)

        pct_snp = (skor_sum / SKOR_MAKS_PER_SNP) * 100.0
        c_val = tot_row.cells[2].merge(tot_row.cells[7])
        _set_cell_shading(c_val, "EEF2F6")
        _set_cell_margins(c_val, 60, 60, 85, 85)
        pv = c_val.paragraphs[0]
        pv.paragraph_format.space_after = Pt(0)
        rv = pv.add_run(f"Skor Perolehan: {skor_sum}   |   Persentase: {pct_snp:.1f}%")
        rv.bold, rv.font.size = True, Pt(10.5)

        _set_table_fixed_layout(tbl_b, widths_b)
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(0)
        p_sp.paragraph_format.space_after = Pt(6)

    p_c = doc.add_paragraph()
    p_c.paragraph_format.space_before = Pt(6)
    p_c.paragraph_format.space_after = Pt(4)
    rc = p_c.add_run("C. REKAPITULASI HASIL PEMANTAUAN 8 SNP")
    rc.bold, rc.font.size = True, Pt(11.5)

    tbl_c = doc.add_table(rows=1, cols=5)
    tbl_c.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(tbl_c, "94A3B8", "4")
    for j, htxt in enumerate(
        ["No", "Komponen Standar Nasional Pendidikan", "Skor Maksimal", "Skor Perolehan", "Persentase (%)"]
    ):
        cell = tbl_c.rows[0].cells[j]
        _set_cell_shading(cell, "0F2942")
        _set_cell_margins(cell, 65, 65, 85, 85)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j != 1 else WD_ALIGN_PARAGRAPH.LEFT
        rh = p.add_run(htxt)
        rh.bold, rh.font.size, rh.font.color.rgb = True, Pt(10.5), RGBColor(0xFF, 0xFF, 0xFF)

    tot_perolehan = 0
    for idx_s, r_item in enumerate(rekap_rows, start=1):
        row = tbl_c.add_row()
        _set_row_cant_split(row)
        per = int(r_item.get("skor_perolehan", 0))
        tot_perolehan += per
        pct = (per / SKOR_MAKS_PER_SNP) * 100.0
        vals = [str(idx_s), r_item.get("snp", ""), str(SKOR_MAKS_PER_SNP), str(per), f"{pct:.1f}%"]
        for j, v in enumerate(vals):
            cell = row.cells[j]
            _set_cell_margins(cell, 55, 55, 85, 85)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j != 1 else WD_ALIGN_PARAGRAPH.LEFT
            p.add_run(v).font.size = Pt(10.5)

    r_tot = tbl_c.add_row()
    _set_row_cant_split(r_tot)
    nilai_akhir = (tot_perolehan / TOTAL_SKOR_MAKS) * 100.0
    for j, v in enumerate([
        "", "TOTAL KESELURUHAN 8 SNP", str(TOTAL_SKOR_MAKS), str(tot_perolehan), f"{nilai_akhir:.1f}%"
    ]):
        cell = r_tot.cells[j]
        _set_cell_shading(cell, "E2E8F0")
        _set_cell_margins(cell, 65, 65, 85, 85)
        pt_row = cell.paragraphs[0]
        pt_row.paragraph_format.space_after = Pt(0)
        pt_row.alignment = WD_ALIGN_PARAGRAPH.CENTER if j not in (0, 1) else WD_ALIGN_PARAGRAPH.LEFT
        rt = pt_row.add_run(v)
        rt.bold, rt.font.size = True, Pt(10.5)
    _set_table_fixed_layout(tbl_c, [1.5, 14.8, 3.6, 3.7, 3.7])

    p_rum = doc.add_paragraph()
    p_rum.paragraph_format.space_before = Pt(6)
    p_rum.paragraph_format.space_after = Pt(6)
    r_rum = p_rum.add_run(
        f"Rumus Nilai Akhir: ({tot_perolehan} ÷ {TOTAL_SKOR_MAKS}) × 100 = {nilai_akhir:.1f}%  |  "
        f"Kategori: {kategori_mutu(nilai_akhir)}"
    )
    r_rum.font.size = Pt(11)

    p_d = doc.add_paragraph()
    p_d.paragraph_format.space_before = Pt(6)
    p_d.paragraph_format.space_after = Pt(4)
    rd = p_d.add_run("D. KESIMPULAN, KEKUATAN UTAMA, DAN REKOMENDASI TINDAK LANJUT")
    rd.bold, rd.font.size = True, Pt(11.5)

    d_items = [
        ("1. Kekuatan Utama Satuan Pendidikan (Standar/Indikator yang sudah unggul):", "kekuatan"),
        ("2. Aspek yang Perlu Ditingkatkan (Standar/Indikator dengan skor rendah):", "kelemahan"),
        ("3. Rekomendasi Tindak Lanjut & Target Waktu Perbaikan:", "rekomendasi"),
    ]
    tbl_d = doc.add_table(rows=len(d_items) * 2, cols=1)
    tbl_d.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_table_borders(tbl_d, "94A3B8", "4")
    for idx_d, (lbl, key) in enumerate(d_items):
        row_lbl = tbl_d.rows[idx_d * 2]
        row_box = tbl_d.rows[idx_d * 2 + 1]
        _set_row_cant_split(row_lbl)
        _set_row_cant_split(row_box)

        c_lbl = row_lbl.cells[0]
        _set_cell_shading(c_lbl, "EEF2F6")
        _set_cell_margins(c_lbl, 55, 55, 100, 100)
        pl = c_lbl.paragraphs[0]
        pl.paragraph_format.space_after = Pt(0)
        rl = pl.add_run(lbl)
        rl.bold, rl.font.size = True, Pt(10.5)

        c_box = row_box.cells[0]
        _set_cell_shading(c_box, "FFFFFF")
        _set_cell_margins(c_box, 90, 90, 110, 110)
        pb = c_box.paragraphs[0]
        pb.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pb.paragraph_format.space_after = Pt(0)
        val_d = (kesimpulan.get(key) or "").strip()
        rb = pb.add_run(val_d if val_d else " ")
        rb.font.size = Pt(10.5)
    _set_table_fixed_layout(tbl_d, [total_w])

    kota = (ident.get("Kota") or "........................................").strip()
    tgl_id = ident.get("Hari / Tanggal Pemantauan") or format_tanggal_indonesia()

    p_sp_ttd = doc.add_paragraph()
    p_sp_ttd.paragraph_format.space_before = Pt(10)
    p_sp_ttd.paragraph_format.space_after = Pt(0)

    tbl_ttd = doc.add_table(rows=1, cols=2)
    tbl_ttd.alignment = WD_TABLE_ALIGNMENT.CENTER
    _set_row_cant_split(tbl_ttd.rows[0])
    ks_txt = ident.get("Nama Kepala Sekolah / NIP") or "......................................................"
    pt_txt = ident.get("Nama Pengawas / Tim Monev") or "......................................................"
    nip_pt = ident.get("NIP / Jabatan Petugas") or "................................................"

    p_k = tbl_ttd.rows[0].cells[0].paragraphs[0]
    p_k.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_k.paragraph_format.space_after = Pt(0)
    p_k.add_run(f"\nMengetahui,\nKepala Satuan Pendidikan\n\n\n( {ks_txt} )").font.size = Pt(10.5)

    p_p = tbl_ttd.rows[0].cells[1].paragraphs[0]
    p_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_p.paragraph_format.space_after = Pt(0)
    p_p.add_run(
        f"{kota}, {tgl_id}\nPetugas Pemantauan,\nPengawas Sekolah / Tim Monev\n\n\n( {pt_txt} )\nNIP. {nip_pt}"
    ).font.size = Pt(10.5)
    _set_table_fixed_layout(tbl_ttd, [13.65, 13.65])

    buf = BytesIO()
    doc.save(buf)
    return buf.getvalue()


init_db()
for k, default in [
    ("menu_aktif", SNP_LIST[0]),
    ("edit_id", None),
    ("edit_status_data", "Final"),
    ("loaded_snp_keys", {}),
    ("input_tp", f"{datetime.now().year} / {datetime.now().year + 1}"),
    ("input_kota", ""),
    ("input_npsn", ""),
    ("input_jenjang", "SMK"),
    ("input_status", "Negeri"),
    ("input_sekolah", ""),
    ("input_alamat", ""),
    ("input_ks", ""),
    ("input_petugas", ""),
    ("input_nip_jab", ""),
    ("input_kuat", ""),
    ("input_lemah", ""),
    ("input_rek", ""),
]:
    if k not in st.session_state:
        st.session_state[k] = default

apply_pending_edit_if_any()

st.markdown(
    """
    <div style="background:#0F2942;color:#FFFFFF;padding:18px 22px;border-radius:10px;margin-bottom:14px;">
        <h2 style="margin:0;color:#FFFFFF;">SIAP-8SNP — Sistem Informasi Pemantauan dan Evaluasi 8 SNP</h2>
        <p style="margin:4px 0 0;color:#DCE8F5;">Skala 0–4 • 40 Indikator (Maks. 20/SNP, Total 160) • Draft & Final • Bagian A, B, C & D</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.session_state.edit_id is not None:
    b_col, c_col = st.columns([5, 1])
    b_col.warning(
        f"Mode **Edit Data Tersimpan (ID #{st.session_state.edit_id} • Status: {st.session_state.edit_status_data})**."
    )
    if c_col.button("Batal Edit", use_container_width=True):
        st.session_state.edit_id = None
        st.session_state.edit_status_data = "Final"
        st.session_state.loaded_snp_keys = {}
        st.rerun()

with st.expander("A. Identitas Satuan Pendidikan & Petugas Pemantauan", expanded=True):
    a1, a2, a3, a4 = st.columns([2, 1.5, 1.2, 1.3])
    tp = a1.text_input("Tahun Pelajaran", key="input_tp", placeholder="2026 / 2027")
    npsn = a2.text_input("NPSN", key="input_npsn", placeholder="20531xxx")
    jenjang = a3.selectbox("Jenjang", JENJANG_OPTIONS, key="input_jenjang")
    status_sk = a4.selectbox("Status", ["Negeri", "Swasta"], key="input_status")

    b1, b2 = st.columns([2, 1])
    nama_sekolah = b1.text_input("Nama Satuan Pendidikan", key="input_sekolah")
    kota = b2.text_input("Kota / Kabupaten (bebas)", key="input_kota", placeholder="Contoh: Bangkalan / Klaten")

    alamat_sekolah = st.text_input("Alamat Lengkap Sekolah", key="input_alamat")

    d1, d2, d3 = st.columns(3)
    ks_nip = d1.text_input("Nama Kepala Sekolah / NIP", key="input_ks")
    petugas = d2.text_input("Nama Pengawas / Tim Monev", key="input_petugas")
    nip_jab = d3.text_input("NIP / Jabatan Petugas", key="input_nip_jab")

st.markdown("### B. Pilih Standar Nasional Pendidikan (Skala 0–4)")
cols = st.columns(4)
for idx, snp in enumerate(SNP_LIST):
    is_active = st.session_state.menu_aktif == snp
    if cols[idx % 4].button(
        snp,
        type="primary" if is_active else "secondary",
        use_container_width=True,
        key=f"btn_snp_{idx}",
    ):
        st.session_state.menu_aktif = snp
        st.session_state.edit_id = None
        st.session_state.edit_status_data = "Final"
        st.rerun()

n1, n2 = st.columns(2)
if n1.button(
    f"📊 {MENU_REKAP}",
    type="primary" if st.session_state.menu_aktif == MENU_REKAP else "secondary",
    use_container_width=True,
):
    st.session_state.menu_aktif = MENU_REKAP
    st.rerun()

if n2.button(
    f"📘 {MENU_PEDOMAN}",
    type="primary" if st.session_state.menu_aktif == MENU_PEDOMAN else "secondary",
    use_container_width=True,
):
    st.session_state.menu_aktif = MENU_PEDOMAN
    st.rerun()

now_dt = datetime.now()
ident = {
    "Tahun Pelajaran": tp.strip() or "-",
    "Kota": kota.strip() or "",
    "NPSN": npsn.strip() or "-",
    "Jenjang": jenjang,
    "Status": status_sk,
    "Nama Satuan Pendidikan": nama_sekolah.strip() or "-",
    "Alamat Lengkap Sekolah": alamat_sekolah.strip() or "-",
    "Nama Kepala Sekolah / NIP": ks_nip.strip() or "-",
    "Nama Pengawas / Tim Monev": petugas.strip() or "-",
    "NIP / Jabatan Petugas": nip_jab.strip() or "-",
    "Hari / Tanggal Pemantauan": format_tanggal_indonesia(now_dt),
}

with st.expander("Panduan Rubrik Skor (0–4)"):
    for k, v in RUBRIK_SKOR.items():
        st.write(f"**Skor {k}**: {v}")

menu_aktif = st.session_state.menu_aktif

with sqlite3.connect(DB_PATH) as conn:
    df_db = pd.read_sql_query("SELECT * FROM pemantauan_8snp ORDER BY id DESC", conn)

if "status_data" not in df_db.columns:
    df_db["status_data"] = "Final"
else:
    df_db["status_data"] = df_db["status_data"].fillna("Final").replace("", "Final")

if menu_aktif == MENU_PEDOMAN:
    st.markdown("### 📘 Pedoman Penskoran Tiap SNP (0–4)")
    snp_pedoman = st.selectbox("Pilih SNP untuk Melihat Kriteria Skor", SNP_LIST, key="pedoman_snp_select")
    pedoman_map = get_pedoman_snp(snp_pedoman)
    df_pedoman = pd.DataFrame(
        [
            {
                "Skor": s,
                "Ringkasan Rubrik": RUBRIK_SKOR.get(s, ""),
                "Kriteria Bukti Fisik & Ketercapaian SNP": pedoman_map.get(s, ""),
            }
            for s in range(5)
        ]
    )
    st.dataframe(df_pedoman, use_container_width=True, hide_index=True)

    with st.expander("Daftar Butir Indikator, Bukti Dukung & Pedoman Skor (0–4)"):
        items_p = get_indikator_items(snp_pedoman)
        for it in items_p:
            with st.expander(f"{it['kode']}. {it['indikator']}", expanded=False):
                st.caption(f"Bukti fisik rujukan: {it['bukti_dukung']}")
                ped_butir = get_pedoman_indikator(it["kode"], snp_pedoman)
                for s_val in range(5):
                    st.write(f"**Skor {s_val}:** {ped_butir.get(s_val, '')}")

elif menu_aktif == MENU_REKAP:
    st.markdown("### C. Rekapitulasi Hasil Pemantauan 8 SNP")
    school_map = get_school_records(df_db)

    if not school_map:
        st.warning("Belum ada data sekolah tersimpan di database.")
        selected_rec = None
        target_npsn = npsn.strip()
        sertakan_draft = True
    else:
        school_keys = list(school_map.keys())
        default_idx = 0
        if npsn.strip():
            for i, k in enumerate(school_keys):
                if k.startswith(f"{npsn.strip()} —"):
                    default_idx = i
                    break

        col_sel, col_draft, col_sync = st.columns([3.5, 1.5, 1.5])
        selected_school_key = col_sel.selectbox(
            "Pilih Sekolah yang Akan Direkap / Diunduh",
            school_keys,
            index=default_idx,
            key="export_school_select",
        )
        sertakan_draft = col_draft.checkbox("Sertakan Draft", value=True, key="rekap_include_draft")
        selected_rec = school_map[selected_school_key]
        col_sync.button(
            "Muat Identitas Sekolah",
            use_container_width=True,
            on_click=apply_school_to_form,
            args=(selected_rec,),
        )
        target_npsn = str(selected_rec.get("npsn") or "").strip()

    latest_by_snp: dict[str, dict] = {}
    if not df_db.empty:
        filt = df_db[df_db["npsn"].astype(str).str.strip() == target_npsn] if target_npsn else df_db
        if not sertakan_draft:
            filt = filt[filt["status_data"].astype(str).str.upper() != "DRAFT"]
        for _, r in filt.iterrows():
            s_name = r["snp"]
            if s_name in SNP_LIST and s_name not in latest_by_snp:
                latest_by_snp[s_name] = dict(r)

    ident_export = {
        "Tahun Pelajaran": (selected_rec.get("tahun_pelajaran") if selected_rec else "") or ident["Tahun Pelajaran"],
        "Kota": (selected_rec.get("kota") if selected_rec else "") or ident["Kota"],
        "NPSN": target_npsn or ident["NPSN"],
        "Jenjang": (selected_rec.get("jenjang") if selected_rec else "") or ident["Jenjang"],
        "Status": (selected_rec.get("status_sekolah") if selected_rec else "") or ident["Status"],
        "Nama Satuan Pendidikan": (selected_rec.get("nama_sekolah") if selected_rec else "") or ident["Nama Satuan Pendidikan"],
        "Alamat Lengkap Sekolah": (selected_rec.get("alamat_sekolah") if selected_rec else "") or ident["Alamat Lengkap Sekolah"],
        "Nama Kepala Sekolah / NIP": (selected_rec.get("kepala_sekolah_nip") if selected_rec else "") or ident["Nama Kepala Sekolah / NIP"],
        "Nama Pengawas / Tim Monev": (selected_rec.get("petugas") if selected_rec else "") or ident["Nama Pengawas / Tim Monev"],
        "NIP / Jabatan Petugas": (selected_rec.get("nip_jabatan") if selected_rec else "") or ident["NIP / Jabatan Petugas"],
        "Hari / Tanggal Pemantauan": ident["Hari / Tanggal Pemantauan"],
    }

    rekap_rows = []
    all_detail_rows = []
    total_per = 0

    for idx_s, s_name in enumerate(SNP_LIST, start=1):
        rec = latest_by_snp.get(s_name)
        per = int(rec["skor_perolehan"]) if rec else 0
        total_per += per
        pct = (per / SKOR_MAKS_PER_SNP) * 100.0
        status_label = str(rec.get("status_data") or "Final") if rec else "Belum Ada"
        rekap_rows.append(
            {
                "No": idx_s,
                "Komponen Standar Nasional Pendidikan": s_name,
                "Status Data": status_label,
                "Skor Maksimal": SKOR_MAKS_PER_SNP,
                "Skor Perolehan": per,
                "Persentase (%)": round(pct, 1),
                "snp": s_name,
                "skor_perolehan": per,
            }
        )
        if rec:
            try:
                d_rows = json.loads(rec.get("detail_json") or "[]")
            except json.JSONDecodeError:
                d_rows = []
            for dr in d_rows:
                all_detail_rows.append({"SNP": s_name, **dr})
        else:
            for it in get_indikator_items(s_name):
                all_detail_rows.append(
                    {
                        "SNP": s_name,
                        "Kode": it["kode"],
                        "Aspek / Indikator Pemantauan": it["indikator"],
                        "Bukti Fisik Rujukan": it["bukti_dukung"],
                        "Skor": 0,
                        "Catatan Temuan": "Belum diinput",
                        "Tautan Bukti": "",
                        "Status Tautan": "Kosong",
                    }
                )

    df_rekap_ui = pd.DataFrame(
        [
            {k: v for k, v in r.items() if k not in {"snp", "skor_perolehan"}}
            for r in rekap_rows
        ]
    )
    st.dataframe(df_rekap_ui, use_container_width=True, hide_index=True)

    nilai_akhir = (total_per / TOTAL_SKOR_MAKS) * 100.0
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Skor Perolehan", f"{total_per} / {TOTAL_SKOR_MAKS}")
    m2.metric("Nilai Akhir", f"{nilai_akhir:.1f}%")
    m3.metric("Kategori Mutu", kategori_mutu(nilai_akhir))

    st.markdown("### D. Kesimpulan, Kekuatan Utama, dan Rekomendasi Tindak Lanjut")
    auto_kesimpulan = generate_kesimpulan_otomatis(
        rekap_rows,
        all_detail_rows,
        ident_export.get("Tahun Pelajaran", ""),
    )

    col_d_title, col_d_btn = st.columns([4, 1.5])
    col_d_title.caption("Isian D.1–D.3 terisi otomatis dari hasil skor 8 SNP dan tetap bisa diedit manual.")
    if col_d_btn.button("↺ Isi Otomatis D.1–D.3", use_container_width=True):
        st.session_state["input_kuat"] = auto_kesimpulan["kekuatan"]
        st.session_state["input_lemah"] = auto_kesimpulan["kelemahan"]
        st.session_state["input_rek"] = auto_kesimpulan["rekomendasi"]
        st.rerun()

    saved_kuat = str(selected_rec.get("kekuatan") or "").strip() if selected_rec else ""
    saved_lemah = str(selected_rec.get("kelemahan") or "").strip() if selected_rec else ""
    saved_rek = str(selected_rec.get("rekomendasi") or "").strip() if selected_rec else ""

    if not str(st.session_state.get("input_kuat", "")).strip():
        st.session_state["input_kuat"] = saved_kuat or auto_kesimpulan["kekuatan"]
    if not str(st.session_state.get("input_lemah", "")).strip():
        st.session_state["input_lemah"] = saved_lemah or auto_kesimpulan["kelemahan"]
    if not str(st.session_state.get("input_rek", "")).strip():
        st.session_state["input_rek"] = saved_rek or auto_kesimpulan["rekomendasi"]

    kekuatan = st.text_area("1. Kekuatan Utama Satuan Pendidikan", key="input_kuat", height=85)
    kelemahan = st.text_area("2. Aspek yang Perlu Ditingkatkan", key="input_lemah", height=85)
    rekomendasi = st.text_area("3. Rekomendasi Tindak Lanjut & Target Waktu Perbaikan", key="input_rek", height=95)
    kesimpulan = {"kekuatan": kekuatan, "kelemahan": kelemahan, "rekomendasi": rekomendasi}

    df_det_exp = pd.DataFrame(all_detail_rows)
    e1, e2 = st.columns(2)
    e1.download_button(
        "📊 Download Instrumen Lengkap Excel (.xlsx)",
        data=to_excel_bytes(ident_export, df_rekap_ui, df_det_exp, kesimpulan),
        file_name=f"Instrumen_8SNP_{(target_npsn or 'sekolah')}_Lengkap.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )
    e2.download_button(
        "📄 Download Instrumen Lengkap Word (.docx)",
        data=to_docx_bytes(ident_export, rekap_rows, all_detail_rows, kesimpulan),
        file_name=f"Instrumen_8SNP_{(target_npsn or 'sekolah')}_Lengkap.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        use_container_width=True,
    )

else:
    maybe_autoload_snp_from_db(menu_aktif, npsn)
    items = get_indikator_items(menu_aktif)
    st.markdown(f"### {menu_aktif} ({len(items)} Butir • Maks. {SKOR_MAKS_PER_SNP})")

    with st.expander("Lihat Pedoman Penskoran (0–4) untuk SNP Ini"):
        pedoman_aktif = get_pedoman_snp(menu_aktif)
        for s_val in range(5):
            st.write(f"**Skor {s_val}** ({RUBRIK_SKOR.get(s_val, '')}): {pedoman_aktif.get(s_val, '')}")

    auto_isi_catatan = st.checkbox(
        "Isi otomatis Catatan Temuan sesuai Pedoman Penskoran saat skor diubah",
        value=True,
        key=f"auto_cat_{menu_aktif}",
    )

    rows_db = []

    for i, entry in enumerate(items, start=1):
        kode = entry["kode"]
        indikator = entry["indikator"]
        bukti_rujukan = entry["bukti_dukung"]
        placeholder_cat = ringkas_contoh_bukti(bukti_rujukan)

        skor_key = f"skor_{menu_aktif}_{i}"
        prev_skor_key = f"prev_skor_{menu_aktif}_{i}"
        cat_key = f"cat_{menu_aktif}_{i}"
        link_key = f"link_{menu_aktif}_{i}"

        if skor_key not in st.session_state:
            st.session_state[skor_key] = 0
        if prev_skor_key not in st.session_state:
            st.session_state[prev_skor_key] = int(st.session_state[skor_key])
        if cat_key not in st.session_state:
            st.session_state[cat_key] = (
                str(get_pedoman_indikator(kode, menu_aktif).get(int(st.session_state[skor_key]), "")).strip()
                if auto_isi_catatan
                else ""
            )

        c_kiri, c_skor, c_kanan = st.columns([4.5, 1.4, 4.1])
        with c_kiri:
            st.markdown(f"**{kode}.** {indikator}")
            st.caption(f"Bukti fisik rujukan: {bukti_rujukan}")
            with st.expander(f"Pedoman Penskoran {kode}", expanded=False):
                ped_butir = get_pedoman_indikator(kode, menu_aktif)
                for s_val in range(5):
                    st.caption(f"**Skor {s_val}:** {ped_butir.get(s_val, '')}")

        skor = c_skor.selectbox(
            "Skor (0–4)",
            [0, 1, 2, 3, 4],
            key=skor_key,
            on_change=sync_catatan_dengan_skor if auto_isi_catatan else None,
            args=(skor_key, prev_skor_key, cat_key, kode, menu_aktif, False) if auto_isi_catatan else (),
        )
        if not auto_isi_catatan:
            st.session_state[prev_skor_key] = int(skor)

        with c_kanan:
            cat_hdr_col, cat_btn_col = st.columns([2.5, 1.5])
            cat_hdr_col.caption("Catatan Temuan")
            if cat_btn_col.button("↺ Sesuai Skor", key=f"sync_cat_{menu_aktif}_{i}", use_container_width=True):
                sync_catatan_dengan_skor(skor_key, prev_skor_key, cat_key, kode, menu_aktif, force_fill=True)
                st.rerun()

            catatan = st.text_input(
                "Catatan Temuan",
                key=cat_key,
                label_visibility="collapsed",
                placeholder=placeholder_cat,
            )
            tautan = st.text_input("Tautan Bukti", key=link_key, placeholder="https://drive.google.com/...")
            t_clean = tautan.strip()
            if t_clean:
                if t_clean.startswith(("https://", "http://")):
                    st.markdown(f"[🔗 Buka Tautan Bukti]({t_clean})")
                    status_t = "Valid"
                else:
                    st.caption("⚠️ Awali tautan dengan `https://` atau `http://`.")
                    status_t = "Perlu Cek"
            else:
                status_t = "Kosong"

        rows_db.append(
            {
                "Kode": kode,
                "Aspek / Indikator Pemantauan": indikator,
                "Bukti Fisik Rujukan": bukti_rujukan,
                "Skor": skor,
                "Catatan Temuan": catatan.strip(),
                "Tautan Bukti": t_clean,
                "Status Tautan": status_t,
            }
        )
        st.divider()

    skor_perolehan = sum(r["Skor"] for r in rows_db)
    pct_snp = (skor_perolehan / SKOR_MAKS_PER_SNP) * 100.0
    m1, m2 = st.columns(2)
    m1.metric("Skor Perolehan SNP", f"{skor_perolehan} / {SKOR_MAKS_PER_SNP}")
    m2.metric("Persentase SNP", f"{pct_snp:.1f}%")

    b_draft, b_draft_all, b_final = st.columns(3)
    label_final = "💾 Update & Finalkan" if st.session_state.edit_id else "💾 Simpan Permanen"
    klik_draft = b_draft.button("📝 Simpan Draft SNP Ini", use_container_width=True)
    klik_draft_all = b_draft_all.button("💾 Simpan Draft Semua SNP (1–8)", use_container_width=True)
    klik_final = b_final.button(label_final, type="primary", use_container_width=True)

    if klik_draft or klik_draft_all or klik_final:
        if klik_final and (not npsn.strip() or not nama_sekolah.strip()):
            st.warning("Untuk **Simpan Permanen (Final)**, isi minimal **NPSN** dan **Nama Satuan Pendidikan**.")
        else:
            npsn_simpan = npsn.strip() or "DRAFT-NPSN"
            sekolah_simpan = nama_sekolah.strip() or "Sekolah Belum Diisi"
            tgl_now = now_dt.strftime("%Y-%m-%d %H:%M")

            if klik_draft_all:
                saved_count = 0
                for s_item in SNP_LIST:
                    rows_s = rows_db if s_item == menu_aktif else build_rows_from_session(s_item)
                    has_input = (s_item == menu_aktif) or any(
                        int(r["Skor"]) > 0 or r["Catatan Temuan"] or r["Tautan Bukti"]
                        for r in rows_s
                    )
                    if not has_input:
                        continue
                    skor_s = sum(int(r["Skor"]) for r in rows_s)
                    pct_s = (skor_s / SKOR_MAKS_PER_SNP) * 100.0
                    simpan_pemantauan(
                        status_data="Draft",
                        tgl_str=tgl_now,
                        tp_val=tp.strip(),
                        kota_val=kota.strip(),
                        npsn_val=npsn_simpan,
                        jenjang_val=jenjang,
                        status_sk_val=status_sk,
                        sekolah_val=sekolah_simpan,
                        alamat_val=alamat_sekolah.strip(),
                        ks_val=ks_nip.strip(),
                        petugas_val=petugas.strip(),
                        nip_jab_val=nip_jab.strip(),
                        snp_val=s_item,
                        skor_total=skor_s,
                        pct_val=pct_s,
                        kat_val=kategori_mutu(pct_s),
                        rows_payload=rows_s,
                        force_new_record=True,
                    )
                    saved_count += 1
                st.success(f"Draft tersimpan untuk **{saved_count} SNP** (termasuk {menu_aktif}).")
                st.rerun()
            else:
                status_simpan = "Draft" if klik_draft else "Final"
                is_update, rec_id = simpan_pemantauan(
                    status_data=status_simpan,
                    tgl_str=tgl_now,
                    tp_val=tp.strip(),
                    kota_val=kota.strip(),
                    npsn_val=npsn_simpan,
                    jenjang_val=jenjang,
                    status_sk_val=status_sk,
                    sekolah_val=sekolah_simpan,
                    alamat_val=alamat_sekolah.strip(),
                    ks_val=ks_nip.strip(),
                    petugas_val=petugas.strip(),
                    nip_jab_val=nip_jab.strip(),
                    snp_val=menu_aktif,
                    skor_total=skor_perolehan,
                    pct_val=pct_snp,
                    kat_val=kategori_mutu(pct_snp),
                    rows_payload=rows_db,
                )
                if is_update:
                    st.success(f"Data pemantauan (ID #{rec_id}) berhasil diperbarui sebagai **{status_simpan}**.")
                else:
                    st.success(f"{menu_aktif} tersimpan sebagai **{status_simpan}** (ID #{rec_id}).")
                st.rerun()

st.markdown("### Riwayat & Draft Tersimpan Permanen")
if not df_db.empty:
    hist_school_map = get_school_records(df_db)
    hist_filter_opts = ["Semua Sekolah"] + list(hist_school_map.keys())
    f_col1, f_col2 = st.columns([3, 1.5])
    selected_hist_filter = f_col1.selectbox("Filter Riwayat per Sekolah", hist_filter_opts, key="hist_school_filter")
    selected_status_filter = f_col2.selectbox("Filter Status", ["Semua", "Draft", "Final"], key="hist_status_filter")

    if selected_hist_filter == "Semua Sekolah":
        df_hist_filtered = df_db.copy()
    else:
        filt_npsn = str(hist_school_map[selected_hist_filter].get("npsn") or "").strip()
        df_hist_filtered = df_db[df_db["npsn"].astype(str).str.strip() == filt_npsn].copy()

    if selected_status_filter != "Semua":
        df_hist_filtered = df_hist_filtered[
            df_hist_filtered["status_data"].astype(str).str.casefold() == selected_status_filter.casefold()
        ].copy()

    if df_hist_filtered.empty:
        st.info("Tidak ada data yang cocok dengan filter yang dipilih.")
    else:
        cols_show = [
            "id", "tanggal", "tahun_pelajaran", "npsn", "nama_sekolah", "petugas",
            "snp", "status_data", "skor_perolehan", "skor_maks", "persen",
        ]
        df_view = df_hist_filtered[cols_show].copy()
        df_view.insert(0, "No", range(1, len(df_view) + 1))
        st.dataframe(df_view.drop(columns=["id"]), use_container_width=True, hide_index=True)

        opts = {
            f"ID #{int(r.id)} | [{r.status_data}] | {r.tanggal} | {r.npsn} - {r.nama_sekolah} | {r.snp} ({int(r.skor_perolehan)}/{int(r.skor_maks)})": int(r.id)
            for r in df_hist_filtered.itertuples(index=False)
        }
        sel_label = st.selectbox("Pilih entri riwayat / draft", list(opts.keys()), key="sel_hist")
        sel_id = opts[sel_label]

        c_ed, c_pin, c_del = st.columns([2, 3, 2])
        c_ed.button("✏️ Edit / Lanjutkan", use_container_width=True, on_click=queue_record_for_edit, args=(sel_id,))
        pin_in = c_pin.text_input("Password Hapus", type="password", key="pin_del", label_visibility="collapsed", placeholder="Password hapus")
        if c_del.button("🗑️ Hapus Data Terpilih", use_container_width=True):
            if pin_in != DELETE_PASSWORD:
                st.error("Password salah.")
            else:
                with sqlite3.connect(DB_PATH) as conn:
                    conn.execute("DELETE FROM pemantauan_8snp WHERE id=?", (sel_id,))
                if st.session_state.edit_id == sel_id:
                    st.session_state.edit_id = None
                    st.session_state.edit_status_data = "Final"
                st.success(f"ID #{sel_id} dihapus.")
                st.rerun()

    # Backup & Restore JSON untuk keamanan draf di Streamlit Cloud
    with st.expander("Backup / Restore Draf (JSON)"):
        json_backup = df_hist_filtered.to_json(orient="records", force_ascii=False, indent=2)
        st.download_button(
            "⬇️ Unduh Backup Riwayat/Draft (.json)",
            data=json_backup.encode("utf-8"),
            file_name=f"backup_siap_8snp_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
            mime="application/json",
            use_container_width=True,
        )
        up_json = st.file_uploader("Pulihkan dari file backup (.json)", type=["json"], key="restore_json_uploader")
        if up_json is not None and st.button("⬆️ Restore ke Database", use_container_width=True):
            try:
                recs = json.loads(up_json.getvalue().decode("utf-8"))
                if isinstance(recs, list) and recs:
                    with sqlite3.connect(DB_PATH) as conn:
                        for rec in recs:
                            conn.execute(
                                """
                                INSERT INTO pemantauan_8snp (
                                    tanggal, tahun_pelajaran, kota, npsn, jenjang, status_sekolah,
                                    nama_sekolah, alamat_sekolah, kepala_sekolah_nip, petugas,
                                    nip_jabatan, snp, skor_perolehan, skor_maks, persen,
                                    kategori, detail_json, kekuatan, kelemahan, rekomendasi,
                                    status_data
                                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                                """,
                                (
                                    rec.get("tanggal", ""), rec.get("tahun_pelajaran", ""), rec.get("kota", ""),
                                    rec.get("npsn", ""), rec.get("jenjang", "SMK"), rec.get("status_sekolah", "Negeri"),
                                    rec.get("nama_sekolah", ""), rec.get("alamat_sekolah", ""), rec.get("kepala_sekolah_nip", ""),
                                    rec.get("petugas", ""), rec.get("nip_jabatan", ""), rec.get("snp", SNP_LIST[0]),
                                    int(rec.get("skor_perolehan", 0)), int(rec.get("skor_maks", SKOR_MAKS_PER_SNP)),
                                    float(rec.get("persen", 0.0)), rec.get("kategori", ""), rec.get("detail_json", "[]"),
                                    rec.get("kekuatan", ""), rec.get("kelemahan", ""), rec.get("rekomendasi", ""),
                                    rec.get("status_data", "Draft"),
                                ),
                            )
                    st.session_state.loaded_snp_keys = {}
                    st.success(f"Berhasil memulihkan {len(recs)} entri.")
                    st.rerun()
            except Exception as exc:
                st.error(f"Gagal memulihkan JSON: {exc}")
else:
    st.caption("Belum ada data tersimpan.")

st.divider()
st.markdown(f"<div style='text-align:center;color:#64748B;font-size:0.8rem;padding:4px 0 12px;'>{APP_CREDIT}</div>", unsafe_allow_html=True)
