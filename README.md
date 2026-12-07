<p align="center"><img src="assets/icon.png" width="96" alt="Hey Tank"></p>

# Hey Tank

Sesinle Windows bilgisayarını yöneten Türkçe sesli asistan.

"Hey Tank" de, Tank seni dinlesin. Uygulama ve oyun açsın, müziği ve sesi ayarlasın, dosya bulsun, sorularını yanıtlasın, seninle sohbet etsin.

Ücretsizdir. Kurulum gerektirmez (taşınabilir). Türkler için yapıldı.

## Neler yapabilir?

| Örnek cümle | Ne olur? |
|---|---|
| "Hey Tank, nasılsın?" | Seninle sohbet eder |
| "YouTube'da sakin bir müzik aç" | İlk sonucu açıp oynatır |
| "Spotify'ı aç" / "Discord'u aç" | Uygulamayı açar |
| "Counter-Strike 2'yi başlat" | Steam ve Epic oyunlarını bulup başlatır |
| "Sesi yüzde 30 yap" | Bilgisayar sesini ayarlar |
| "Spotify'ın sesini kıs" | Sadece o uygulamanın sesini ayarlar |
| "Masaüstünde rapor adlı dosyayı bul" | Dosya ve klasör arar, açar |
| "Ekranda ne yazıyor?" / "Şu an ne yapıyorum?" | Ekranına ve açık pencereye bakıp anlatır |
| "Ekranımı izle" | Ekranını canlı görür, ne yaptığını takip eder (istediğinde kapanır) |
| "Ekranda Gönder düğmesine tıkla" | Ekranı görüp tarif ettiğin yere tıklar, kaydırır ya da yazar |
| "Yapılacaklara süt ekle" | Yapılacaklar listesine ekler |
| "Bunu kaydet: çalışma modu" | Yeni bir kısayol oluşturur |
| "Hava nasıl?" | Hava durumunu söyler |
| "RAM ne kadar dolu?" | Sistem bilgisini söyler |
| "20 dakika sonra bana su içmeyi hatırlat" | Hatırlatıcı kurar, zamanı gelince alarm çalıp sesli söyler |
| "Benim adım Ali, bunu hatırla" | Hafızaya kaydeder |

Bunların dışında Kısayollar sayfasından kendi işlerini tanımlayabilirsin: bir oyun, bir program, rastgele açılan siteler ya da bir uygulamanın tuş kısayolu.

## Kurulum

1. **Sürümler** sayfasından `HeyTank-portable.zip` dosyasını indir.
2. Zip'i bir klasöre çıkar (örneğin Masaüstü). Bir klasör içinde çalışır, kurulum yoktur.
3. `HeyTank.exe` dosyasını çalıştır.
4. Windows uyarı gösterirse **Daha fazla bilgi**, sonra **Yine de çalıştır** düğmesine bas.
5. Açılan kurulum ekranı ücretsiz anahtarı almana yardım eder.

