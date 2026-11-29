# 12 Şubat Kurtuluş Bayramı, yıllar içinde — Google Flow, 9:16, vlog kamera dili

Aynı yolcu (karakter sayfası + portre) 12 Şubat Kurtuluş (Çete) Bayramı'na üç farklı yılda gidiyor. Her geçiş beyaz ışıkla. Kamera dili `90lar/senaryo-vlog.md` ile aynı: görüntü onun VHS/el kamerasının kaydı, kamera kadrajda görünmez.

**Kıyafet (Şubat, soğuk):** karakter sayfasındaki krem desenli gömlek + kot + beyaz ayakkabı aynı; üstüne **kahverengi deri ceket**. Yüz ve saç birebir aynı.
**Yöntem:** A kare (Nano Banana, x4, 0 kredi) → B1 Omni 1.2 Flash Kareler 4 sn (ilk kare = beyaz, son kare = A) → B2 Uzat 4 sn (replik). Klip başına 24 kredi, toplam 72.
**Hesap:** B01 → H3 (kalan 32), B02–B03 → H2 (kalan 80).

| Klip | Yıl / yer | Referans | Mod | Replik |
|---|---|---|---|---|
| B01 | 12 Şubat 1980 · Trabzon Caddesi, Belli Oteli önü (Kıbrıs Meydanı) | `14-kibris-meydani-12-subat-1980` | SELFIE, kalabalığın önünde; arkada bayraklı yürüyüş, caddeyi boydan boya geçen büyük pankart, yanda inşaat halindeki Emek Apartmanı | "Ede'ler, on iki Şubat seksen! Maraş'ın kurtuluşunu kutluyolar." |
| B02 | 12 Şubat 1987-88 · Kıbrıs Meydanı | `24-kibris-meydani-12-subat-1987-88` | ÇEVİR: kamera kalabalığın üstünden kırmızı bayraklara ve arkadaki kale tepesine, sonra selfie | "Seksen sekiz... Kale aynı, coşku aynı gardaşlar!" |
| B03 | 12 Şubat 2003 · Trabzon Caddesi | `22-trabzon-caddesi-12-subat-2003` | SELFIE, yüksek bir balkondan; aşağıda kalabalık ve geçen askeri araçlar, arkada karlı dağlar; sonda beyaz ışık | "İki bin üç! Bütün Maraş sokakta... Nice bayramlara ede'ler!" |

Not: Gerçek fotoğraflardaki yazılar (pankart, tabelalar) okunur istenmiyor; pankart var ama yazısı bulanık. Askeri araçlar uzakta ve küçük.

## Üretim kaydı (2026-11-29)

| Klip | Hesap | Kare | Video | Kredi | Sonuç |
|---|---|---|---|---|---|
| B01 1980 | H3 (dortnaladam) | x4, 2. varyasyon (pankart, Atatürk portresi, bayraklar) | beyaz→kare 4 sn + Uzat 4 sn (replik) | 24 (H3: 392/400) | Beyazdan açılış, omzunun üstünden korteje bakıyor, kameraya konuşuyor |
| B02 1988 | H2 (musakmkz00) | x4, 1. varyasyon (kalabalık, bayraklar, kale tepesi) | beyaz→kare 4 sn + Uzat 4 sn (replik, sonda kamerayı kalabalığa/kaleye çeviriyor) | 24 (H2: 144/200) | Çevirme hareketi doğal |
| B03 2003 | H2 | x4, balkon varyasyonu (renkli yüksek bina, tören alanı) | beyaz→kare 4 sn + Uzat 4 sn (replik, el sallama, beyaz ışık) | 24 (H2: 168/200) | Sonda tam beyaz |

Klipler: `~/Maras90lar/12subat/klipler/B01-1980.mp4`, `B02-1988.mp4`, `B03-2003.mp4` (8,04 sn, 720x1280, sesli).
Birleşik: `~/Maras90lar/12subat/12subat_bayrami_v1.mp4` (24,3 sn): her klibe üstte "KAHRAMANMARAŞ / 12 ŞUBAT yıl" yazısı (1,2–4,4 sn), ses −16 LUFS'e eşitlendi. Konuşma ve dudak uyumu dinlenmedi.

## VHS denemesi — ntsc-rs (2026-11-29)

ntsc-rs v0.9.7 (resmî sürüm, `~/Maras90lar/araclar/ntsc-rs/`), komut satırı aracı, varsayılan ayarlar. Her klip önce 480 satıra indirilip efektlendi (`ntsc-rs-cli -i klip -o vhs/klip --scale 480`), sonra 720x1280'e büyütüldü; yazılar efektten **sonra** eklendi (efekt önce uygulanınca yazılar da bozuluyordu).
Çıktı: `~/Maras90lar/12subat/12subat_bayrami_v1_vhs.mp4` (24,3 sn). Karşılaştırma: `~/Maras90lar/12subat/karsilastirma_vhs.png`. Klip başına işlem süresi birkaç saniye, kredi yok.

**Karar:** Kullanıcı VHS (ntsc-rs) görünümünü beğenmedi; videolar orijinal (efektsiz) hâliyle kalacak. Asıl sürüm: `12subat_bayrami_v1.mp4`.

## Düzeltme — karakterin boyu, B02 (2026-11-29)

- B02 (1988) karesinde karakter kalabalığın üstünden dev gibi yükseliyordu (referans fotoğraf yüksekten çekilmiş). Yeni kare: meydana bakan birinci kat balkonu, korkuluk belinde, aşağıda bayraklı kalabalık, arkada kale tepesi (H3, 0 kredi).
- Video: B02-a beyaz→kare 4 sn (sessiz) + B02-b kareden 4 sn replik "Seksen sekiz! Coşku aynı ede'ler!" (2,8 sn'de bitiyor), sonra kamerayı kalabalığa çeviriyor. 24 kredi (H3: 500/512).
- Yeni birleşik: `~/Maras90lar/12subat/12subat_bayrami_v2.mp4` (24,3 sn). Üç replik tam.
