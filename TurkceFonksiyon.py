import math
def yuzde(parca,tum):
	# 'tum' büyüklüğü içindeki 'parca' büyüklüğünün yüzdesel oranını hesaplar
	# Örnek: yuzde(25, 200) -> 200'ün 25'i yüzde kaçtır? sonucu döner
	yuzdesel_oran=(parca/tum)*100
	return yuzdesel_oran

def yuzdesel_degisim(eski_deger,yeni_deger):
	# Bir değerin eski halinden yeni haline geçerken yüzde kaç değiştiğini hesaplar
	# Örnek: yuzdesel_degisim(80, 100) -> 80'den 100'e geçişteki yüzdesel değişimi döner
	yuzdesel_degisim=((yeni_deger-eski_deger)/yeni_deger)*100
	return yuzdesel_degisim

def faktoriyel(sayi):
	# Verilen pozitif bir tam sayının faktöriyelini (1*2*3*...*sayi) hesaplar
	# Örnek: faktoriyel(5) -> 5! = 120 sonucunu döner
	sayici=1
	f_sonuc=1
	while sayici<=sayi:
		f_sonuc=f_sonuc*sayici
		sayici=sayici+1
	return f_sonuc
	
def ortalama(*sayilar):
	# Verilen sayıların aritmetik ortalamasını hesaplar
	# Hem ortalama(1,2,3) gibi ayrı ayrı sayılar hem de ortalama([1,2,3]) gibi
	# tek bir liste şeklinde gönderilen sayılarla kullanılabilir
	toplam=0
	eleman_sayisi=0
	if not sayilar:
		# Hiç sayı gönderilmediyse 0 döndürülür
		return 0
	if isinstance(sayilar[0],list):
		# Eğer ilk argüman bir liste ise, o liste sayı kümesi olarak kabul edilir
		sayilar=sayilar[0]
		toplam=sum(sayilar)
		eleman_sayisi=len(sayilar)
		sonuc=toplam/eleman_sayisi
	else:
		# Sayılar ayrı ayrı argüman olarak gönderildiyse tek tek toplanır
		for sayi in sayilar :
			toplam=toplam+sayi
			eleman_sayisi=eleman_sayisi+1
		sonuc=toplam/eleman_sayisi
	return sonuc

#içine girilen ifadeyi yazdırır	
def yazdir(deger):
	print(deger)

#içine girilen sayının asal olup olmadığını kontrol eder
def asal_mi(sayi):
		if sayi<2:
			return False
		kontrol=2
		koksayi=int(math.sqrt(sayi))
		sinir=koksayi+1
		while kontrol<sinir:
			if sayi%kontrol==0:
				return False
			else:
				kontrol=kontrol+1
		return True
		
#bir sayıdan diğerine kadar belirlediğiniz ardışık artışla tüm sayıları toplar
def aralik_toplam(baslangic,bitis,aralık):
				toplam=0
				while baslangic<=bitis:
					toplam=toplam+baslangic
					baslangic=baslangic+aralık
				return toplam
				
#içine girilen sayıların ebobunu alır
def EBOB(*sayilar):
				def ikiliEbob(a,b):
					while b!=0:
						a, b = b, a%b
					return a
				sonuc=sayilar[0]
				for sayi in sayilar[1:]:
					sonuc=ikiliEbob(sonuc,sayi)
				return sonuc
				
				
#içine girilen sayıların ekokunu alır				
def EKOK(*sayilar):
				def ikiliEbob(a,b):
					while b!=0:
						a, b = b, a%b
					return a
				sonuc=sayilar[0]
				for sayi in sayilar[1:]:
					sonuc= sonuc*sayi//ikiliEbob(sonuc,sayi)
				return sonuc
				
				
#a'nın b'inci kuvvetini alır				
def Us_al(a,b):
	c=a**b
	return c

#a'nın b'inci dereceden kökünü alır
def Kok_al(a,b):
	c=a**(1/b)
	return c
	
	
#mutlak değer hesaplar
def mutlak_deger(a):
	b=a**2
	sonuc=b**(1/2)
	return sonuc
	
	
#pozitif bir tam sayının basamak değerlerini toplar
def basamak_toplami(a):
	c=int(mutlak_deger(a))
	uzunluk=len(str(a))
	us=uzunluk-1
	sonuc=0
	while us>=0:
		b=a//(10**us)
		sonuc=sonuc+b
		a=a-(b*(10**us))
		us= us-1
	return sonuc
	
