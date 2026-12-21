# -*- coding: utf-8 -*-
"""
ProtokolPDF - KMKSunumu Alan ve Değer Karşılaştırma Scripti (Jenkins Uyumlu)
============================================================================
Bu script, SharePoint listelerinden (veya opsiyonel olarak pickle dosyalarından)
verileri tek seferde çekerek hem ProtokolPDF hem de KMKSunumu hesaplama
mantıklarını çalıştırır; ProtokolPDF çıktısında yer alan tüm alanları KMKSunumu
karşılıklarıyla karşılaştırır, Excel raporu üretir ve uyuşmazlıkları HTML tablo
olarak e-posta gövdesinde (Excel ekli şekilde) ilgilisine gönderir.

Örnek Jenkins Kullanımı:
    # Durumu "34 - [PYS] - PDF çıktısı alındı." olan tüm protokol/projeleri kontrol eder:
    python protokol_kmk_karsilastirma.py --mail-to kisi@sirket.com
    # Belirli protokol veya proje kodu bazında (yine yalnızca Durum = 34 olanlar):
    python protokol_kmk_karsilastirma.py --protokol 2026.DP.001 --mail-to kisi@sirket.com
    python protokol_kmk_karsilastirma.py --proje P1234 --tolerance 1.0 --mail-to kisi@sirket.com

Gerekli Ortam Değişkenleri (Jenkins Credentials / Environment):
    SP_SITE_URL     : SharePoint site adresi
    SP_USER         : SharePoint kullanıcı adı
    SP_PASSWORD     : SharePoint şifresi
    SMTP_HOST       : SMTP sunucu adresi
    SMTP_PORT       : SMTP port (varsayılan: 587)
    SMTP_USER       : SMTP kullanıcı adı
    SMTP_PASSWORD   : SMTP şifresi
    MAIL_FROM       : Gönderici e-posta adresi
    MAIL_TO         : Alıcı e-posta adresi (virgülle ayrılmış birden fazla adres olabilir)
    MAIL_CC         : CC e-posta adresleri (opsiyonel)
    MAIL_BCC        : BCC e-posta adresleri (opsiyonel)
"""

import argparse
import datetime as dt
import html
import logging
import os
import re
import smtplib
import sys
import warnings
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

warnings.simplefilter(action="ignore", category=UserWarning)
pd.set_option("mode.chained_assignment", None)

# ---------------------------------------------------------------------------
# Varsayılan Yapılandırma (Ortam değişkeni yoksa buradaki değerler kullanılır)
# ---------------------------------------------------------------------------
DEFAULT_SP_SITE_URL = os.getenv("SP_SITE_URL", "**")
DEFAULT_SP_USER = os.getenv("SP_USER", "**")
DEFAULT_SP_PASSWORD = os.getenv("SP_PASSWORD", "**")

DEFAULT_SMTP_HOST = os.getenv("SMTP_HOST", "**")
DEFAULT_SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
DEFAULT_SMTP_USER = os.getenv("SMTP_USER", "**")
DEFAULT_SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "**")
DEFAULT_SMTP_USE_TLS = os.getenv("SMTP_USE_TLS", "true").lower() in ("1", "true", "yes", "evet")

DEFAULT_MAIL_FROM = os.getenv("MAIL_FROM", "portfoybildirim@softtech.com.tr")
DEFAULT_MAIL_TO = os.getenv("MAIL_TO", "")
DEFAULT_MAIL_CC = os.getenv("MAIL_CC", "")
DEFAULT_MAIL_BCC = os.getenv("MAIL_BCC", "")

DEFAULT_TOLERANCE = 1.0
DEFAULT_BUDGET_MULTIPLIER = 1.13
TARGET_PROTOKOL_DURUM = os.getenv("TARGET_PROTOKOL_DURUM", "34 - [PYS] - PDF çıktısı alındı.")
SUCCESS_PROTOKOL_DURUM = os.getenv("SUCCESS_PROTOKOL_DURUM", "40 - [KMB] - KMB onayı bekleniyor.")
MISMATCH_PROTOKOL_DURUM = os.getenv("MISMATCH_PROTOKOL_DURUM", "11 - [PY] - Hatalı/Eksik Bilgi")

DESTEKLENEN_PROTOKOL_TIPLERI = [
    "AD", "AK", "AP", "BA", "BC", "BD", "BP", "DP", "KP", "PP", "SP", "SD"
]
DEGISIKLIK_PROTOKOL_TIPLERI = ["AD", "DP", "BD", "BC"]

# KMKSunumu TPE çeyreklik kolonları
TPE_G_QUARTER_COLS = [
    "G Q1", "G Q2", "G Q3", "G Q4",
    "G 2021 Q1", "G 2021 Q2", "G 2021 Q3", "G 2021 Q4",
    "G 2022 Q1", "G 2022 Q2", "G 2022 Q3", "G 2022 Q4",
    "G2023Q1", "G2023Q2", "G2023Q3", "G2023Q4",
    "G 2024 Şubat-Mart", "G 2024 Q2", "G 2024 Q3", "G 2024 Q4",
    "G2021Oncesi",
]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("ProtokolKMKKarsilastirma")


# ---------------------------------------------------------------------------
# Yardımcı Temizleme / Normalizasyon Fonksiyonları
# ---------------------------------------------------------------------------
def is_missing(val: Any) -> bool:
    """None, NaN, boş metin veya '-' durumlarını kontrol eder."""
    if val is None:
        return True
    if isinstance(val, (float, np.floating)) and np.isnan(val):
        return True
    try:
        if pd.isna(val):
            return True
    except Exception:
        pass
    if isinstance(val, str) and val.strip() in ("", "-", "nan", "NaN", "None", "NaT"):
        return True
    return False


def strip_sp_lookup(val: Any) -> Any:
    """SharePoint '12;#Değer' veya 'float;#123.4' biçimindeki önekleri temizler."""
    if val is None or (isinstance(val, (float, np.floating)) and np.isnan(val)):
        return val
    s = str(val)
    if ";#" in s:
        return s.partition(";#")[2]
    if "#" in s and re.match(r"^[A-Za-z0-9_.-]+#", s):
        return s.split("#", 1)[1]
    return val


