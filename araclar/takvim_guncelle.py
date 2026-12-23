"""GİB Vergi Takvimi'ni okur ve takvim_gib.json dosyasına yazar.

Dosya yalnızca tarihler değişince yenilenir. GİB cevap vermezse veya cevap
eksik görünürse eldeki dosyaya dokunulmaz ve görev hata verir.
"""
import json
import pathlib
import sys
import time
import urllib.request
from datetime import date, datetime, timezone

KOK = pathlib.Path(__file__).resolve().parent.parent
HEDEF = KOK / "takvim_gib.json"
ALANLAR = ("id", "title", "description", "startdate", "stopdate",
           "priority", "taxType", "periodDescription", "subject")


def oku(ayar):
    istek = urllib.request.Request(
        ayar["adres"], data=ayar["sorgu"].encode("utf-8"), method="POST",
        headers={"Content-Type": "application/json",
                 "Accept": "application/json",
                 "User-Agent": "MuhasebeElKitabi-Takvim/1.0"})
    for deneme in range(3):
        try:
            with urllib.request.urlopen(istek, timeout=40) as cevap:
                return json.load(cevap)["resultContainer"]
        except Exception as hata:  # ağ hatası veya beklenmeyen cevap
            print(f"{deneme + 1}. deneme başarısız: {hata}")
            if deneme == 2:
                raise
            time.sleep(20)


def main():
    ayar = json.loads((KOK / "takvim.json").read_text(encoding="utf-8"))
    bugun = date.today()
    ilk = (date(bugun.year, bugun.month - 1, 1) if bugun.month > 1
           else date(bugun.year - 1, 12, 1)).isoformat()
    kayitlar = sorted(
        ({a: k.get(a) for a in ALANLAR} for k in oku(ayar)
         if (k.get("stopdate") or "") >= ilk),
        key=lambda k: (k["stopdate"], k["id"]))
    gelecek = sum(k["stopdate"][:10] >= bugun.isoformat() for k in kayitlar)
    if len(kayitlar) < 20 or gelecek < 3:
        sys.exit(f"Cevap eksik görünüyor: {len(kayitlar)} kayıt, "
                 f"{gelecek} ileri tarih. Dosya değiştirilmedi.")
    if HEDEF.exists():
        eski = json.loads(HEDEF.read_text(encoding="utf-8"))
        if eski["resultContainer"] == kayitlar:
            print(f"Değişiklik yok ({len(kayitlar)} kayıt).")
            return
    HEDEF.write_text(json.dumps(
        {"okunma": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
         "resultContainer": kayitlar}, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8")
    print(f"Yenilendi: {len(kayitlar)} kayıt, {gelecek} ileri tarih.")


main()
