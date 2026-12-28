# Lisansall API token maliyet örneği

API isteğinin tahmini metin token maliyetini USD ve TL olarak hesaplayan bir Python örneği. Fiyatları [yerel tarife tablosundan](tarifeler.csv) okur. Her satırda sağlayıcı bağlantısı ve tarifenin son kontrol tarihi bulunur. Fiyatlar geçmiş bir örnek kayıttır. Güncel hesap için sağlayıcının resmî tarifesini esas alın.

```bash
python3 api-maliyet-ornek.py gpt-5-mini --requests 100 --input 1000 --cached 200 --output 400 --rate 50
```

Örnek girdi 100 istek, istek başına toplam 1.000 girdi tokenı, bunun içinden 200 önbellekten okunan token ve 400 çıktı tokenıdır. 50 TL kuru örnek senaryoya aittir. Çıktıda hesaplanan USD ve TRY ile kaynak ve kontrol tarihi birlikte yazılır.

### Hesap

```text
USD = istek × ((girdi − önbellek) × girdi fiyatı
              + önbellek × okuma fiyatı
              + çıktı × çıktı fiyatı) / 1.000.000
TRY = USD × seçilen USD/TL kuru
```

İlgili model için ayrı tarife varsa `--off-peak` kullanılabilir. Tarifeler sağlayıcıların yayımladığı metin tokenı fiyatlarıdır. Vergi, araç çağrısı, önbellek yazımı ve saklama gibi kalemler bu formülün dışındadır.

- [Lisansall Yapay Zeka API sayfası](https://lisansall.com/yapay-zeka-api?utm_source=github&utm_medium=referral&utm_campaign=api_maliyeti)
