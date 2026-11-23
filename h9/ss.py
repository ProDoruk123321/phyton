# Bir karakterin mevcut canından aldığı hasarı çıkaran hasar_al fonksiyonunu oluştur.

# 2 parametre alcaksınız: can, hasar | Amacımız hasar al fonksiyonunu kullanıp kalan canı ekrana yazdırma

can = 100

a = int(input("Hasarı girin: "))
hasar = a


kalancan = can - hasar
print("Kalan can:", kalancan)
if kalancan <= 0:
    print("Karakter öldü")