Gereksinimler: Windows 10 veya 11, mikrofon, internet. Pencere için Microsoft Edge WebView2 gerekir (Windows 11'de hazır gelir, yoksa uygulama Edge penceresinde açılır).

## Ücretsiz Gemini API anahtarı

Tank, Google'ın Gemini API'sini kullanır. Bunun için kendi anahtarına ihtiyacın var:

1. Kurulum ekranındaki **Anahtar sayfasını aç** düğmesine bas (ya da `aistudio.google.com/api-keys` adresine git).
2. Google hesabınla giriş yap.
3. **API anahtarı oluştur** düğmesine bas ve anahtarı kopyala.
4. Anahtarı kurulum ekranına yapıştır, **Kaydet ve bağlantıyı dene** düğmesine bas.

Ücretsiz kullanımın sınırlarını Google belirler ve zamanla değişebilir.

## Kullanım

Üç dinleme modu vardır, ana sayfadan değiştirebilirsin:

- **Hey Tank:** "Hey Tank" dediğinde dinlemeye başlar.
- **Sürekli:** Tank hep açıktır, adını duyunca cevap verir.
- **Dokun:** Daireye dokun ya da `Ctrl+Alt+T` tuşlarına bas.

Pencereyi kapatınca Tank sistem tepsisinde çalışmaya devam eder. Tamamen kapatmak için sol menüdeki **Çıkış** düğmesini ya da tepsi simgesini kullan.

Ayarlar **Basit** ve **Gelişmiş** olarak ikiye ayrılır. Basit ayarlar yeterlidir. Vurgu rengini (mavi, yeşil, sarı, mor) Ayarlar'dan seçebilirsin.

Bir şey çalışmıyorsa sol menüdeki **Sistem testi** sayfasını çalıştır. Mikrofon, hoparlör, internet ve model bağlantısını kontrol eder. Sonucu kopyalayıp bir sorun bildirirken ekleyebilirsin.

## Ekran kontrolü

Tank ekranına bakıp tarif ettiğin yere tıklayabilir ("sağ üstteki kapat düğmesine tıkla"), kaydırabilir ve seçili alana yazabilir. Riskli işlerde (sil, gönder, öde, kapat gibi) önce sana sorar. Bunu Ayarlar, Ekran ve kontrol bölümünden değiştirebilirsin: sadece riskli işlerde sor, her tıklamada sor ya da hiç sorma. İstemezsen Araçlar sayfasından ekran kontrolü araçlarını kapat.

## Diğer özellikler

- **Yapılacaklar:** Hafıza sayfasında. Tank'a söyleyerek de ekleyebilirsin.
- **Oyun modu:** Tam ekran oyun açıkken "Hey Tank" dinlemesini duraklatır (Ayarlar, Dinleme).
- **Yedekleme:** Ayarlar, Gelişmiş, Bakım bölümünden ayarlarını, kısayollarını, hafızanı ve notlarını tek dosyaya yedekle. API anahtarı yedeğe girmez.
- **Vurgu rengi:** Yeşil, beyaz, mavi ya da sarı.

## Eklenti yazma

Tank'a kendi araçlarını ekleyebilirsin. `data/plugins` klasörüne bir `.py` dosyası koy (örnek: `docs/eklenti-ornegi.py`), Araçlar sayfasında **Eklentileri yenile** düğmesine bas.

Dosyada `TOOLS` adlı bir liste olmalı. Her araç şu alanlara sahiptir:

- `name`: küçük harf, rakam ve alt çizgi, en az 3 karakter
- `label` ve `desc`: ekranda görünen ad ve Tank'a anlatılan açıklama
- `params`: parametreler (`type` ve `description` ile)
- `req`: zorunlu parametre adları
- `fn`: `fn(core, args)` biçiminde, `{"ok": True/False, "message": "..."}` içeren bir sözlük döndüren fonksiyon
- `danger`: `True` yaparsan araç her seferinde onay ister

Eklentiler bilgisayarında tam yetkiyle çalışır. Sadece güvendiğin dosyaları koy.

## Sık sorunlar

**Hey Tank yanlışlıkla uyanıyor:** Ayarlar, Gelişmiş, Dinleme bölümünden hassasiyeti "Sıkı" yap ya da "Dokun" modunu kullan.

**Bağlanamıyor:** Sistem testini çalıştır. Anahtarını ve internetini kontrol et. Ayarlar, Gelişmiş, Gemini bölümündeki **Modelleri test et** düğmesi hangi modellerin çalıştığını gösterir.

**Kota hatası alıyorum:** Google bu anahtar için kota yok diyor demektir. Ücretsiz kotanın sınırları Google'a bağlıdır ve hesaba ya da bölgeye göre değişebilir. AI Studio'da canlı konuşmayı denemek faydalı olur, orada da çalışmıyorsa sorun Google tarafındadır.

**Arayüz açılmıyor:** İndirdiğin zip'e sağ tıkla, Özellikler'de **Engellemeyi kaldır** kutusunu işaretle ve zip'i yeniden çıkar.

**Discord'da mikrofon kapanmıyor:** Discord mikrofonu sadece tuş atamasıyla yönetilebilir. Discord'da Tuş Atamaları'ndan mikrofon eylemine `Ctrl+Shift+M` ata, sonra Hey Tank'te Kısayollar sayfasındaki "Discord mikrofon" kısayolunu aç.

**Spotify'da şarkı kendiliğinden çalmıyor:** Tank Spotify'da aramayı açar ama şarkıyı başlatamaz. YouTube'da ise ilk sonucu doğrudan oynatır.

## Gizlilik

- "Hey Tank" dinleyicisi bilgisayarında çevrimdışı çalışır.
- Konuşma, oturum açıkken Gemini API'ye gönderilir. Kullanım koşulları için Google'ın belgelerine bak: `ai.google.dev/gemini-api/terms`
- Ekran görüntüsü yalnızca ekranı sorduğunda ya da ekran izlemeyi açtığında gönderilir. Ekran izleme açıkken ana sayfada belirtilir ve oturum bitince kendiliğinden kapanır.
- API anahtarı bu bilgisayarda şifrelenerek saklanır.
- Ayarlar, kısayollar, hafıza ve hatırlatıcılar `data` klasöründedir. Klasörü paylaşırken `data` klasörünü verme.

## Güncelleme

Yeni sürümü indir, eski HeyTank klasörünün yerine çıkar ama `data` klasörünü yeni klasöre taşı. Ayarların ve hafızan korunur.

## Geliştiriciler için

Derleme GitHub Actions ile otomatik yapılır: **Actions** sekmesinden **Derleme** iş akışını çalıştır ya da `v*` biçiminde bir etiket gönder:

```
git tag v2.4.0
git push --tags
```

Yerelde çalıştırmak için:

```
pip install -r requirements.txt
python tools/fetch_models.py models
python main.py
```

Dosyalar:

```
main.py              uygulamanın tamamı: motor, araçlar, arayüz köprüsü
ui/index.html        arayüz
icon_draw.py         logo çizimi
docs/                eklenti örneği
tools/               model indirme ve simge üretme
assets/              logo dosyaları
.github/workflows/   otomatik derleme
```

## Lisans

MIT. Ayrıntılar `LICENSE` dosyasında. Uyandırma için Vosk modelleri, arayüz için pywebview ve diğer açık kaynak kütüphaneler kullanılır; her birinin kendi lisansı geçerlidir.
