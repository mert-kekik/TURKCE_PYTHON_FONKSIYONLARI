# TurkceFonksiyon

## Projenin Amacı

Bu projenin amacı, Türk yazılımcılara katkıda bulunmaktır. Python ile yazılım geliştirirken sürekli ihtiyaç duyulan temel matematiksel işlemleri, İngilizce fonksiyon isimleri yerine Türkçe ve anlaşılır isimlerle sunarak hem öğrenmeyi kolaylaştırmayı hem de Türkçe kaynak kod yazımını desteklemeyi hedefler.

Türkçe değişken ve fonksiyon isimleriyle yazılmış kod, özellikle Python'a yeni başlayan veya İngilizce'ye henüz tam hakim olmayan geliştiriciler için kodu okuyup anlamayı kolaylaştırır. Bu proje, bu ihtiyacı karşılayan, gerçek hayatta işe yarayan küçük yardımcı fonksiyonlardan oluşan bir kütüphane oluşturmayı amaçlamaktadır.

## İçerik

`TurkceFonksiyon.py` dosyasında aşağıdaki fonksiyonlar bulunur:

### `yuzde(parca, tum)`
Bir bütünün içindeki parçanın yüzdesel oranını hesaplar.

```python
yuzde(25, 200)  # 200'ün 25'i yüzde kaçtır -> 12.5
```

### `yuzdesel_degisim(eski_deger, yeni_deger)`
Bir değerin eski halinden yeni haline geçerken yüzde kaç değiştiğini hesaplar.

```python
yuzdesel_degisim(80, 100)  # 80'den 100'e geçişteki yüzdesel değişim -> 20.0
```

### `faktoriyel(sayi)`
Verilen pozitif bir tam sayının faktöriyelini hesaplar.

```python
faktoriyel(5)  # 5! -> 120
```

### `ortalama(*sayilar)`
Verilen sayıların aritmetik ortalamasını hesaplar. Hem ayrı ayrı argümanlarla hem de tek bir liste argümanıyla kullanılabilir.

```python
ortalama(1, 2, 3)      # -> 2.0
ortalama([1, 2, 3, 4])  # -> 2.5
```

## Kullanım

Fonksiyonları kullanmak için dosyayı projenize indirip içe aktarmanız yeterlidir:

```python
from TurkceFonksiyon import yuzde, yuzdesel_degisim, faktoriyel, ortalama

print(yuzde(50, 200))
```

## Katkıda Bulunma

Bu proje açık bir kütüphane olarak büyümeye devam edecektir. Türkçe isimlendirilmiş, günlük hayatta veya yazılım geliştirme sürecinde işe yarayacak yeni fonksiyonlar eklemek isteyen herkes katkıda bulunabilir. Amaç, zamanla Türk yazılımcı camiası için kapsamlı ve anlaşılır bir Türkçe yardımcı fonksiyon kütüphanesi oluşturmaktır.
