# Maraş 1970'ler–80'ler — Google Flow, 9:16, vlog kamera dili

Yolcu (karakter sayfası + portre) yaz aylarında 1976'dan 1983'e Maraş merkezini geziyor. Kamera dili `90lar/senaryo-vlog.md` ile aynı (görüntü onun el kamerasının kaydı, kamera kadrajda görünmez). Kıyafet: karakter sayfasındaki krem desenli gömlek + kot + beyaz ayakkabı (yaz, ceket yok). Sonradan efekt yok (kullanıcı VHS'i beğenmedi); dönem hissi prompt'ta.

**Yöntem:** A kare (Nano Banana, x4, 0 kredi) → B1 Omni 1.2 Flash Kareler 4 sn → B2 Uzat 4 sn (replik). Klip başına 24 kredi, toplam 96. **Hesap:** H1 (46musaozay, sınır 200).
C01 beyazdan açılır, C04 beyaz ışıkla biter; aradakiler düz kesme.

| Klip | Yıl / yer | Referans | Mod | Replik |
|---|---|---|---|---|
| C01 | 1976 · Ulu Cami ile Kıbrıs Meydanı arası | `20-ulu-cami-kibris-meydani-arasi-1976` | SELFIE, yürüyerek; arkada ağaçlı cadde, yaya üst geçidi, bej-kırmızı otobüs, yeşil kale tepesi, minare, Ahır Dağı | "Ede'ler, yetmiş altı! Kale tepesi yemyeşil..." |
| C02 | 1982 · Kıbrıs Meydanı | `18-kibris-meydani-panorama-1982` | SELFIE → ÇEVİR: durakta, sonra kamerayı yanaşan kırmızı-beyaz belediye otobüsüne çevirir | "Seksen iki, Kıbrıs Meydanı... Otobüs geliyo, binelim mi?" |
| C03 | 1983 · Öz Kahramanmaraş otobüsü, okul gezisi | `15-oz-kahramanmaras-otobusu-1983` | SELFIE, otobüsün önünde, yanında gezi kafilesi | "Seksen üç, okul gezisi gardaşlar... Herkes hazır!" |
| C04 | 1983 · Kale dibi, Acar Hamamı yokuşu, Şan Sineması önü | `23-kale-dibi-acar-hamam-san-sinemasi-1983` | SELFIE, yokuşta yürüyerek; yanda yüksek taş kale duvarı, park etmiş Murat 124 ve otobüs; sonda beyaz ışık | "Kale dibi, Şan Sineması'nın önü... Galan bu kadar ede'ler!" |

## Üretim kaydı (2026-11-29)

- H1 (46musaozay) projesi "Kas 29 - 15:32" açıldı; karakter, portre, beyaz kare ve 4 mekân fotoğrafı yüklendi.
- 4 kare (x4, 0 kredi) iyi çıktı. Seçilen: C01 3. var. (kale tepesi + minare), C02 1. var. (kırmızı-beyaz otobüs), C03 "Man grinning in front of..." (otobüs + kafile), C04 2. var. (kale duvarı + Murat 124).
- 4 × 4 sn video (Omni 1.2 Flash, 48 kredi) üretildi ve indirildi: `~/Maras90lar/70ler80ler/klipler/C0x-yıl-a.mp4`. Görüntü iyi; yüz/kıyafet tutarlı.
- **Sorun:** H1 ücretsiz plan — editörde "Uzat" kapalı ("Yükselt" istiyor) ve 48 krediden sonra "yeterli krediniz yok" uyarısı. Yükselt'e tıklanmadı. Replikli ikinci 4 sn'ler üretilemedi. Her klibin son karesi çıkarıldı (`C0x-yıl-son.jpg`); ikinci yarılar başka hesapta bu karelerden Kareler moduyla üretilebilir (12'şer kredi).
- Kullanıcı H2 (musakmkz00) sınırını 200 → 216'ya çıkardı. H2 projesine 4 son kare yüklendi; her biri Kareler modunda ilk kare olarak kullanılıp replikli ikinci 4 sn üretildi (4 × 12 = 48 kredi, H2: 216/216). İndirildi: `C0x-yıl-b.mp4`.
- Birleşik: `~/Maras90lar/70ler80ler/maras_70ler80ler_v1.mp4` (32,4 sn). Her klip a+b (b'nin tekrar eden ilk karesi kırpıldı), üstte yer + yıl yazısı (KAHRAMANMARAŞ 1976 / KIBRIS MEYDANI 1982 / OKUL GEZİSİ 1983 / KALE DİBİ 1983), ses −16 LUFS. Efekt yok. Konuşma/dudak uyumu dinlenmedi.
- Kredi durumu: H1 bitti (ücretsiz plan), H2 216/216 doldu, H3 392/400 (8 kaldı).

## Düzeltme — kesik konuşmalar (2026-11-29)

- Kullanıcı konuşmaların yarıda kesildiğini fark etti. Whisper (medium) dökümü: C01-b "kaynayıyo" sığmamış (ses 4,00 sn'de kesiliyor), C02-b "Otobüs geliyo, binelim mi?" hiç söylenmemiş, C04-b "Galan bu kadar ede'ler" sığmamış; C03-b tam. Kurguda kesme yok (yalnızca b'nin tekrar eden ilk karesi, 0,04 sn). Sebep: repliklerin 4 sn'lik parçaya fazla uzun olması.
- Kullanıcı H3 (dortnaladam) sınırını 400 → 440'a çıkardı. H3 projesine C01/C02/C04 son kareleri yüklendi; kısaltılmış repliklerle, "cümleyi ilk 2–2,5 sn'de bitirir" talimatıyla yeniden üretildi (3 × 12 = 36 kredi, H3: 428/440):
  - C01-b2: "Yetmiş altı ede'ler, çarşı kaynayıyo!" → söz 2,70 sn'de bitiyor
  - C02-b2: "Seksen iki! Otobüs geliyo, binelim mi?" → 2,46 sn'de bitiyor, sonra kamera otobüse dönüyor
  - C04-b2: "Galan bu kadar ede'ler!" → 1,84 sn'de bitiyor, el sallıyor, beyaz ışık
- Yeni birleşik: `~/Maras90lar/70ler80ler/maras_70ler80ler_v2.mp4` (32,4 sn), aynı yazılar ve ses ayarı. Tam dökümde dört replik de eksiksiz. Not: model "gardaşlar"ı (C03) "kardeşler" diye söylüyor; ağız hafif.

## Düzeltme — karakterin boyu (2026-11-29)

- Kullanıcı: bazı sahnelerde karakter çevredeki insanlara göre çok uzun görünüyor. Sebep: C01 (1976) ve C02 (1982) referans fotoğrafları yüksekten (üst geçit / bina) çekilmiş; kare o yüksek bakışı koruyup karakteri sokak seviyesinde ön plana koymuştu.
- Çözüm: karakter bakışa uygun yüksek bir yere kondu. H3 sınırı 440 → 512 (kullanıcı onayı). Yeni kareler (Nano Banana x4, 0 kredi):
  - C01: yaya üst geçidinin üstünde, korkuluk belinde, aşağıda cadde, arkada kale tepesi + minare.
  - C02: Kıbrıs Meydanı'na bakan balkonda, sardunyalı korkuluk, aşağıda kırmızı-beyaz otobüsler.
- Videolar (Omni 1.2 Flash, 4 sn, 12'şer kredi): C01-a beyaz→kare (sessiz), C01-b kareden replik ("Yetmiş altı ede'ler, çarşı kaynayıyo!" 2,5 sn'de bitiyor); C02-a kareden replik + kamerayı otobüse çevirme ("Seksen iki! Otobüs geliyo, binelim mi?" 2,4 sn), C02-b C02-a'nın son karesinden meydan/otobüs. C02-b'nin son saniyesinde kamera kendine dönünce Flow farklı bir yüz üretti → C02-b 2,4 sn'de kesildi.
- Dosyalar: `~/Maras90lar/olcek-duzeltme/`. Yeni birleşik: `~/Maras90lar/70ler80ler/maras_70ler80ler_v3.mp4` (30,7 sn). Dört replik tam.

## Düzeltme — C01 üst geçit kaldırıldı (2026-11-29)

- Kullanıcı: 1976'da çarşıda öyle bir üst geçit yoktu; karakteri kaldırımda yürütmek yeterdi. Üst geçitli C01 iptal.
- Yeni kare (H3, Nano Banana x4, 0 kredi): ağaçlı caddenin taş kaldırımında, sokak seviyesinde, kamera göz hizasında, yanındaki yayalarla aynı boyda; arkada apartmanlar, bej-kırmızı otobüs, kale tepesi, minare, dağ. Prompt'ta "köprü/üst geçit/balkon ekleme" yasağı.
- Video: tek 4 sn klip (son 12 kredi, H3: 512/512), replik "Yetmiş altı ede'ler, çarşı kaynayıyo!" 2,7 sn'de bitiyor. Beyaz açılış kurguda (0,8 sn beyazdan açılma), yazı süresi 4 sn'ye uyduruldu.
- Yeni birleşik: `~/Maras90lar/70ler80ler/maras_70ler80ler_v4.mp4` (26,7 sn). Dört replik tam. Krediler bitti: H1 0, H2 216/216, H3 512/512.
