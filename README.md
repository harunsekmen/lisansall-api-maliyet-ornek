# Lisansall API token maliyet örneği

API isteğinin tahmini metin token maliyetini USD ve TL olarak hesaplayan, yalnız Python standart kütüphanesini kullanan bir örnek. Fiyatları [Lisansall’ın kaynaklı CSV tablosundan](https://lisansall.com/api-token-maliyeti/fiyatlar.csv) okur. Her satırda sağlayıcı bağlantısı ve tarifenin son kontrol tarihi bulunur.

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

- [Lisansall API token maliyet hesaplayıcısı](https://lisansall.com/api-token-maliyeti?utm_source=github&utm_medium=referral&utm_campaign=api_maliyeti)
- [Python ve cURL ile ilk API isteği](https://lisansall.com/api-token-maliyeti/kurulum)