def to_clean_str(val: Any) -> str:
    """Metin karşılaştırması için standart temizleme yapar."""
    if is_missing(val):
        return ""
    val = strip_sp_lookup(val)
    if is_missing(val):
        return ""
    s = str(val)
    s = re.sub(r"</div>|<br\s*/?>|<div>|&#160;", " ", s, flags=re.IGNORECASE)
    s = re.sub(r"\\t|\\n|\\r|[\t\n\r]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return "" if s in ("-", "nan", "None", "NaT") else s


def to_clean_float(val: Any) -> Optional[float]:
    """SharePoint sayısal/metin değerlerini güvenli şekilde float'a çevirir."""
    if is_missing(val):
        return None
    val = strip_sp_lookup(val)
    if is_missing(val):
        return None
    if isinstance(val, (int, float, np.integer, np.floating)):
        return float(val)
    s = str(val).strip()
    if s.startswith("%"):
        s = s[1:].strip()
    # Türkçe/İngilizce binlik ve ondalık ayracı normalize et
    if "," in s and "." in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def to_clean_date_str(val: Any) -> str:
    """Tarih değerlerini DD.MM.YYYY formatına normalize eder."""
    if is_missing(val):
        return ""
    val = strip_sp_lookup(val)
    if is_missing(val):
        return ""
    if isinstance(val, (pd.Timestamp, dt.datetime, dt.date)):
        return val.strftime("%d.%m.%Y")
    s = str(val).strip()
    for fmt in ("%d.%m.%Y", "%d/%m/%Y", "%Y-%m-%d", "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S"):
        try:
            return dt.datetime.strptime(s[:19], fmt).strftime("%d.%m.%Y")
        except ValueError:
            continue
    parsed = pd.to_datetime(s, dayfirst=True, errors="coerce")
    if pd.notna(parsed):
        return parsed.strftime("%d.%m.%Y")
    return s


def format_display_value(val: Any, value_type: str) -> str:
    """Rapor ve e-postada okunabilir değer formatı üretir."""
    if val is None or (isinstance(val, str) and val == ""):
        return "-"
    if value_type == "number":
        fval = to_clean_float(val)
        if fval is None:
            return "-"
        return f"{fval:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return str(val)


def parse_protokol_id(protokol: str) -> str:
    """Protokol kodundan (örn. 2026.DP.001) 2 harfli şablon tipini çıkarır."""
    nokta = protokol.find(".")
    if nokta == -1 or len(protokol) < nokta + 3:
        raise ValueError(f"Geçersiz protokol formatı: {protokol}")
    prefix = protokol[nokta + 1 : nokta + 3]
    if prefix not in DESTEKLENEN_PROTOKOL_TIPLERI:
        raise ValueError(f"Desteklenmeyen protokol tipi ({prefix}): {protokol}")
    return prefix


def ensure_columns(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
    """Eksik kolonları NaN ile tamamlayarak KeyError oluşmasını önler."""
    df = df.copy()
    for col in columns:
        if col not in df.columns:
            df[col] = np.nan
    return df


# ---------------------------------------------------------------------------
# SharePoint / Pickle Veri Çekme Katmanı
# ---------------------------------------------------------------------------
def get_required_sharepoint_fields() -> Dict[str, List[str]]:
    """Hem ProtokolPDF hem de KMKSunumu için gereken birleşik kolon listeleri."""
    return {
        "Protokol Listesi": [
            "ID", "Durum", "Protokol", "Başlangıç", "Bitiş", "Proje Adı",
            "Proje Yönetim Modeli", "Proje Kodu", "Bir Önceki Protokol",
            "Tavan Bütçe Belirleme Şekli", "Tavan Bütçe Marjı",
            "Softtech Bütçesi", "Banka Bütçesi", "Dış Firma Bütçesi",
            "Toplam Bütçe", "Onay Tarihi",
            "Etkileşimdeki Projeler", "Etkileşimdeki Projeler - Etki Detayı",
        ],
        "Projeler": [
            "Proje Kodu", "Proje Adı", "Proje Sahibi Bölüm (WT)",
            "Ana Uygulama Kodu (WT)", "Ana Uygulama Adı (WT)",
            "Yönetim Modeli", "Ana Sorumlu Direktörlük", "Müşteri",
            "Proje Yöneticisi", "Product Owner",
        ],
        "KMB Talepleri": [
            "Talep Kodu", "Ana Talep Kodu (L)", "Talep Adı",
            "Talep Sahibi Bölüm", "Talepten Sorumlu Direktörlük",
            "Proje Kodu", "Ana Talep Proje Kodu (LWT)",
            "Talep Planlama Durumu", "Proje Durumu", "Talep Tipi",
        ],
        "Teslimatlar": [
            "Proje Kodu", "Teslimat", "Teslimat Adı", "Aşaması",
            "Pilot/Prod (BL)", "Yay. Bitiş (BL)",
            "Pilot/Prod (Güncel)", "Yaygınlaşma Bitiş (Güncel)",
            "Teslimat MP Yılı", "Softtech Efor", "Dış Kaynak Efor",
            "Banka Efor", "Durumu",
        ],
        "Talep Planlanan Efor": list(dict.fromkeys([
            "ID", "Proje Kodu", "Proje Kodu (WT)", "Aşama Adı", "Sorumlu",
            "İlk Protokol", "Baseline", "Güncel", "Fark (Güncel-Baseline)",
            "FilterValue (CN)", "Durumu",
            "Müdürlük:Kod", "Yıl", "Talep: Kodu", "Bağlantılı Talep:Talep Kodu",
            *TPE_G_QUARTER_COLS,
        ])),
        "CR Listesi": [
            "Proje Kodu", "Protokol", "Değişiklik No", "Değişiklik Adı",
            "Değişiklik Tarihi", "Değişiklik Maliyeti",
            "Değ. Gerçekleştiği Aşama", "Değişiklik Sebebi", "Değişiklik Gerekçesi",
        ],
        "KMK Gündem": [
            "Gündem Statüsü", "Proje Kodu&Adı:Proje Kodu",
            "KMK'ya Geliş Sebebi", "KMK Tarihi", "Proje Kodu&Adı:Talep Kodu (WT)",
        ],
        "Müdürlükler": [
            "ID", "Kod", "Kaynak", "Kaynak Tipi", "Yıl",
        ],
        "MP Bütçe": [
            "ID", "Ana Talep Kodu", "Bağlantılı Talep Kodu",
            "Müdürlük Kodu", "Kaynak Tipi", "Bütçe Eforu",
            "Müdürlüğün Bağlı Olduğu Direktörlük", "MP Yılı",
        ],
    }


def connect_sharepoint(site_url: str, user: str, password: str):
    """SharePoint site nesnesini oluşturur."""
    from requests_ntlm import HttpNtlmAuth
    from shareplum import Site

    logger.info("SharePoint bağlantısı kuruluyor: %s", site_url)
    auth = HttpNtlmAuth(user, password)
    return Site(site_url, auth=auth)


def fetch_sharepoint_lists(
    sp_site,
    list_names: Optional[List[str]] = None,
) -> Dict[str, pd.DataFrame]:
    """Belirtilen SharePoint listelerini (veya tümünü) çeker."""
    required = get_required_sharepoint_fields()
    selected = list_names if list_names is not None else list(required.keys())
    data: Dict[str, pd.DataFrame] = {}

    for list_name in selected:
        fields = required[list_name]
        t0 = dt.datetime.now()
        logger.info("Liste çekiliyor: %s (%d kolon)", list_name, len(fields))
        sp_list = sp_site.List(list_name)
        try:
            items = sp_list.GetListItems(fields=fields)
        except Exception as exc:
            # Bazı SharePoint listelerinde tek bir alan adı farklıysa tüm alanları çekip devam et
            logger.warning(
                "%s için alan filtreli sorgu başarısız (%s); tüm alanlarla yeniden deneniyor.",
                list_name, exc,
            )
            items = sp_list.GetListItems()
        df = pd.DataFrame(items)
        data[list_name] = df
        logger.info(
            "Liste tamamlandı: %s -> %s (süre: %s)",
            list_name, df.shape, dt.datetime.now() - t0,
        )

    return data


def update_protokol_durum(
    sp_site,
    item_id: Any,
    protokol: str,
    yeni_durum: str,
) -> Any:
    """
    SharePoint 'Protokol Listesi' listesinde ilgili kaydın (ID) Durum alanını
    günceller (ProtokolPDF.txt -> UpdateListItems yöntemiyle uyumlu).
    """
    if is_missing(item_id):
        raise ValueError(f"Protokol '{protokol}' için geçerli SharePoint ID bulunamadı; Durum güncellenemedi.")

    clean_id: Any = to_clean_str(item_id)
    try:
        clean_id = int(float(clean_id))
    except (ValueError, TypeError):
        pass

    sp_list = sp_site.List("Protokol Listesi")
    payload = [{"ID": clean_id, "Durum": yeni_durum}]
    logger.info(
        "SharePoint 'Protokol Listesi' güncelleniyor -> ID=%s | Protokol=%s | Yeni Durum='%s'",
        clean_id, protokol, yeni_durum,
    )
    response = sp_list.UpdateListItems(data=payload, kind="Update")
    logger.info("SharePoint güncelleme yanıtı (ID=%s): %s", clean_id, response)
    return response


def load_pickle_data(pickle_dir: str) -> Dict[str, pd.DataFrame]:
    """Yerel testler için pickle klasöründen verileri okur."""
    base = Path(pickle_dir)
    mapping_alternatives = {
        "Protokol Listesi": ["Protokol Listesi.pickle", "protokollistesi.pickle"],
        "Projeler": ["Projeler.pickle", "projeler.pickle"],
        "KMB Talepleri": ["KMB Talepleri.pickle", "talepler.pickle"],
        "Teslimatlar": ["Teslimatlar.pickle", "teslimatlar.pickle"],
        "Talep Planlanan Efor": ["Talep Planlanan Efor.pickle", "tpe.pickle"],
        "CR Listesi": ["CR Listesi.pickle", "crlistesi.pickle"],
        "KMK Gündem": ["KMK Gündem.pickle", "kmkgündem.pickle"],
        "Müdürlükler": ["Müdürlükler.pickle", "mudurlukler.pickle"],
        "MP Bütçe": ["MP Bütçe.pickle", "mpbutce.pickle"],
    }
    data: Dict[str, pd.DataFrame] = {}
    for list_name, candidates in mapping_alternatives.items():
        loaded = False
        for fname in candidates:
            fpath = base / fname
            if fpath.exists():
                data[list_name] = pd.read_pickle(fpath)
                logger.info("Pickle yüklendi: %s -> %s", fpath, data[list_name].shape)
                loaded = True
                break
        if not loaded:
            logger.warning("Pickle bulunamadı (%s); boş DataFrame ile devam ediliyor.", list_name)
            data[list_name] = pd.DataFrame()
    return data


# ---------------------------------------------------------------------------
# ProtokolPDF Veri Hazırlama ve Çıkarım Mantığı
# ---------------------------------------------------------------------------
def veri_tertip_protokol_pdf(df: pd.DataFrame) -> pd.DataFrame:
    """ProtokolPDF.txt -> veri_tertip() fonksiyonunun birebir karşılığı."""
    df_out = df.copy()
    ls_float = {
        "Banka Bütçesi", "Baseline", "Değişiklik Maliyeti", "Dış Firma Bütçesi",
        "FilterValue (CN)", "Fark (Güncel-Baseline)", "Güncel",
        "Softtech Bütçesi", "Toplam Bütçe", "İlk Protokol",
    }
    for col in df_out.columns:
        if col in ls_float:
            df_out[col] = df_out[col].apply(
                lambda x: 0.0 if to_clean_float(x) is None else to_clean_float(x)
            )
        else:
            df_out[col] = df_out[col].apply(
                lambda x: x if isinstance(x, (pd.Timestamp, dt.datetime, dt.date))
                else ("" if is_missing(x) else strip_sp_lookup(x))
            )
    return df_out


def extract_protokol_pdf_data(
    raw_data: Dict[str, pd.DataFrame],
    protokol: str,
) -> Dict[str, Any]:
    """
    ProtokolPDF.txt kodundaki T01–T10 tablolarının tüm değerlerini
    orijinal mantıkla birebir hesaplar.
    """
    protokol_id = parse_protokol_id(protokol)
    include_change_sections = protokol_id in DEGISIKLIK_PROTOKOL_TIPLERI

    # CR Listesi -> Değişiklik Maliyeti round(2) (ProtokolPDF.txt L652)
    cr_raw = raw_data["CR Listesi"].copy()
    if "Değişiklik Maliyeti" in cr_raw.columns:
        cr_raw["Değişiklik Maliyeti"] = (
            cr_raw["Değişiklik Maliyeti"].apply(to_clean_float).round(2)
        )

    protokol_df = veri_tertip_protokol_pdf(raw_data["Protokol Listesi"])
    projeler_df = veri_tertip_protokol_pdf(raw_data["Projeler"])
    talepler_df = veri_tertip_protokol_pdf(raw_data["KMB Talepleri"])
    teslimatlar_df = veri_tertip_protokol_pdf(raw_data["Teslimatlar"])
    tpe_df = veri_tertip_protokol_pdf(raw_data["Talep Planlanan Efor"])
    cr_df = veri_tertip_protokol_pdf(cr_raw)

    # TPE'de ProtokolPDF 'Proje Kodu' kolonunu kullanır; yoksa 'Proje Kodu (WT)' yedektir.
    if "Proje Kodu" not in tpe_df.columns or tpe_df["Proje Kodu"].astype(str).str.strip().eq("").all():
        if "Proje Kodu (WT)" in tpe_df.columns:
            tpe_df["Proje Kodu"] = tpe_df["Proje Kodu (WT)"]

    # T01 - Güncel Protokol Bilgileri
    p_rows = protokol_df[protokol_df["Protokol"].apply(to_clean_str) == to_clean_str(protokol)].reset_index(drop=True)
    if p_rows.empty:
        raise ValueError(f"Protokol Listesi içinde '{protokol}' kaydı bulunamadı.")
    p0 = p_rows.iloc[0]

    proje_kodu = to_clean_str(p0.get("Proje Kodu", ""))
    prev_protokol = to_clean_str(p0.get("Bir Önceki Protokol", ""))
    durum = to_clean_str(p0.get("Durum", ""))

    t01 = {
        "T01_Protokol": to_clean_str(p0.get("Protokol")),
        "T01_Başlangıç": to_clean_date_str(p0.get("Başlangıç")),
        "T01_Bitiş": to_clean_date_str(p0.get("Bitiş")),
        "T01_Proje_Adı": to_clean_str(p0.get("Proje Adı")),
        "T01_Proje_Yönetim_Modeli": to_clean_str(p0.get("Proje Yönetim Modeli")),
        "T01_Proje_Kodu": proje_kodu,
        "T01_Bir_Önceki_Protokol": prev_protokol,
    }

    # T02 - Güncel Bütçe Bilgileri
    marj_raw = to_clean_float(p0.get("Tavan Bütçe Marjı"))
    t02 = {
        "T02_Tavan_Bütçe_Belirleme_Şekli": to_clean_str(p0.get("Tavan Bütçe Belirleme Şekli")),
        "T02_Tavan_Bütçe_Marjı": f"%{100 * marj_raw:g}" if marj_raw is not None else "",
        "T02_Softtech_Bütçesi": to_clean_float(p0.get("Softtech Bütçesi")),
        "T02_Banka_Bütçesi": to_clean_float(p0.get("Banka Bütçesi")),
        "T02_Dış_Firma_Bütçesi": to_clean_float(p0.get("Dış Firma Bütçesi")),
        "T02_Toplam_Bütçe": to_clean_float(p0.get("Toplam Bütçe")),
    }

    # T03 - Proje Bilgileri
    prj_rows = projeler_df[projeler_df["Proje Kodu"].apply(to_clean_str) == proje_kodu].reset_index(drop=True)
    prj0 = prj_rows.iloc[0] if not prj_rows.empty else pd.Series(dtype=object)
    t03 = {
        "T03_Proje_Kodu": to_clean_str(prj0.get("Proje Kodu")),
        "T03_Proje_Adı": to_clean_str(prj0.get("Proje Adı")),
        "T03_Proje_Sahibi_Bölüm_(WT)": to_clean_str(prj0.get("Proje Sahibi Bölüm (WT)")),
        "T03_Ana_Uygulama_Kodu_(WT)": to_clean_str(prj0.get("Ana Uygulama Kodu (WT)")),
        "T03_Ana_Uygulama_Adı_(WT)": to_clean_str(prj0.get("Ana Uygulama Adı (WT)")),
    }

    # T04 - Ana Talep Bilgileri
    tlp_rows = talepler_df[talepler_df["Proje Kodu"].apply(to_clean_str) == proje_kodu].reset_index(drop=True)
    tlp0 = tlp_rows.iloc[0] if not tlp_rows.empty else pd.Series(dtype=object)
    t04 = {
        "T04_Talep_Kodu": to_clean_str(tlp0.get("Talep Kodu")),
        "T04_Talep_Adı": to_clean_str(tlp0.get("Talep Adı")),
        "T04_Talep_Sahibi_Bölüm": to_clean_str(tlp0.get("Talep Sahibi Bölüm")),
        "T04_Talepten_Sorumlu_Direktörlük": to_clean_str(tlp0.get("Talepten Sorumlu Direktörlük")),
    }

    # T05 - Birleştirilen Talep Bilgileri
    t05_df = ensure_columns(talepler_df, ["Talep Kodu", "Talep Adı", "Ana Talep Proje Kodu (LWT)", "Proje Kodu"])
    t05_rows = t05_df[
        (t05_df["Ana Talep Proje Kodu (LWT)"].apply(to_clean_str) == proje_kodu)
        & (t05_df["Proje Kodu"].apply(to_clean_str) != proje_kodu)
    ][["Talep Kodu", "Talep Adı", "Ana Talep Proje Kodu (LWT)"]].copy()
    t05_rows["Talep Kodu"] = t05_rows["Talep Kodu"].apply(to_clean_str)
    t05_rows["Talep Adı"] = t05_rows["Talep Adı"].apply(to_clean_str)
    t05_rows["Ana Talep Proje Kodu (LWT)"] = t05_rows["Ana Talep Proje Kodu (LWT)"].apply(to_clean_str)
    t05_rows = t05_rows.reset_index(drop=True)

    # T06 - Bir Önceki Protokol Bilgileri (Sadece AD, DP, BD, BC)
    t06: Dict[str, Any] = {}
    if include_change_sections:
        prev_rows = protokol_df[
            protokol_df["Protokol"].apply(to_clean_str) == prev_protokol
        ].reset_index(drop=True) if prev_protokol else pd.DataFrame()
        prev0 = prev_rows.iloc[0] if not prev_rows.empty else pd.Series(dtype=object)
        prev_marj = to_clean_float(prev0.get("Tavan Bütçe Marjı"))
        t06 = {
            "T06_Proje_Kodu": to_clean_str(prev0.get("Proje Kodu")),
            "T06_Proje_Adı": to_clean_str(prev0.get("Proje Adı")),
            "T06_Protokol": to_clean_str(prev0.get("Protokol")),
            "T06_Onay_Tarihi": to_clean_date_str(prev0.get("Onay Tarihi")),
            "T06_Başlangıç": to_clean_date_str(prev0.get("Başlangıç")),
            "T06_Bitiş": to_clean_date_str(prev0.get("Bitiş")),
            "T06_Tavan_Bütçe_Belirleme_Şekli": to_clean_str(prev0.get("Tavan Bütçe Belirleme Şekli")),
            "T06_Tavan_Bütçe_Marjı": f"%{100 * prev_marj:g}" if prev_marj is not None else "",
            "T06_Toplam_Bütçe": to_clean_float(prev0.get("Toplam Bütçe")),
        }

    # T07 - Proje Hedefleri (Teslimatlar)
    t07_cols = [
        "Teslimat", "Teslimat Adı", "Aşaması",
        "Pilot/Prod (BL)", "Yay. Bitiş (BL)",
        "Pilot/Prod (Güncel)", "Yaygınlaşma Bitiş (Güncel)",
    ]
    tsl_df = ensure_columns(teslimatlar_df, ["Proje Kodu", *t07_cols])
    t07_rows = tsl_df[
        (tsl_df["Proje Kodu"].apply(to_clean_str) == proje_kodu)
        & (tsl_df["Aşaması"].apply(to_clean_str) != "İptal")
    ][t07_cols].copy()
    t07_rows["Teslimat"] = t07_rows["Teslimat"].apply(to_clean_str)
    t07_rows["Teslimat Adı"] = t07_rows["Teslimat Adı"].apply(to_clean_str)
    t07_rows["Aşaması"] = t07_rows["Aşaması"].apply(to_clean_str)
    t07_rows["Pilot/Prod (BL)"] = t07_rows["Pilot/Prod (BL)"].apply(to_clean_date_str)
    t07_rows["Yay. Bitiş (BL)"] = t07_rows["Yay. Bitiş (BL)"].apply(to_clean_date_str)
    t07_rows["Pilot/Prod (Güncel)"] = t07_rows["Pilot/Prod (Güncel)"].apply(to_clean_date_str)
    t07_rows["Yaygınlaşma Bitiş (Güncel)"] = t07_rows["Yaygınlaşma Bitiş (Güncel)"].apply(to_clean_date_str)
    t07_rows = t07_rows.reset_index(drop=True)

    # T08 - Kaynak Dağılımı (Talep Planlanan Efor)
    t08_cols = [
        "Proje Kodu", "Aşama Adı", "Sorumlu", "İlk Protokol",
        "Baseline", "Güncel", "Fark (Güncel-Baseline)", "FilterValue (CN)", "Durumu",
    ]
    tpe_pdf = ensure_columns(tpe_df, t08_cols)
    tpe_pdf["_pk"] = tpe_pdf["Proje Kodu"].apply(to_clean_str)
    tpe_pdf["_fv"] = tpe_pdf["FilterValue (CN)"].apply(lambda x: 0.0 if to_clean_float(x) is None else to_clean_float(x))
    tpe_pdf["_durum"] = tpe_pdf["Durumu"].apply(to_clean_str)

    t08_rows = tpe_pdf[(tpe_pdf["_pk"] == proje_kodu) & (tpe_pdf["_fv"] > 0)].copy()
    t08_sabit_fallback = False
    if t08_rows.empty:
        t08_rows = tpe_pdf[
            (tpe_pdf["_pk"] == proje_kodu)
            & (tpe_pdf["_durum"] == "Sabit")
            & (tpe_pdf["_fv"] > 0)
        ].copy()
        t08_sabit_fallback = True

    for num_col in ["İlk Protokol", "Baseline", "Güncel", "Fark (Güncel-Baseline)"]:
        t08_rows[num_col] = t08_rows[num_col].apply(lambda x: 0.0 if to_clean_float(x) is None else to_clean_float(x))

    t08_totals = {
        "T08_İlk_Protokol_Total": float(t08_rows["İlk Protokol"].sum()),
        "T08_Baseline_Total": float(t08_rows["Baseline"].sum()),
        "T08_Güncel_Total": float(t08_rows["Güncel"].sum()),
        "T08_Fark_Total": float(int(round(float(t08_rows["Fark (Güncel-Baseline)"].sum()), 0))),
        "T08_Fark_Total_Raw": float(t08_rows["Fark (Güncel-Baseline)"].sum()),
        "T08_Satir_Sayisi": len(t08_rows),
        "T08_Sabit_Fallback": t08_sabit_fallback,
    }

    # T09 - Etkileşimdeki Projeler (Sadece AD, DP, BD, BC)
    t09: Dict[str, Any] = {}
    if include_change_sections:
        t09 = {
            "T09_Etkileşimdeki_Projeler": to_clean_str(p0.get("Etkileşimdeki Projeler")),
            "T09_Etkileşimdeki_Projeler_-_Etki_Detayı": to_clean_str(p0.get("Etkileşimdeki Projeler - Etki Detayı")),
        }

    # T10 - Değişiklik Sebebi / CR Listesi (Sadece AD, DP, BD, BC)
    t10: Dict[str, Any] = {}
    if include_change_sections:
        cr_rows = cr_df[cr_df["Protokol"].apply(to_clean_str) == to_clean_str(protokol)].reset_index(drop=True)
        cr0 = cr_rows.iloc[0] if not cr_rows.empty else pd.Series(dtype=object)
        t10 = {
            "T10_Değişiklik_No": to_clean_str(cr0.get("Değişiklik No")),
            "T10_Değişiklik_Adı": to_clean_str(cr0.get("Değişiklik Adı")),
            "T10_Değişiklik_Tarihi": to_clean_date_str(cr0.get("Değişiklik Tarihi")),
            "T10_Değişiklik_Maliyeti": to_clean_float(cr0.get("Değişiklik Maliyeti")),
            "T10_Değ._Gerçekleştiği_Aşama": to_clean_str(cr0.get("Değ. Gerçekleştiği Aşama")),
            "T10_Değişiklik_Sebebi": to_clean_str(cr0.get("Değişiklik Sebebi")),
            "T10_Değişiklik_Gerekçesi": to_clean_str(cr0.get("Değişiklik Gerekçesi")),
        }

    return {
        "protokol": protokol,
        "protokol_id": protokol_id,
        "proje_kodu": proje_kodu,
        "durum": durum,
        "include_change_sections": include_change_sections,
        "T01": t01,
        "T02": t02,
        "T03": t03,
        "T04": t04,
        "T05": t05_rows,
        "T06": t06,
        "T07": t07_rows,
        "T08_totals": t08_totals,
        "T08_rows": t08_rows[["Proje Kodu", "Aşama Adı", "Sorumlu", "İlk Protokol", "Baseline", "Güncel", "Fark (Güncel-Baseline)"]].reset_index(drop=True),
        "T09": t09,
        "T10": t10,
    }


# ---------------------------------------------------------------------------
# KMKSunumu Veri Hazırlama ve Çıkarım Mantığı
# ---------------------------------------------------------------------------
def extract_kmk_sunumu_data(
    raw_data: Dict[str, pd.DataFrame],
    proje_kodu: str,
    budget_multiplier: float = DEFAULT_BUDGET_MULTIPLIER,
) -> Dict[str, Any]:
    """
    KMKSunumu.txt kodundaki hesaplama, filtreleme ve birleştirme mantığını
    birebir çalıştırarak slayt değerlerini üretir.
    """
    warnings_list: List[str] = []

    protokollistesi = ensure_columns(
        raw_data["Protokol Listesi"],
        ["Proje Kodu", "Bir Önceki Protokol", "Onay Tarihi", "Başlangıç", "Bitiş", "Toplam Bütçe", "Protokol", "Softtech Bütçesi"],
    )
    projeler = ensure_columns(
        raw_data["Projeler"],
        ["Proje Kodu", "Proje Adı", "Yönetim Modeli", "Ana Sorumlu Direktörlük", "Müşteri", "Proje Yöneticisi", "Product Owner"],
    )
    talepler = ensure_columns(
        raw_data["KMB Talepleri"],
        ["Talep Kodu", "Ana Talep Kodu (L)", "Talep Adı", "Talep Sahibi Bölüm", "Talepten Sorumlu Direktörlük", "Proje Kodu", "Talep Planlama Durumu", "Proje Durumu", "Talep Tipi"],
    )
    teslimatlar = ensure_columns(
        raw_data["Teslimatlar"],
        ["Proje Kodu", "Teslimat", "Teslimat Adı", "Aşaması", "Pilot/Prod (BL)", "Yay. Bitiş (BL)", "Pilot/Prod (Güncel)", "Yaygınlaşma Bitiş (Güncel)", "Teslimat MP Yılı", "Softtech Efor", "Dış Kaynak Efor", "Banka Efor"],
    )
    tpe = ensure_columns(
        raw_data["Talep Planlanan Efor"],
        ["ID", "Proje Kodu (WT)", "Proje Kodu", "Müdürlük:Kod", "Yıl", "Talep: Kodu", "Bağlantılı Talep:Talep Kodu", "Baseline", "Güncel", "Fark (Güncel-Baseline)", *TPE_G_QUARTER_COLS],
    )
    crlistesi = ensure_columns(
        raw_data["CR Listesi"],
        ["Proje Kodu", "Protokol", "Değişiklik No", "Değişiklik Adı", "Değişiklik Sebebi", "Değişiklik Gerekçesi", "Değişiklik Maliyeti", "Değ. Gerçekleştiği Aşama"],
    )
    kmkgundem = ensure_columns(
        raw_data["KMK Gündem"],
        ["Gündem Statüsü", "Proje Kodu&Adı:Proje Kodu", "KMK'ya Geliş Sebebi", "KMK Tarihi", "Proje Kodu&Adı:Talep Kodu (WT)"],
    )
    mudurlukler = ensure_columns(
        raw_data["Müdürlükler"],
        ["ID", "Kod", "Kaynak", "Kaynak Tipi", "Yıl"],
    )
    mpbutce = ensure_columns(
        raw_data["MP Bütçe"],
        ["ID", "Ana Talep Kodu", "Bağlantılı Talep Kodu", "Müdürlük Kodu", "Kaynak Tipi", "Bütçe Eforu", "Müdürlüğün Bağlı Olduğu Direktörlük", "MP Yılı"],
    )

    # --- 1) TPE hazırlığı (KMKSunumu.txt L216-L314, L858-L920) ---
    # KMKSunumu 'Proje Kodu (WT)' kolonunu 'Proje Kodu' olarak kullanır.
    if not tpe["Proje Kodu (WT)"].apply(to_clean_str).eq("").all():
        tpe["Proje Kodu"] = tpe["Proje Kodu (WT)"].apply(to_clean_str)
    else:
        tpe["Proje Kodu"] = tpe["Proje Kodu"].apply(to_clean_str)

    tpe["Kod"] = tpe["Müdürlük:Kod"].apply(to_clean_str)
    tpe["Bağlantılı Talep:Talep Kodu"] = tpe["Bağlantılı Talep:Talep Kodu"].apply(to_clean_str)
    tpe["Talep Kodu"] = tpe["Talep: Kodu"].apply(to_clean_str)
    tpe["TalepKodu_tüm"] = np.where(
        tpe["Bağlantılı Talep:Talep Kodu"] != "",
        tpe["Bağlantılı Talep:Talep Kodu"],
        tpe["Talep Kodu"],
    )

    mudurlukler["Kod"] = mudurlukler["Kod"].apply(to_clean_str)
    dup_mud = mudurlukler[mudurlukler["Kod"] != ""]["Kod"].duplicated().any()
    if dup_mud:
        warnings_list.append(
            "UYARI: KMKSunumu kodunda 'Müdürlükler' listesi yıl bazında filtrelenmediği için "
            "(L212 pasif) aynı Müdürlük Kodu birden fazla yılda yer alıyorsa TPE satırları çoklanabilir."
        )

    tpe = pd.merge(tpe, mudurlukler[["Kod", "Kaynak", "Kaynak Tipi"]], on="Kod", how="left")
    tpe = tpe[tpe["Proje Kodu"] == proje_kodu].copy()

    if tpe.empty:
        warnings_list.append(f"KMKSunumu: '{proje_kodu}' için Talep Planlanan Efor kaydı bulunamadı.")

    for col in [*TPE_G_QUARTER_COLS, "Baseline", "Güncel", "Fark (Güncel-Baseline)"]:
        tpe[col] = tpe[col].apply(lambda x: 0.0 if to_clean_float(x) is None else to_clean_float(x))

    tpe["Sorumlu"] = np.where(
        tpe["Kaynak Tipi"] == "Softtech İç Kaynak",
        "Softtech Toplam",
        np.where(
            (tpe["Kaynak Tipi"] == "Dış Kaynak (Banka Sözleşmeli)")
            | (tpe["Kaynak Tipi"] == "Dış Kaynak (Softtech Sözleşmeli)"),
            "Dış Kaynak Toplam",
            np.where(
                (tpe["Kaynak Tipi"] == "VYB")
                | (tpe["Kaynak Tipi"] == "Yapay Zeka")
                | (tpe["Kaynak Tipi"] == "BT"),
                "Banka Toplam",
                tpe["Kaynak Tipi"].fillna(""),
            ),
        ),
    )

    # Proje bazlı toplamlar (KMKSunumu L865-L895)
    kmk_fark_total = float(tpe["Fark (Güncel-Baseline)"].sum()) if not tpe.empty else 0.0
    kmk_baseline_total = float(tpe["Baseline"].sum()) if not tpe.empty else 0.0
    kmk_g_toplam = float(tpe["Güncel"].sum()) if not tpe.empty else 0.0
    kmk_softtech_g_toplam = (
        float(tpe.loc[tpe["Kaynak Tipi"] == "Softtech İç Kaynak", "Güncel"].sum())
        if not tpe.empty
        else 0.0
    )

    # KaynakBazlıEfor (TPE_G çeyreklik ham efor toplamı, KMKSunumu L897-L900, L1085-L1150)
    if not tpe.empty:
        tpe["G_Toplam_Ham"] = tpe[TPE_G_QUARTER_COLS].sum(axis=1)
        g_sorumlu = (
            tpe.groupby("Sorumlu", as_index=False)["G_Toplam_Ham"]
            .sum()
            .rename(columns={"G_Toplam_Ham": "TPE_G"})
        )
    else:
        g_sorumlu = pd.DataFrame(columns=["Sorumlu", "TPE_G"])

    sorumlu_map = {"Banka Toplam": 0.0, "Dış Kaynak Toplam": 0.0, "Softtech Toplam": 0.0}
    for _, row in g_sorumlu.iterrows():
        s_key = str(row["Sorumlu"])
        if s_key in sorumlu_map:
            sorumlu_map[s_key] = round(float(row["TPE_G"]), 1)
    sorumlu_map["TOPLAM"] = round(
        sorumlu_map["Banka Toplam"] + sorumlu_map["Dış Kaynak Toplam"] + sorumlu_map["Softtech Toplam"],
        1,
    )

    # Kullanıcının kuralı: KaynakBazlıEfor (TPE_G ham efor) * 1.13
    kaynak_butce_113 = {
        k: round(v * budget_multiplier, 2) for k, v in sorumlu_map.items()
    }

    # --- 2) 2025 / 2026 TPE - MP Bütçe Karşılaştırma (T04 Direktörlük ve T05 Birleştirilen Talepler için) ---
    talepler["Proje Kodu"] = talepler["Proje Kodu"].apply(to_clean_str)
    talepler["Talep Kodu"] = talepler["Talep Kodu"].apply(to_clean_str)
    talepler["Ana Talep Kodu (L)"] = talepler["Ana Talep Kodu (L)"].apply(to_clean_str)
    talepler["Talep Adı"] = talepler["Talep Adı"].apply(to_clean_str)
    talepler["Talep Sahibi Bölüm"] = talepler["Talep Sahibi Bölüm"].apply(to_clean_str)
    talepler["Talepten Sorumlu Direktörlük"] = talepler["Talepten Sorumlu Direktörlük"].apply(to_clean_str)

    mpbutce["Talep Kodu"] = mpbutce["Ana Talep Kodu"].apply(to_clean_str)
    mpbutce["Bağlantılı Talep Kodu"] = mpbutce["Bağlantılı Talep Kodu"].apply(to_clean_str)
    mpbutce["Bütçe Eforu"] = mpbutce["Bütçe Eforu"].apply(lambda x: 0.0 if to_clean_float(x) is None else to_clean_float(x))
    mpbutce["MP Yılı"] = mpbutce["MP Yılı"].apply(to_clean_str)
    mpbutce["Key"] = mpbutce["Talep Kodu"] + " - " + mpbutce["Bağlantılı Talep Kodu"]

    t05_kmk_rows: List[Dict[str, str]] = []
    t04_kmk_direktorluk = ""

    for yil in ("2025", "2026"):
        mp_y = mpbutce[mpbutce["MP Yılı"] == yil]
        tpe_y = tpe[tpe["Yıl"].apply(to_clean_str) == yil].copy() if not tpe.empty else pd.DataFrame()
        if not tpe_y.empty:
            tpe_y["Key"] = tpe_y["Talep Kodu"] + " - " + tpe_y["TalepKodu_tüm"]
            tpe_y["G_Yil"] = tpe_y[["G Q1", "G Q2", "G Q3", "G Q4"]].sum(axis=1)
            tpe_y_sum = tpe_y.groupby("Key", as_index=False)["G_Yil"].sum()
        else:
            tpe_y_sum = pd.DataFrame(columns=["Key", "G_Yil"])

        mp_y_sum = mp_y.groupby("Key", as_index=False)["Bütçe Eforu"].sum() if not mp_y.empty else pd.DataFrame(columns=["Key", "Bütçe Eforu"])

        keys_df = pd.concat([mp_y_sum[["Key"]], tpe_y_sum[["Key"]]], ignore_index=True).drop_duplicates(subset=["Key"])
        if keys_df.empty:
            continue

        pb = keys_df.merge(mp_y_sum, on="Key", how="left").merge(tpe_y_sum, on="Key", how="left")
        pb["Bütçe Eforu"] = pb["Bütçe Eforu"].fillna(0.0)
        pb["G_Yil"] = pb["G_Yil"].fillna(0.0)
        pb = pb[(pb["Bütçe Eforu"] != 0) | (pb["G_Yil"] != 0)].copy()
        if pb.empty:
            continue

        split_keys = pb["Key"].str.split(" - ", n=1, expand=True)
        pb["AnaTalepKodu_Key"] = split_keys[0].fillna("")
        pb["BagTalepKodu"] = split_keys[1].fillna("") if split_keys.shape[1] > 1 else ""

        # Ana talebin proje koduna göre filtre (KMKSunumu L723, L730, L740, L747)
        pb = pb.merge(
            talepler[["Talep Kodu", "Proje Kodu"]].drop_duplicates("Talep Kodu"),
            left_on="AnaTalepKodu_Key",
            right_on="Talep Kodu",
            how="left",
        )
        pb = pb[pb["Proje Kodu"] == proje_kodu].copy()
        if pb.empty:
            continue

        pb = pb.merge(
            talepler[["Talep Kodu", "Talep Adı", "Ana Talep Kodu (L)", "Talepten Sorumlu Direktörlük"]].drop_duplicates("Talep Kodu"),
            left_on="BagTalepKodu",
            right_on="Talep Kodu",
            how="left",
            suffixes=("", "_bag"),
        )
        pb["TalepTürü"] = np.where(
            pb["BagTalepKodu"] == pb["AnaTalepKodu_Key"],
            "Ana Talep",
            np.where(
                pb["AnaTalepKodu_Key"] == pb["Ana Talep Kodu (L)"],
                "Birleştirildi",
                "Bağlantılı Talep",
            ),
        )

        ana_rows = pb[pb["TalepTürü"] == "Ana Talep"]
        if not ana_rows.empty and not t04_kmk_direktorluk:
            t04_kmk_direktorluk = to_clean_str(ana_rows.iloc[0].get("Talepten Sorumlu Direktörlük", ""))

        for _, r in pb[pb["TalepTürü"] == "Birleştirildi"].iterrows():
            t05_kmk_rows.append({
                "Talep Kodu": to_clean_str(r["BagTalepKodu"]),
                "Talep Adı": to_clean_str(r.get("Talep Adı", "")),
                "Yıl": yil,
            })

    t05_kmk_df = (
        pd.DataFrame(t05_kmk_rows).drop_duplicates(subset=["Talep Kodu"]).reset_index(drop=True)
        if t05_kmk_rows
        else pd.DataFrame(columns=["Talep Kodu", "Talep Adı", "Yıl"])
    )

    # --- 3) KMK Gündem (Kapak Slaytı & Geliş Sebebi, KMKSunumu L926-L954) ---
    kmkgundem["Proje Kodu"] = kmkgundem["Proje Kodu&Adı:Proje Kodu"].apply(to_clean_str)
    kmkgundem["Talep Kodu"] = kmkgundem["Proje Kodu&Adı:Talep Kodu (WT)"].apply(to_clean_str)
    kmk_proj = kmkgundem[kmkgundem["Proje Kodu"] == proje_kodu].copy()
    kmk_gelis_sebebi = ""
    kmk_talep_kodu = ""
    kmk_talep_adi = ""

    if not kmk_proj.empty:
        kmk_proj["_kmk_dt"] = pd.to_datetime(kmk_proj["KMK Tarihi"], errors="coerce")
        kmk_proj = kmk_proj.sort_values(by=["_kmk_dt"], ascending=False).drop_duplicates(subset=["Proje Kodu"], keep="first")
        kmk0 = kmk_proj.iloc[0]
        kmk_gelis_sebebi = to_clean_str(kmk0.get("KMK'ya Geliş Sebebi"))
        kmk_talep_kodu = to_clean_str(kmk0.get("Talep Kodu"))
        tlp_match = talepler[talepler["Talep Kodu"] == kmk_talep_kodu]
        if not tlp_match.empty:
            kmk_talep_adi = to_clean_str(tlp_match.iloc[0].get("Talep Adı"))
    else:
        warnings_list.append(f"KMKSunumu: '{proje_kodu}' için KMK Gündem kaydı bulunamadı.")

    # --- 4) Protokol Listesi (Proje Bilgileri slaytı, KMKSunumu L1657-L1802, L2081-L2111) ---
    protokollistesi["Proje Kodu"] = protokollistesi["Proje Kodu"].apply(to_clean_str)
    protokollistesi["Protokol"] = protokollistesi["Protokol"].apply(to_clean_str)
    protokollistesi["Bir Önceki Protokol"] = protokollistesi["Bir Önceki Protokol"].apply(to_clean_str)
    protokollistesi["_onay_dt"] = pd.to_datetime(protokollistesi["Onay Tarihi"], errors="coerce")

    p_onaysiz = protokollistesi.sort_values(by="_onay_dt", ascending=False, na_position="first")
    p_onaysiz = p_onaysiz[p_onaysiz["Proje Kodu"] == proje_kodu].drop_duplicates(subset=["Proje Kodu"], keep="first")

    # Son onaylı protokol tarihi (KMKSunumu L1665-L1670)
    p_onayli = protokollistesi[(protokollistesi["Proje Kodu"] == proje_kodu) & (protokollistesi["_onay_dt"].notna())]
    p_onayli = p_onayli.sort_values(by="_onay_dt", ascending=False)
    kmk_son_onay_tarihi = to_clean_date_str(p_onayli.iloc[0]["Onay Tarihi"]) if not p_onayli.empty else ""

    if p_onaysiz.empty:
        warnings_list.append(f"KMKSunumu: '{proje_kodu}' için Protokol Listesi kaydı bulunamadı.")
        po = pd.Series(dtype=object)
    else:
        po = p_onaysiz.iloc[0]

    kmk_protokol = to_clean_str(po.get("Protokol"))
    kmk_bir_onceki_protokol = to_clean_str(po.get("Bir Önceki Protokol"))
    kmk_baslangic = to_clean_date_str(po.get("Başlangıç"))
    kmk_bitis = to_clean_date_str(po.get("Bitiş"))

    # Önceki protokol satırı (KMKSunumu L1762-L1775)
    prev_kmk_rows = protokollistesi[protokollistesi["Protokol"] == kmk_bir_onceki_protokol] if kmk_bir_onceki_protokol else pd.DataFrame()
    prev_kmk0 = prev_kmk_rows.iloc[0] if not prev_kmk_rows.empty else pd.Series(dtype=object)

    kmk_onceki_baslangic = to_clean_date_str(prev_kmk0.get("Başlangıç"))
    kmk_onceki_bitis = to_clean_date_str(prev_kmk0.get("Bitiş"))
    kmk_onceki_butce_raw = to_clean_float(prev_kmk0.get("Toplam Bütçe"))
    kmk_onceki_butce = kmk_onceki_butce_raw if kmk_onceki_butce_raw is not None else 0.0

    # Proje bilgileri (Projeler + KMB Talepleri, KMKSunumu L1758, L1787-L1792)
    prj_match = projeler[projeler["Proje Kodu"].apply(to_clean_str) == proje_kodu]
    prj0 = prj_match.iloc[0] if not prj_match.empty else pd.Series(dtype=object)
    kmk_proje_adi = to_clean_str(prj0.get("Proje Adı"))
    kmk_yonetim_modeli = to_clean_str(prj0.get("Yönetim Modeli"))

    tlp_uniq = talepler[talepler["Proje Kodu"] == proje_kodu].drop_duplicates(subset=["Proje Kodu"], keep="first")
    kmk_proje_sahibi_bolum = to_clean_str(tlp_uniq.iloc[0].get("Talep Sahibi Bölüm")) if not tlp_uniq.empty else ""

    kmk_toplam_protokol_butce = round(kmk_g_toplam, 2)
    kmk_protokol_farki = round(kmk_toplam_protokol_butce - kmk_onceki_butce, 2)

    # --- 5) Teslimatlar (Teslimatlar ve Tarihleri 1..5, KMKSunumu L973-L1005) ---
    teslimatlar["Proje Kodu"] = teslimatlar["Proje Kodu"].apply(to_clean_str)
    teslimatlar["_mp_yili"] = teslimatlar["Teslimat MP Yılı"].apply(lambda x: int(to_clean_float(x)) if to_clean_float(x) is not None else 0)
    tsl_kmk = teslimatlar[
        (teslimatlar["Proje Kodu"] == proje_kodu) & (teslimatlar["_mp_yili"] > 2017)
    ].copy()
    tsl_kmk["Teslimat"] = tsl_kmk["Teslimat"].apply(to_clean_str)
    tsl_kmk["Teslimat Adı"] = tsl_kmk["Teslimat Adı"].apply(to_clean_str)
    tsl_kmk["Aşaması"] = tsl_kmk["Aşaması"].apply(to_clean_str)
    tsl_kmk["Yaygınlaştırma (Eski)"] = tsl_kmk["Yay. Bitiş (BL)"].apply(to_clean_date_str)
    tsl_kmk["Yaygınlaştırma (Yeni)"] = tsl_kmk["Yaygınlaşma Bitiş (Güncel)"].apply(to_clean_date_str)
    tsl_kmk = tsl_kmk[["Teslimat", "Teslimat Adı", "Aşaması", "Yaygınlaştırma (Eski)", "Yaygınlaştırma (Yeni)"]].reset_index(drop=True)

    # --- 6) CR Listesi / Değişiklik Gerekçesi (KMKSunumu L1350-L1366, L2097-L2102) ---
    crlistesi["Protokol"] = crlistesi["Protokol"].apply(to_clean_str)
    crlistesi["Proje Kodu"] = crlistesi["Proje Kodu"].apply(to_clean_str)
    cr_merged = pd.merge(
        crlistesi,
        protokollistesi[["Protokol", "_onay_dt"]].drop_duplicates(subset=["Protokol"]),
        on="Protokol",
        how="left",
    )
    cr_kmk = cr_merged[(cr_merged["_onay_dt"].isna()) & (cr_merged["Proje Kodu"] == proje_kodu)].reset_index(drop=True)
    cr_kmk0 = cr_kmk.iloc[0] if not cr_kmk.empty else pd.Series(dtype=object)
    kmk_degisiklik_maliyeti = round(kmk_fark_total, 1)

    return {
        "proje_kodu": proje_kodu,
        "kmk_gelis_sebebi": kmk_gelis_sebebi,
        "warnings": warnings_list,
        "ProjeBilgileri": {
            "Protokol": kmk_protokol,
            "Proje Kodu": to_clean_str(po.get("Proje Kodu")) or proje_kodu,
            "Proje Adı": kmk_proje_adi,
            "Yönetim Modeli": kmk_yonetim_modeli,
            "Proje Sahibi Bölüm": kmk_proje_sahibi_bolum,
            "Başlangıç": kmk_baslangic,
            "Bitiş": kmk_bitis,
            "Bir Önceki Protokol": kmk_bir_onceki_protokol,
            "Son Onay Tarihi": kmk_son_onay_tarihi,
            "Önceki Protokol Başlangıç": kmk_onceki_baslangic,
            "Önceki Protokol Bitiş": kmk_onceki_bitis,
            "Önceki Protokol Bütçe *": kmk_onceki_butce_raw,
            "Toplam Protokol Bütçe *": kmk_toplam_protokol_butce,
            "Protokol Farkı": kmk_protokol_farki,
        },
        "Kapak": {
            "Talep Kodu": kmk_talep_kodu,
            "Talep Adı": kmk_talep_adi,
            "Talepten Sorumlu Direktörlük": t04_kmk_direktorluk,
        },
        "KaynakBazli": {
            "TPE_G_Ham": sorumlu_map,
            "TPE_G_113": kaynak_butce_113,
            "Softtech_G_Toplam": round(kmk_softtech_g_toplam, 2),
        },
        "TPE_Totals": {
            "Baseline": round(kmk_baseline_total, 2),
            "G_Toplam": round(kmk_g_toplam, 2),
            "Fark": round(kmk_fark_total, 2),
        },
        "DegisiklikGerekcesi": {
            "Kayit_Var": not cr_kmk.empty,
            "Değişiklik No": to_clean_str(cr_kmk0.get("Değişiklik No")),
            "Değişiklik Adı": to_clean_str(cr_kmk0.get("Değişiklik Adı")),
            "Değişiklik Maliyeti": kmk_degisiklik_maliyeti,
            "Değ. Gerçekleştiği Aşama": to_clean_str(cr_kmk0.get("Değ. Gerçekleştiği Aşama")),
            "Değişiklik Sebebi": to_clean_str(cr_kmk0.get("Değişiklik Sebebi")),
            "Değişiklik Gerekçesi": to_clean_str(cr_kmk0.get("Değişiklik Gerekçesi")),
        },
        "Teslimatlar": tsl_kmk,
        "BirlestirilenTalepler": t05_kmk_df,
    }


# ---------------------------------------------------------------------------
# Karşılaştırma Motoru
# ---------------------------------------------------------------------------
def compare_single_field(
    tablo: str,
    pdf_field: str,
    pdf_val: Any,
    kmk_field: str,
    kmk_val: Any,
    value_type: str,
    tolerance: float,
    note: str = "",
) -> Dict[str, Any]:
    """Tek bir alanı (sayısal, tarih veya metin) karşılaştırır."""
    diff_val: Optional[float] = None

    if value_type == "number":
        p_num = to_clean_float(pdf_val)
        k_num = to_clean_float(kmk_val)
        if p_num is None and k_num is None:
            status = "EŞLEŞTİ"
        elif p_num is None or k_num is None:
            status = "EŞLEŞMEDİ"
            note = (note + " | " if note else "") + "Taraflardan birinde sayısal değer boş."
        else:
            diff_val = round(p_num - k_num, 4)
            abs_diff = abs(diff_val)
            if abs_diff == 0:
                status = "EŞLEŞTİ"
            elif abs_diff <= tolerance:
                status = "EŞLEŞTİ (Marj Dahilinde)"
            else:
                status = "EŞLEŞMEDİ"
        pdf_disp = format_display_value(p_num, "number")
        kmk_disp = format_display_value(k_num, "number")
    elif value_type == "date":
        p_str = to_clean_date_str(pdf_val)
        k_str = to_clean_date_str(kmk_val)
        status = "EŞLEŞTİ" if p_str == k_str else "EŞLEŞMEDİ"
        pdf_disp = p_str or "-"
        kmk_disp = k_str or "-"
    else:
        p_str = to_clean_str(pdf_val)
        k_str = to_clean_str(kmk_val)
        status = "EŞLEŞTİ" if p_str.casefold() == k_str.casefold() else "EŞLEŞMEDİ"
        pdf_disp = p_str or "-"
        kmk_disp = k_str or "-"

    return {
        "Tablo": tablo,
        "ProtokolPDF Alanı": pdf_field,
        "ProtokolPDF Değeri": pdf_disp,
        "KMKSunumu Karşılığı": kmk_field,
        "KMKSunumu Değeri": kmk_disp,
        "Fark (PDF - KMK)": "" if diff_val is None else round(diff_val, 2),
        "Durum": status,
        "Açıklama": note,
    }


def compare_protocol(
    raw_data: Dict[str, pd.DataFrame],
    protokol: str,
    tolerance: float = DEFAULT_TOLERANCE,
    budget_multiplier: float = DEFAULT_BUDGET_MULTIPLIER,
) -> Dict[str, Any]:
    """Bir protokol için ProtokolPDF ve KMKSunumu değerlerinin tamamını karşılaştırır."""
    pdf = extract_protokol_pdf_data(raw_data, protokol)
    kmk = extract_kmk_sunumu_data(raw_data, pdf["proje_kodu"], budget_multiplier=budget_multiplier)

    pb = kmk["ProjeBilgileri"]
    kp = kmk["Kapak"]
    kb_ham = kmk["KaynakBazli"]["TPE_G_Ham"]
    kb_113 = kmk["KaynakBazli"]["TPE_G_113"]
    tpe_t = kmk["TPE_Totals"]
    dg = kmk["DegisiklikGerekcesi"]

    rows: List[Dict[str, Any]] = []
    unmatched_in_kmk: List[Dict[str, Any]] = []

    def add_cmp(tablo, p_field, p_val, k_field, k_val, vtype, note=""):
        rows.append(compare_single_field(tablo, p_field, p_val, k_field, k_val, vtype, tolerance, note))

    def add_unmatched(tablo, p_field, p_val, vtype, reason):
        unmatched_in_kmk.append({
            "Tablo": tablo,
            "ProtokolPDF Alanı": p_field,
            "ProtokolPDF Değeri": format_display_value(p_val, vtype),
            "Neden Eşleştirilemedi": reason,
        })

    # ---- T01: Güncel Protokol Bilgileri ----
    t01 = pdf["T01"]
    add_cmp("T01", "T01_Protokol", t01["T01_Protokol"], "Proje Bilgileri -> Protokol", pb["Protokol"], "text")
    add_cmp("T01", "T01_Proje_Kodu", t01["T01_Proje_Kodu"], "Proje Bilgileri -> Proje Kodu", pb["Proje Kodu"], "text")
    add_cmp("T01", "T01_Proje_Adı", t01["T01_Proje_Adı"], "Proje Bilgileri -> Proje Adı", pb["Proje Adı"], "text", "PDF: Protokol Listesi / KMK: Projeler")
    add_cmp("T01", "T01_Başlangıç", t01["T01_Başlangıç"], "Proje Bilgileri -> Başlangıç", pb["Başlangıç"], "date")
    add_cmp("T01", "T01_Bitiş", t01["T01_Bitiş"], "Proje Bilgileri -> Bitiş", pb["Bitiş"], "date")
    add_cmp("T01", "T01_Proje_Yönetim_Modeli", t01["T01_Proje_Yönetim_Modeli"], "Proje Bilgileri -> Yönetim Modeli", pb["Yönetim Modeli"], "text", "PDF: Protokol Listesi / KMK: Projeler")
    add_cmp("T01", "T01_Bir_Önceki_Protokol", t01["T01_Bir_Önceki_Protokol"], "Kod İçi -> Bir Önceki Protokol", pb["Bir Önceki Protokol"], "text", "KMKSunumu slaytında doğrudan basılmaz, önceki protokol eşleştirmesinde kullanılır.")

    # ---- T02: Güncel Bütçe Bilgileri ----
    t02 = pdf["T02"]
    add_cmp(
        "T02", "T02_Softtech_Bütçesi", t02["T02_Softtech_Bütçesi"],
        f"Kaynak Bazlı Efor (Softtech Toplam TPE_G × {budget_multiplier})", kb_113["Softtech Toplam"],
        "number",
        f"KMK TPE_G Ham: {kb_ham['Softtech Toplam']} × {budget_multiplier} = {kb_113['Softtech Toplam']} (Kod içi Softtech_G_Toplam: {kmk['KaynakBazli']['Softtech_G_Toplam']})",
    )
    add_cmp(
        "T02", "T02_Banka_Bütçesi", t02["T02_Banka_Bütçesi"],
        f"Kaynak Bazlı Efor (Banka Toplam TPE_G × {budget_multiplier})", kb_113["Banka Toplam"],
        "number",
        f"KMK TPE_G Ham: {kb_ham['Banka Toplam']} × {budget_multiplier} = {kb_113['Banka Toplam']}",
    )
    add_cmp(
        "T02", "T02_Dış_Firma_Bütçesi", t02["T02_Dış_Firma_Bütçesi"],
        f"Kaynak Bazlı Efor (Dış Kaynak Toplam TPE_G × {budget_multiplier})", kb_113["Dış Kaynak Toplam"],
        "number",
        f"KMK TPE_G Ham: {kb_ham['Dış Kaynak Toplam']} × {budget_multiplier} = {kb_113['Dış Kaynak Toplam']}",
    )
    add_cmp(
        "T02", "T02_Toplam_Bütçe", t02["T02_Toplam_Bütçe"],
        "Proje Bilgileri -> Toplam Protokol Bütçe *", pb["Toplam Protokol Bütçe *"],
        "number",
        "PDF: Protokol Listesi['Toplam Bütçe'] / KMK: TPE['Güncel'] toplamı (G_Toplam)",
    )
    add_cmp(
        "T02", "T02_Toplam_Bütçe (Çapraz Kontrol)", t02["T02_Toplam_Bütçe"],
        f"Kaynak Bazlı Efor (TOPLAM TPE_G × {budget_multiplier})", kb_113["TOPLAM"],
        "number",
        f"KMK TPE_G TOPLAM Ham: {kb_ham['TOPLAM']} × {budget_multiplier} = {kb_113['TOPLAM']}",
    )
    add_unmatched("T02", "T02_Tavan_Bütçe_Belirleme_Şekli", t02["T02_Tavan_Bütçe_Belirleme_Şekli"], "text", "KMKSunumu kodunda çekilmiyor.")
    add_unmatched("T02", "T02_Tavan_Bütçe_Marjı", t02["T02_Tavan_Bütçe_Marjı"], "text", "KMKSunumu kodunda çekilmiyor.")

    # ---- T03: Proje Bilgileri ----
    t03 = pdf["T03"]
    add_cmp("T03", "T03_Proje_Kodu", t03["T03_Proje_Kodu"], "Proje Bilgileri -> Proje Kodu", pb["Proje Kodu"], "text")
    add_cmp("T03", "T03_Proje_Adı", t03["T03_Proje_Adı"], "Proje Bilgileri -> Proje Adı", pb["Proje Adı"], "text")
    add_cmp("T03", "T03_Proje_Sahibi_Bölüm_(WT)", t03["T03_Proje_Sahibi_Bölüm_(WT)"], "Proje Bilgileri -> Proje Sahibi Bölüm", pb["Proje Sahibi Bölüm"], "text", "PDF: Projeler / KMK: KMB Talepleri")
    add_unmatched("T03", "T03_Ana_Uygulama_Kodu_(WT)", t03["T03_Ana_Uygulama_Kodu_(WT)"], "text", "KMKSunumu kodunda çekilmiyor.")
    add_unmatched("T03", "T03_Ana_Uygulama_Adı_(WT)", t03["T03_Ana_Uygulama_Adı_(WT)"], "text", "KMKSunumu kodunda çekilmiyor.")

    # ---- T04: Ana Talep Bilgileri ----
    t04 = pdf["T04"]
    add_cmp("T04", "T04_Talep_Kodu", t04["T04_Talep_Kodu"], "Kapak Slaytı -> Talep Kodu", kp["Talep Kodu"], "text", "PDF: KMB Talepleri / KMK: KMK Gündem")
    add_cmp("T04", "T04_Talep_Adı", t04["T04_Talep_Adı"], "Kapak Slaytı -> Talep Adı", kp["Talep Adı"], "text")
    add_cmp("T04", "T04_Talep_Sahibi_Bölüm", t04["T04_Talep_Sahibi_Bölüm"], "Proje Bilgileri -> Proje Sahibi Bölüm", pb["Proje Sahibi Bölüm"], "text")
    if kp["Talepten Sorumlu Direktörlük"]:
        add_cmp("T04", "T04_Talepten_Sorumlu_Direktörlük", t04["T04_Talepten_Sorumlu_Direktörlük"], "2025/2026 Bütçe Karşılaştırma (Ana Talep) -> Talepten Sorumlu Direktörlük", kp["Talepten Sorumlu Direktörlük"], "text")
    else:
        add_unmatched("T04", "T04_Talepten_Sorumlu_Direktörlük", t04["T04_Talepten_Sorumlu_Direktörlük"], "text", "KMKSunumu 2025/2026 Bütçe Karşılaştırma tablosunda Ana Talep kaydı bulunamadı.")

    # ---- T06: Bir Önceki Protokol Bilgileri (AD, DP, BD, BC) ----
    if pdf["include_change_sections"]:
        t06 = pdf["T06"]
        add_cmp("T06", "T06_Proje_Kodu", t06["T06_Proje_Kodu"], "Proje Bilgileri -> Proje Kodu", pb["Proje Kodu"], "text")
        add_cmp("T06", "T06_Proje_Adı", t06["T06_Proje_Adı"], "Proje Bilgileri -> Proje Adı", pb["Proje Adı"], "text", "PDF: Önceki Protokol / KMK: Güncel Projeler")
        add_cmp("T06", "T06_Protokol", t06["T06_Protokol"], "Kod İçi -> Bir Önceki Protokol", pb["Bir Önceki Protokol"], "text")
        add_cmp("T06", "T06_Onay_Tarihi", t06["T06_Onay_Tarihi"], "Kod İçi -> Son Onaylı Protokol Onay Tarihi", pb["Son Onay Tarihi"], "date")
        add_cmp("T06", "T06_Başlangıç", t06["T06_Başlangıç"], "Kod İçi -> Önceki Protokol Başlangıç", pb["Önceki Protokol Başlangıç"], "date")
        add_cmp("T06", "T06_Bitiş", t06["T06_Bitiş"], "Proje Bilgileri -> Önceki Protokol Bitiş", pb["Önceki Protokol Bitiş"], "date")
        add_cmp("T06", "T06_Toplam_Bütçe", t06["T06_Toplam_Bütçe"], "Proje Bilgileri -> Önceki Protokol Bütçe *", pb["Önceki Protokol Bütçe *"], "number")
        add_unmatched("T06", "T06_Tavan_Bütçe_Belirleme_Şekli", t06["T06_Tavan_Bütçe_Belirleme_Şekli"], "text", "KMKSunumu kodunda çekilmiyor.")
        add_unmatched("T06", "T06_Tavan_Bütçe_Marjı", t06["T06_Tavan_Bütçe_Marjı"], "text", "KMKSunumu kodunda çekilmiyor.")

    # ---- T08: Kaynak Dağılımı Toplamları ----
    t08t = pdf["T08_totals"]
    add_cmp("T08", "T08_Baseline_Total", t08t["T08_Baseline_Total"], "Kod İçi -> Baseline (TPE Toplam)", tpe_t["Baseline"], "number", "PDF: FilterValue (CN) > 0 filtresi var / KMK: filtresiz")
    if pdf["include_change_sections"] and pb["Önceki Protokol Bütçe *"] is not None:
        add_cmp("T08", "T08_Baseline_Total (vs Önceki Protokol)", t08t["T08_Baseline_Total"], "Proje Bilgileri -> Önceki Protokol Bütçe *", pb["Önceki Protokol Bütçe *"], "number", "Baseline toplamı ile Önceki Protokol Bütçesi çapraz kontrolü")
    add_cmp("T08", "T08_Güncel_Total", t08t["T08_Güncel_Total"], "Proje Bilgileri -> Toplam Protokol Bütçe *", pb["Toplam Protokol Bütçe *"], "number", "PDF: TPE['Güncel'] (FilterValue > 0) / KMK: TPE['Güncel'] (tümü)")
    add_cmp("T08", "T08_Fark_Total", t08t["T08_Fark_Total"], "Değişiklik Gerekçesi -> Değişiklik Maliyeti", dg["Değişiklik Maliyeti"], "number", f"PDF ham fark: {t08t['T08_Fark_Total_Raw']:.2f} -> tam sayıya yuvarlı; KMK: TPE Fark toplamı (round 1)")
    if pdf["include_change_sections"] and pb["Önceki Protokol Bütçe *"] is not None:
        add_cmp("T08", "T08_Fark_Total (vs Protokol Farkı)", t08t["T08_Fark_Total"], "Proje Bilgileri -> Protokol Farkı", pb["Protokol Farkı"], "number", "PDF T08 Fark Toplamı vs KMK (Toplam - Önceki Protokol Bütçe)")

    add_unmatched("T08", "T08_İlk_Protokol_Total", t08t["T08_İlk_Protokol_Total"], "number", "KMKSunumu kodunda 'İlk Protokol' kolonu çekilmiyor.")
    add_unmatched("T08", "T08_Satır_Bazlı_Kırılım (Aşama Adı / Sorumlu)", f"{t08t['T08_Satir_Sayisi']} satır", "text", "KMKSunumu aşama bazlı kırılım tutmuyor (sadece Softtech/Banka/Dış Kaynak toplamları mevcut).")

    # ---- T09: Etkileşimdeki Projeler (AD, DP, BD, BC) ----
    if pdf["include_change_sections"]:
        t09 = pdf["T09"]
        add_unmatched("T09", "T09_Etkileşimdeki_Projeler", t09["T09_Etkileşimdeki_Projeler"], "text", "KMKSunumu kodunda çekilmiyor.")
        add_unmatched("T09", "T09_Etkileşimdeki_Projeler_-_Etki_Detayı", t09["T09_Etkileşimdeki_Projeler_-_Etki_Detayı"], "text", "KMKSunumu kodunda çekilmiyor.")

    # ---- T10: Değişiklik Sebebi / CR Listesi (AD, DP, BD, BC) ----
    if pdf["include_change_sections"]:
        t10 = pdf["T10"]
        cr_note = "" if dg["Kayit_Var"] else "KMKSunumu yalnızca 'Onay Tarihi' boş olan protokollerin CR kayıtlarını alır."
        add_cmp("T10", "T10_Değişiklik_No", t10["T10_Değişiklik_No"], "Değişiklik Gerekçesi -> Değişiklik No", dg["Değişiklik No"], "text", cr_note)
        add_cmp("T10", "T10_Değişiklik_Adı", t10["T10_Değişiklik_Adı"], "Değişiklik Gerekçesi -> Değişiklik Adı", dg["Değişiklik Adı"], "text", cr_note)
        add_cmp("T10", "T10_Değişiklik_Maliyeti", t10["T10_Değişiklik_Maliyeti"], "Değişiklik Gerekçesi -> Değişiklik Maliyeti", dg["Değişiklik Maliyeti"], "number", "PDF: CR Listesi['Değişiklik Maliyeti'] (round 2) / KMK: TPE['Fark (Güncel-Baseline)'] toplamı (round 1)")
        add_cmp("T10", "T10_Değ._Gerçekleştiği_Aşama", t10["T10_Değ._Gerçekleştiği_Aşama"], "Değişiklik Gerekçesi -> Değ. Gerçekleştiği Aşama", dg["Değ. Gerçekleştiği Aşama"], "text", cr_note)
        add_cmp("T10", "T10_Değişiklik_Sebebi", t10["T10_Değişiklik_Sebebi"], "Değişiklik Gerekçesi -> Değişiklik Sebebi", dg["Değişiklik Sebebi"], "text", cr_note)
        add_cmp("T10", "T10_Değişiklik_Gerekçesi", t10["T10_Değişiklik_Gerekçesi"], "Değişiklik Gerekçesi -> Değişiklik Gerekçesi", dg["Değişiklik Gerekçesi"], "text", cr_note)
        add_unmatched("T10", "T10_Değişiklik_Tarihi", t10["T10_Değişiklik_Tarihi"], "date", "KMKSunumu CR Listesi'nden 'Değişiklik Tarihi' kolonunu çekmiyor.")

    # ---- T07: Teslimatlar Satır Bazlı Karşılaştırma ----
    t07_pdf = pdf["T07"]
    t07_kmk = kmk["Teslimatlar"]
    pdf_tsl_map = {r["Teslimat"]: r for _, r in t07_pdf.iterrows() if r["Teslimat"]}
    kmk_tsl_map = {r["Teslimat"]: r for _, r in t07_kmk.iterrows() if r["Teslimat"]}
    all_tsl_keys = sorted(set(pdf_tsl_map.keys()) | set(kmk_tsl_map.keys()))

    t07_cmp_rows: List[Dict[str, Any]] = []
    for tsl_no in all_tsl_keys:
        pr = pdf_tsl_map.get(tsl_no)
        kr = kmk_tsl_map.get(tsl_no)
        if pr is not None and kr is None:
            t07_cmp_rows.append({
                "Teslimat": tsl_no,
                "Alan": "Teslimat Varlığı",
                "ProtokolPDF Değeri": f"Var (Aşama: {pr['Aşaması']})",
                "KMKSunumu Değeri": "Yok",
                "Durum": "EŞLEŞMEDİ",
                "Açıklama": "KMKSunumu 'Teslimat MP Yılı > 2017' filtresi nedeniyle dışlanmış olabilir.",
            })
            continue
        if pr is None and kr is not None:
            is_iptal = kr["Aşaması"] == "İptal"
            t07_cmp_rows.append({
                "Teslimat": tsl_no,
                "Alan": "Teslimat Varlığı",
                "ProtokolPDF Değeri": "Yok",
                "KMKSunumu Değeri": f"Var (Aşama: {kr['Aşaması']})",
                "Durum": "BİLGİ (Filtre Farkı)" if is_iptal else "EŞLEŞMEDİ",
                "Açıklama": "ProtokolPDF 'Aşaması != İptal' filtresi uygular; KMKSunumu İptal teslimatları da gösterir." if is_iptal else "ProtokolPDF'te bulunmuyor.",
            })
            continue

        for p_col, k_col, vtype in [
            ("Teslimat Adı", "Teslimat Adı", "text"),
            ("Aşaması", "Aşaması", "text"),
            ("Yay. Bitiş (BL)", "Yaygınlaştırma (Eski)", "date"),
            ("Yaygınlaşma Bitiş (Güncel)", "Yaygınlaştırma (Yeni)", "date"),
        ]:
            c = compare_single_field("T07", p_col, pr[p_col], k_col, kr[k_col], vtype, tolerance)
            t07_cmp_rows.append({
                "Teslimat": tsl_no,
                "Alan": p_col,
                "ProtokolPDF Değeri": c["ProtokolPDF Değeri"],
                "KMKSunumu Değeri": c["KMKSunumu Değeri"],
                "Durum": c["Durum"],
                "Açıklama": c["Açıklama"],
            })

    add_unmatched("T07", "T07_Pilot/Prod_(BL)", f"{len(t07_pdf)} teslimat", "text", "KMKSunumu slaytlarında gösterilmiyor.")
    add_unmatched("T07", "T07_Pilot/Prod_(Güncel)", f"{len(t07_pdf)} teslimat", "text", "KMKSunumu kodunda işlenip L1215'te drop ediliyor (slaytta yok).")

    # ---- T05: Birleştirilen Talepler Satır Bazlı Karşılaştırma ----
    t05_pdf = pdf["T05"]
    t05_kmk = kmk["BirlestirilenTalepler"]
    pdf_t05_map = {r["Talep Kodu"]: r for _, r in t05_pdf.iterrows() if r["Talep Kodu"]}
    kmk_t05_map = {r["Talep Kodu"]: r for _, r in t05_kmk.iterrows() if r["Talep Kodu"]}
    all_t05_keys = sorted(set(pdf_t05_map.keys()) | set(kmk_t05_map.keys()))

    t05_cmp_rows: List[Dict[str, Any]] = []
    for t_kod in all_t05_keys:
        pr = pdf_t05_map.get(t_kod)
        kr = kmk_t05_map.get(t_kod)
        if pr is not None and kr is None:
            t05_cmp_rows.append({
                "Talep Kodu": t_kod,
                "ProtokolPDF Talep Adı": pr["Talep Adı"],
                "KMKSunumu Talep Adı": "Yok",
                "Durum": "EŞLEŞMEDİ",
                "Açıklama": "KMKSunumu yalnızca 2025/2026 yılında eforu (>0) bulunan birleştirilen talepleri slayta basar.",
            })
        elif pr is None and kr is not None:
            t05_cmp_rows.append({
                "Talep Kodu": t_kod,
                "ProtokolPDF Talep Adı": "Yok",
                "KMKSunumu Talep Adı": kr["Talep Adı"],
                "Durum": "EŞLEŞMEDİ",
                "Açıklama": "KMKSunumu'nda 'Birleştirildi' olarak görünüyor ancak ProtokolPDF T05 filtresinde yok.",
            })
        else:
            eq = to_clean_str(pr["Talep Adı"]).casefold() == to_clean_str(kr["Talep Adı"]).casefold()
            t05_cmp_rows.append({
                "Talep Kodu": t_kod,
                "ProtokolPDF Talep Adı": pr["Talep Adı"],
                "KMKSunumu Talep Adı": kr["Talep Adı"],
                "Durum": "EŞLEŞTİ" if eq else "EŞLEŞMEDİ",
                "Açıklama": "" if eq else "Talep Adı farklı.",
            })

    add_unmatched("T05", "T05_Ana_Talep_Proje_Kodu_(LWT)", f"{len(t05_pdf)} talep", "text", "KMKSunumu kodunda bu kolon çekilmiyor.")

    # ---- Tüm Eşleşmeyenlerin Birleşik Özeti ----
    df_all = pd.DataFrame(rows)
    df_t07 = pd.DataFrame(t07_cmp_rows)
    df_t05 = pd.DataFrame(t05_cmp_rows)
    df_unmatched = pd.DataFrame(unmatched_in_kmk)

    mismatches_combined: List[Dict[str, Any]] = []
    for r in rows:
        if r["Durum"] == "EŞLEŞMEDİ":
            mismatches_combined.append(r)

    for r in t07_cmp_rows:
        if r["Durum"] == "EŞLEŞMEDİ":
            mismatches_combined.append({
                "Tablo": "T07 (Teslimat)",
                "ProtokolPDF Alanı": f"{r['Teslimat']} -> {r['Alan']}",
                "ProtokolPDF Değeri": r["ProtokolPDF Değeri"],
                "KMKSunumu Karşılığı": f"Teslimatlar ve Tarihleri -> {r['Alan']}",
                "KMKSunumu Değeri": r["KMKSunumu Değeri"],
                "Fark (PDF - KMK)": "",
                "Durum": "EŞLEŞMEDİ",
                "Açıklama": r["Açıklama"],
            })

    for r in t05_cmp_rows:
        if r["Durum"] == "EŞLEŞMEDİ":
            mismatches_combined.append({
                "Tablo": "T05 (Birleştirilen Talep)",
                "ProtokolPDF Alanı": f"Talep: {r['Talep Kodu']}",
                "ProtokolPDF Değeri": r["ProtokolPDF Talep Adı"],
                "KMKSunumu Karşılığı": "2025/2026 Bütçe Karşılaştırma (Birleştirildi)",
                "KMKSunumu Değeri": r["KMKSunumu Talep Adı"],
                "Fark (PDF - KMK)": "",
                "Durum": "EŞLEŞMEDİ",
                "Açıklama": r["Açıklama"],
            })

    df_mismatches = pd.DataFrame(mismatches_combined)

    total_checked = len(rows) + len(t07_cmp_rows) + len(t05_cmp_rows)
    exact_match = (
        int((df_all["Durum"] == "EŞLEŞTİ").sum()) if not df_all.empty else 0
    ) + (
        int((df_t07["Durum"] == "EŞLEŞTİ").sum()) if not df_t07.empty else 0
    ) + (
        int((df_t05["Durum"] == "EŞLEŞTİ").sum()) if not df_t05.empty else 0
    )
    margin_match = (
        int((df_all["Durum"] == "EŞLEŞTİ (Marj Dahilinde)").sum()) if not df_all.empty else 0
    )
    mismatch_count = len(mismatches_combined)

    summary = {
        "Kontrol Tarihi": dt.datetime.now().strftime("%d.%m.%Y %H:%M:%S"),
        "Protokol Kodu": pdf["protokol"],
        "Protokol Tipi": pdf["protokol_id"],
        "Protokol Durumu": pdf["durum"] or "-",
        "Proje Kodu": pdf["proje_kodu"],
        "Proje Adı": pdf["T01"]["T01_Proje_Adı"] or kmk["ProjeBilgileri"]["Proje Adı"],
        "KMK'ya Geliş Sebebi": kmk["kmk_gelis_sebebi"] or "-",
        "Sayısal Marj (Tolerans)": f"±{tolerance:g}",
        "KMK Efor Çarpanı": budget_multiplier,
        "Toplam Kontrol Edilen Alan": total_checked,
        "Birebir Eşleşen": exact_match,
        "Marj Dahilinde Eşleşen": margin_match,
        "Eşleşmeyen Alan Sayısı": mismatch_count,
        "KMKSunumu'nda Karşılığı Olmayan": len(unmatched_in_kmk),
        "Genel Durum": "UYUMLU" if mismatch_count == 0 else "UYUŞMAZLIK VAR",
    }

    return {
        "summary": summary,
        "warnings": kmk["warnings"],
        "df_mismatches": df_mismatches,
        "df_all": df_all,
        "df_t07": df_t07,
        "df_t05": df_t05,
        "df_unmatched": df_unmatched,
    }


# ---------------------------------------------------------------------------
# Excel Rapor Üretimi
# ---------------------------------------------------------------------------
def create_excel_report(result: Dict[str, Any], output_dir: str) -> str:
    """Renkli ve otomatik sütun genişlikli Excel raporu oluşturur."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_proto = re.sub(r"[^A-Za-z0-9._-]", "_", result["summary"]["Protokol Kodu"])
    excel_path = str(Path(output_dir) / f"Protokol_KMK_Karsilastirma_{safe_proto}_{ts}.xlsx")

    df_summary = pd.DataFrame(
        [{"Bilgi": k, "Değer": v} for k, v in result["summary"].items()]
    )
    if result["warnings"]:
        warn_df = pd.DataFrame(
            [{"Bilgi": f"Uyarı {i + 1}", "Değer": w} for i, w in enumerate(result["warnings"])]
        )
        df_summary = pd.concat([df_summary, warn_df], ignore_index=True)

    sheets = [
        ("Ozet", df_summary),
        ("Eslesmeyenler", result["df_mismatches"]),
        ("Tum_Alan_Karsilastirma", result["df_all"]),
        ("T07_Teslimatlar", result["df_t07"]),
        ("T05_Birlestirilen_Talepler", result["df_t05"]),
        ("KMKSunumunda_Olmayanlar", result["df_unmatched"]),
    ]

    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        for sheet_name, df in sheets:
            if df is None or df.empty:
                pd.DataFrame([{"Bilgi": "Kayıt bulunmamaktadır."}]).to_excel(
                    writer, sheet_name=sheet_name, index=False
                )
            else:
                df.to_excel(writer, sheet_name=sheet_name, index=False)

        # Openpyxl görsel biçimlendirme
        try:
            from openpyxl.styles import Alignment, Font, PatternFill

            header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
            header_font = Font(color="FFFFFF", bold=True, size=10)
            red_fill = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")
            red_font = Font(color="9C0006", bold=True)
            green_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
            green_font = Font(color="274E13")
            yellow_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
            yellow_font = Font(color="7F6000")

            for ws in writer.book.worksheets:
                ws.freeze_panes = "A2"
                if ws.max_row >= 1 and ws.max_column >= 1:
                    ws.auto_filter.ref = ws.dimensions

                # Başlık satırı stili
                for cell in ws[1]:
                    cell.fill = header_fill
                    cell.font = header_font
                    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

                # Durum sütununa göre renklendirme
                durum_col_idx = None
                for idx, cell in enumerate(ws[1], start=1):
                    if str(cell.value) == "Durum":
                        durum_col_idx = idx
                        break

                if durum_col_idx:
                    for r_idx in range(2, ws.max_row + 1):
                        val = str(ws.cell(row=r_idx, column=durum_col_idx).value or "")
                        if val == "EŞLEŞMEDİ":
                            for c_idx in range(1, ws.max_column + 1):
                                c = ws.cell(row=r_idx, column=c_idx)
                                c.fill = red_fill
                                if c_idx == durum_col_idx:
                                    c.font = red_font
                        elif val == "EŞLEŞTİ":
                            c = ws.cell(row=r_idx, column=durum_col_idx)
                            c.fill = green_fill
                            c.font = green_font
                        elif "Marj" in val or "BİLGİ" in val:
                            c = ws.cell(row=r_idx, column=durum_col_idx)
                            c.fill = yellow_fill
                            c.font = yellow_font

                # Otomatik sütun genişliği
                for col_cells in ws.columns:
                    max_len = 0
                    col_letter = col_cells[0].column_letter
                    for c in col_cells:
                        text = str(c.value or "")
                        max_len = max(max_len, min(len(text), 60))
                        c.alignment = Alignment(vertical="top", wrap_text=True)
                    ws.column_dimensions[col_letter].width = max(14, max_len + 4)
        except Exception as exc:
            logger.warning("Excel biçimlendirme sırasında uyarı: %s", exc)

    logger.info("Excel raporu oluşturuldu: %s", excel_path)
    return excel_path


# ---------------------------------------------------------------------------
# HTML E-posta Gövdesi ve SMTP Gönderimi
# ---------------------------------------------------------------------------
def build_email_html(result: Dict[str, Any]) -> str:
    """E-posta gövdesine yerleştirilecek okunabilir HTML raporu oluşturur."""
    s = result["summary"]
    df_mis = result["df_mismatches"]
    has_mismatch = not df_mis.empty

    status_color = "#C00000" if has_mismatch else "#274E13"
    status_bg = "#FCE4D6" if has_mismatch else "#E2EFDA"

    intro_text = (
        f"<strong>{html.escape(str(s['Protokol Kodu']))}</strong> ({html.escape(str(s['Proje Kodu']))} - "
        f"{html.escape(str(s['Proje Adı']))}) için <strong>ProtokolPDF</strong> ve <strong>KMK Sunumu</strong> "
        f"değerleri karşılaştırılmıştır. Aşağıda listelenen <strong>{s['Eşleşmeyen Alan Sayısı']}</strong> alanda "
        f"değerler birbiri ile eşleşmemektedir (sayısal tolerans: {html.escape(str(s['Sayısal Marj (Tolerans)']))})."
        if has_mismatch
        else f"<strong>{html.escape(str(s['Protokol Kodu']))}</strong> ({html.escape(str(s['Proje Kodu']))} - "
        f"{html.escape(str(s['Proje Adı']))}) için <strong>ProtokolPDF</strong> ve <strong>KMK Sunumu</strong> "
        f"alanlarının tamamı uyumludur (sayısal tolerans: {html.escape(str(s['Sayısal Marj (Tolerans)']))})."
    )

    mismatch_table_html = ""
    if has_mismatch:
        tr_rows = []
        for _, row in df_mis.iterrows():
            tr_rows.append(
                "<tr>"
                f"<td style='padding:6px 8px;border:1px solid #d9d9d9;'>{html.escape(str(row.get('Tablo', '')))}</td>"
                f"<td style='padding:6px 8px;border:1px solid #d9d9d9;'><strong>{html.escape(str(row.get('ProtokolPDF Alanı', '')))}</strong></td>"
                f"<td style='padding:6px 8px;border:1px solid #d9d9d9;background:#fff5f5;color:#9C0006;'><strong>{html.escape(str(row.get('ProtokolPDF Değeri', '')))}</strong></td>"
                f"<td style='padding:6px 8px;border:1px solid #d9d9d9;'>{html.escape(str(row.get('KMKSunumu Karşılığı', '')))}</td>"
                f"<td style='padding:6px 8px;border:1px solid #d9d9d9;background:#fff5f5;color:#9C0006;'><strong>{html.escape(str(row.get('KMKSunumu Değeri', '')))}</strong></td>"
                f"<td style='padding:6px 8px;border:1px solid #d9d9d9;text-align:right;'>{html.escape(str(row.get('Fark (PDF - KMK)', '')))}</td>"
                f"<td style='padding:6px 8px;border:1px solid #d9d9d9;font-size:12px;color:#555;'>{html.escape(str(row.get('Açıklama', '')))}</td>"
                "</tr>"
            )
        mismatch_table_html = (
            "<h3 style='color:#9C0006;margin-top:18px;'>Eşleşmeyen Alanlar</h3>"
            "<table style='border-collapse:collapse;width:100%;font-family:Calibri,Arial,sans-serif;font-size:13px;'>"
            "<thead><tr style='background:#1F4E78;color:#ffffff;'>"
            "<th style='padding:8px;border:1px solid #1F4E78;text-align:left;'>Tablo</th>"
            "<th style='padding:8px;border:1px solid #1F4E78;text-align:left;'>ProtokolPDF Alanı</th>"
            "<th style='padding:8px;border:1px solid #1F4E78;text-align:left;'>ProtokolPDF Değeri</th>"
            "<th style='padding:8px;border:1px solid #1F4E78;text-align:left;'>KMKSunumu Karşılığı</th>"
            "<th style='padding:8px;border:1px solid #1F4E78;text-align:left;'>KMKSunumu Değeri</th>"
            "<th style='padding:8px;border:1px solid #1F4E78;text-align:right;'>Fark</th>"
            "<th style='padding:8px;border:1px solid #1F4E78;text-align:left;'>Açıklama</th>"
            "</tr></thead>"
            f"<tbody>{''.join(tr_rows)}</tbody>"
            "</table>"
        )

    warnings_html = ""
    if result["warnings"]:
        items = "".join(f"<li>{html.escape(w)}</li>" for w in result["warnings"])
        warnings_html = (
            "<div style='margin-top:14px;padding:10px;background:#FFF2CC;border-left:4px solid #BF9000;font-size:12px;'>"
            f"<strong>Teknik Uyarılar:</strong><ul style='margin:6px 0 0 18px;padding:0;'>{items}</ul></div>"
        )

    return f"""
    <html>
    <body style="font-family:Calibri,Arial,sans-serif;font-size:14px;color:#222;">
        <p>Merhaba,</p>
        <p>{intro_text}</p>

        <table style="border-collapse:collapse;font-size:13px;margin:12px 0;">
            <tr>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;background:#f4f6f9;"><strong>Genel Durum</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;background:{status_bg};color:{status_color};"><strong>{html.escape(str(s['Genel Durum']))}</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;background:#f4f6f9;"><strong>Kontrol Tarihi</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;">{html.escape(str(s['Kontrol Tarihi']))}</td>
            </tr>
            <tr>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;background:#f4f6f9;"><strong>Toplam Kontrol Edilen</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;">{s['Toplam Kontrol Edilen Alan']}</td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;background:#f4f6f9;"><strong>Birebir / Marj Dahili Eşleşen</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;">{s['Birebir Eşleşen']} / {s['Marj Dahilinde Eşleşen']}</td>
            </tr>
            <tr>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;background:#f4f6f9;"><strong>Eşleşmeyen Alan Sayısı</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;color:{status_color};"><strong>{s['Eşleşmeyen Alan Sayısı']}</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;background:#f4f6f9;"><strong>KMK Sunumu'nda Olmayan</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;">{s['KMKSunumu\'nda Karşılığı Olmayan']}</td>
            </tr>
            <tr>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;background:#f4f6f9;"><strong>Yeni Protokol Durumu</strong></td>
                <td style="padding:6px 12px;border:1px solid #d9d9d9;" colspan="3"><strong>{html.escape(str(s.get('Yeni Protokol Durumu', '-')))}</strong> ({html.escape(str(s.get('SharePoint Güncelleme', '-')))})</td>
            </tr>
        </table>

        {mismatch_table_html}
        {warnings_html}

        <p style="margin-top:16px;font-size:13px;color:#444;">
            Tüm alanların detaylı karşılaştırması, teslimat satır farkları ve KMK Sunumu'nda karşılığı bulunmayan
            ProtokolPDF alanları ekteki Excel dosyasında yer almaktadır.
        </p>
        <p style="font-size:12px;color:#777;">Bu e-posta Jenkins otomatik kontrol süreci tarafından gönderilmiştir.</p>
    </body>
    </html>
    """


def send_email_report(
    subject: str,
    html_body: str,
    attachment_path: Optional[str],
    mail_to: str,
    mail_from: str = DEFAULT_MAIL_FROM,
    mail_cc: str = DEFAULT_MAIL_CC,
    mail_bcc: str = DEFAULT_MAIL_BCC,
    smtp_host: str = DEFAULT_SMTP_HOST,
    smtp_port: int = DEFAULT_SMTP_PORT,
    smtp_user: str = DEFAULT_SMTP_USER,
    smtp_password: str = DEFAULT_SMTP_PASSWORD,
    use_tls: bool = DEFAULT_SMTP_USE_TLS,
) -> None:
    """HTML gövdeli ve Excel ekli e-postayı SMTP üzerinden gönderir."""
    to_list = [a.strip() for a in mail_to.split(",") if a.strip()]
    cc_list = [a.strip() for a in mail_cc.split(",") if a.strip()]
    bcc_list = [a.strip() for a in mail_bcc.split(",") if a.strip()]
    all_recipients = to_list + cc_list + bcc_list

    if not all_recipients:
        raise ValueError("E-posta gönderimi için en az bir alıcı (--mail-to veya MAIL_TO) belirtilmelidir.")

    msg = MIMEMultipart()
    msg["Subject"] = subject
    msg["From"] = mail_from
    msg["To"] = ", ".join(to_list)
    if cc_list:
        msg["Cc"] = ", ".join(cc_list)

    msg.attach(MIMEText(html_body, "html", "utf-8"))

    if attachment_path and Path(attachment_path).exists():
        with open(attachment_path, "rb") as f:
            basename = Path(attachment_path).name
            part = MIMEApplication(f.read(), Name=basename)
        part["Content-Disposition"] = f'attachment; filename="{basename}"'
        msg.attach(part)

    logger.info("SMTP bağlantısı kuruluyor: %s:%s -> Alıcılar: %s", smtp_host, smtp_port, to_list)
    with smtplib.SMTP(host=smtp_host, port=smtp_port, timeout=60) as server:
        if use_tls:
            server.starttls()
        if smtp_user and smtp_user != "**":
            server.login(smtp_user, smtp_password)
        server.sendmail(mail_from, all_recipients, msg.as_string())
    logger.info("E-posta başarıyla gönderildi.")


# ---------------------------------------------------------------------------
# Hedef Protokolleri Çözümleme ve Ana Akış
# ---------------------------------------------------------------------------
def resolve_target_protocols(
    raw_data: Dict[str, pd.DataFrame],
    protokol_arg: Optional[str],
    proje_arg: Optional[str],
    target_durum: str = TARGET_PROTOKOL_DURUM,
) -> List[Tuple[str, str, Any]]:
    """
    Baştaki kural gereği Protokol Listesi tablosunda yalnızca
    Durum == '34 - [PYS] - PDF çıktısı alındı.' (veya --durum) olan kayıtları
    filtreler ve (Protokol, Proje Kodu, SharePoint ID) bazında hedef listeyi döndürür.

    Not: raw_data['Protokol Listesi'] değiştirilmez; böylece T06 (Bir Önceki
    Protokol) ve KMKSunumu geçmiş onaylı protokol eşleştirmeleri bozulmaz.
    """
    p_df = ensure_columns(
        raw_data["Protokol Listesi"],
        ["ID", "Protokol", "Proje Kodu", "Durum", "Onay Tarihi"],
    )
    p_df["_durum"] = p_df["Durum"].apply(to_clean_str)
    p_df["_pk"] = p_df["Proje Kodu"].apply(to_clean_str)
    p_df["_pr"] = p_df["Protokol"].apply(to_clean_str)

    hedef_durum_clean = to_clean_str(target_durum)
    eligible_df = p_df[p_df["_durum"] == hedef_durum_clean].copy()
    logger.info(
        "Protokol Listesi -> Durum == '%s' filtresi sonucu %d kayıt bulundu (toplam %d kayıt içinden).",
        hedef_durum_clean, len(eligible_df), len(p_df),
    )

    if eligible_df.empty:
        return []

    filtered_df = eligible_df

    if protokol_arg:
        req_protokoller = [to_clean_str(p) for p in protokol_arg.split(",") if p.strip()]
        for pr in req_protokoller:
            if not (eligible_df["_pr"] == pr).any():
                actual = p_df[p_df["_pr"] == pr]["_durum"].tolist()
                if actual:
                    logger.warning(
                        "Protokol '%s' atlandı: Durumu '%s' (beklenen: '%s').",
                        pr, actual[0], hedef_durum_clean,
                    )
                else:
                    logger.warning("Protokol '%s' Protokol Listesi'nde bulunamadı.", pr)
        filtered_df = filtered_df[filtered_df["_pr"].isin(req_protokoller)]

    if proje_arg:
        req_projeler = [to_clean_str(pk) for pk in proje_arg.split(",") if pk.strip()]
        for pk in req_projeler:
            if not (eligible_df["_pk"] == pk).any():
                logger.warning(
                    "Proje Kodu '%s' için Durum == '%s' olan protokol bulunamadı.",
                    pk, hedef_durum_clean,
                )
        filtered_df = filtered_df[filtered_df["_pk"].isin(req_projeler)]

    targets: List[Tuple[str, str, Any]] = []
    seen = set()
    for _, row in filtered_df.iterrows():
        pr = row["_pr"]
        pk = row["_pk"]
        item_id = row["ID"]
        if not pr or (pr, pk) in seen:
            continue
        try:
            parse_protokol_id(pr)
        except ValueError as exc:
            logger.warning("Desteklenmeyen protokol formatı atlandı: %s", exc)
            continue
        seen.add((pr, pk))
        targets.append((pr, pk, item_id))

    return targets


def print_console_summary(result: Dict[str, Any]) -> None:
    """Jenkins konsol çıktısı için okunabilir özet basar."""
    s = result["summary"]
    print("=" * 80)
    print(f"PROTOKOL : {s['Protokol Kodu']} | PROJE: {s['Proje Kodu']} - {s['Proje Adı']}")
    print(f"SÜREÇ    : {s['Protokol Durumu']}  -->  {s.get('Yeni Protokol Durumu', '-')} ({s.get('SharePoint Güncelleme', '-')})")
    print(f"DURUM    : {s['Genel Durum']} (Marj: {s['Sayısal Marj (Tolerans)']})")
    print(
        f"ÖZET     : Toplam={s['Toplam Kontrol Edilen Alan']}, "
        f"Eşleşen={s['Birebir Eşleşen']}, Marj Dahili={s['Marj Dahilinde Eşleşen']}, "
        f"Eşleşmeyen={s['Eşleşmeyen Alan Sayısı']}, "
        f"KMK'da Olmayan={s['KMKSunumu\'nda Karşılığı Olmayan']}"
    )
    if not result["df_mismatches"].empty:
        print("-" * 80)
        print("EŞLEŞMEYEN ALANLAR:")
        for _, r in result["df_mismatches"].iterrows():
            print(
                f"  [{r['Tablo']}] {r['ProtokolPDF Alanı']} -> "
                f"PDF: '{r['ProtokolPDF Değeri']}' | KMK: '{r['KMKSunumu Değeri']}' "
                f"(Fark: {r['Fark (PDF - KMK)']})"
            )
    print("=" * 80)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="ProtokolPDF ve KMKSunumu alan/rakam karşılaştırma ve e-posta bildirim aracı"
    )
    parser.add_argument(
        "--durum",
        default=TARGET_PROTOKOL_DURUM,
        help=f"Protokol Listesi başlangıç Durum filtresi (varsayılan: '{TARGET_PROTOKOL_DURUM}')",
    )
    parser.add_argument(
        "--durum-basarili",
        default=SUCCESS_PROTOKOL_DURUM,
        help=f"Uyumsuzluk yoksa atanacak Durum (varsayılan: '{SUCCESS_PROTOKOL_DURUM}')",
    )
    parser.add_argument(
        "--durum-hatali",
        default=MISMATCH_PROTOKOL_DURUM,
        help=f"Uyumsuzluk varsa atanacak Durum (varsayılan: '{MISMATCH_PROTOKOL_DURUM}')",
    )
    parser.add_argument("--no-sp-update", action="store_true", help="SharePoint 'Protokol Listesi' Durum alanını güncellemez (test/dry-run için)")
    parser.add_argument("--protokol", help="Opsiyonel: Sadece belirtilen protokol kod(lar)ını kontrol eder (virgülle ayrılmış)")
    parser.add_argument("--proje", help="Opsiyonel: Sadece belirtilen proje kod(lar)ını kontrol eder (virgülle ayrılmış)")
    parser.add_argument("--tolerance", type=float, default=DEFAULT_TOLERANCE, help="Sayısal karşılaştırma marjı (varsayılan: 1.0)")
    parser.add_argument("--multiplier", type=float, default=DEFAULT_BUDGET_MULTIPLIER, help="KMK ham efor çarpanı (varsayılan: 1.13)")
    parser.add_argument("--source", choices=["sharepoint", "pickle"], default="sharepoint", help="Veri kaynağı")
    parser.add_argument("--pickle-dir", default=".", help="--source pickle seçilirse pickle klasörü")
    parser.add_argument("--output-dir", default="raporlar", help="Excel/HTML raporların kaydedileceği klasör")
    parser.add_argument("--sp-url", default=DEFAULT_SP_SITE_URL, help="SharePoint site URL")
    parser.add_argument("--sp-user", default=DEFAULT_SP_USER, help="SharePoint kullanıcı adı")
    parser.add_argument("--sp-password", default=DEFAULT_SP_PASSWORD, help="SharePoint şifresi")
    parser.add_argument("--mail-to", default=DEFAULT_MAIL_TO, help="Alıcı e-posta adres(ler)i (virgülle ayrılmış)")
    parser.add_argument("--mail-cc", default=DEFAULT_MAIL_CC, help="CC e-posta adres(ler)i")
    parser.add_argument("--mail-bcc", default=DEFAULT_MAIL_BCC, help="BCC e-posta adres(ler)i")
    parser.add_argument("--mail-from", default=DEFAULT_MAIL_FROM, help="Gönderici e-posta adresi")
    parser.add_argument("--no-mail", action="store_true", help="E-posta göndermeden yalnızca rapor üretir")
    parser.add_argument("--send-mail-on-match", action="store_true", help="Eşleşmeyen alan olmasa da bilgilendirme maili gönderir")
    parser.add_argument("--no-fail-on-mismatch", action="store_true", help="Uyuşmazlık olsa bile Jenkins çıkış kodunu 0 döndürür")
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    # 1) Önce yalnızca Protokol Listesi çekilir ve Durum == "34 - [PYS] - PDF çıktısı alındı."
    #    kayıtları kontrol edilir; eşleşen kayıt yoksa diğer büyük listeler boşuna çekilmez.
    if args.source == "sharepoint":
        sp_site = connect_sharepoint(args.sp_url, args.sp_user, args.sp_password)
        raw_data = fetch_sharepoint_lists(sp_site, list_names=["Protokol Listesi"])
    else:
        sp_site = None
        raw_data = load_pickle_data(args.pickle_dir)

    targets = resolve_target_protocols(
        raw_data=raw_data,
        protokol_arg=args.protokol,
        proje_arg=args.proje,
        target_durum=args.durum,
    )
    if not targets:
        logger.info(
            "Durum == '%s' kriterine uyan kontrol edilecek protokol/proje bulunamadı. İşlem sonlandırılıyor.",
            args.durum,
        )
        return 0

    # 2) Kontrol edilecek kayıt bulunduğuna göre kalan SharePoint listelerini tek seferde çek
    if args.source == "sharepoint":
        remaining_lists = [
            name for name in get_required_sharepoint_fields().keys()
            if name != "Protokol Listesi"
        ]
        raw_data.update(fetch_sharepoint_lists(sp_site, list_names=remaining_lists))

    logger.info("Kontrol edilecek %d protokol/proje işleniyor.", len(targets))

    any_mismatch = False
    any_error = False
    for protokol, proje_kodu, item_id in targets:
        logger.info("İşleniyor -> Protokol: %s | Proje Kodu: %s | ID: %s", protokol, proje_kodu, item_id)
        try:
            result = compare_protocol(
                raw_data=raw_data,
                protokol=protokol,
                tolerance=args.tolerance,
                budget_multiplier=args.multiplier,
            )

            mismatch_cnt = result["summary"]["Eşleşmeyen Alan Sayısı"]
            if mismatch_cnt > 0:
                any_mismatch = True
                yeni_durum = args.durum_hatali
            else:
                yeni_durum = args.durum_basarili

            result["summary"]["Yeni Protokol Durumu"] = yeni_durum

            # 3) SharePoint 'Protokol Listesi' Durum alanını güncelle
            if args.source == "sharepoint" and not args.no_sp_update:
                try:
                    update_protokol_durum(
                        sp_site=sp_site,
                        item_id=item_id,
                        protokol=protokol,
                        yeni_durum=yeni_durum,
                    )
                    result["summary"]["SharePoint Güncelleme"] = "Güncellendi"
                except Exception as sp_exc:
                    any_error = True
                    err_msg = f"SharePoint Durum güncellemesi başarısız (ID={item_id}): {sp_exc}"
                    logger.exception(err_msg)
                    result["warnings"].append(err_msg)
                    result["summary"]["SharePoint Güncelleme"] = f"HATA: {sp_exc}"
            else:
                result["summary"]["SharePoint Güncelleme"] = "Atlandı (test/dry-run)"

            print_console_summary(result)

            excel_path = create_excel_report(result, args.output_dir)
            html_body = build_email_html(result)

            # HTML önizleme dosyasını da Jenkins artifact olarak kaydet
            html_path = str(Path(excel_path).with_suffix(".html"))
            Path(html_path).write_text(html_body, encoding="utf-8")
            logger.info("HTML rapor kaydedildi: %s", html_path)

            should_send_mail = (not args.no_mail) and (mismatch_cnt > 0 or args.send_mail_on_match)
            if should_send_mail:
                durum_etiket = "UYUŞMAZLIK" if mismatch_cnt > 0 else "UYUMLU"
                subject = (
                    f"[{durum_etiket}] ProtokolPDF - KMK Sunumu Karşılaştırma | "
                    f"{result['summary']['Protokol Kodu']} ({result['summary']['Proje Kodu']})"
                )
                send_email_report(
                    subject=subject,
                    html_body=html_body,
                    attachment_path=excel_path,
                    mail_to=args.mail_to,
                    mail_from=args.mail_from,
                    mail_cc=args.mail_cc,
                    mail_bcc=args.mail_bcc,
                )
        except Exception as exc:
            # Teknik bir istisna oluşursa SharePoint Durum alanı değiştirilmez (bir sonraki çalışmada tekrar denenir)
            any_error = True
            logger.exception("Protokol '%s' (Proje '%s') işlenirken hata oluştu: %s", protokol, proje_kodu, exc)

    if any_error:
        logger.error("Bir veya daha fazla protokol işlenirken hata oluştu (exit code 2).")
        return 2

    if any_mismatch and not args.no_fail_on_mismatch:
        logger.warning("En az bir protokolde uyuşmazlık tespit edildi (exit code 1).")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
