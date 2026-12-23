# mevzuat-gundemi

Muhasebe El Kitabı uygulamasının internetten okuduğu dosyalar.

| Dosya | İçerik | Kim günceller? |
|---|---|---|
| `mevzuat.json` | Mevzuat Gündemi kayıtları | Onaydan sonra elle |
| `takvim_gib.json` | GİB Vergi Takvimi'nin yedeği | Günde iki kez otomatik |
| `takvim.json` | GİB'in takvim adresi ve düzeltmeler (ör. SGK süre uzatımı) | Gerekince elle |

`takvim.json` içindeki düzeltme örneği:

```json
{"id": "sgk-isveren-2026-12", "sonGun": "2027-02-05", "not": "SGK süreyi uzattı."}
```

Kaynak: https://gib.gov.tr/vergi-takvimi
