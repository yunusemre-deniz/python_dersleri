""" 
x=input("sayi giriniz: ")
y=input("bir baska sayi giriniz: ")

print(x+y)

"""

# YUKARIDA DEĞERLERİ STRİNG OLARAK KABUL EDİYOR VE KULLANICIDAN ALINAN DEĞERLERİ RAKAM VEYA SAYI OLMASINA RAĞMEN YAN YANA GETİRİYOR. MESELA 3 VE 5 GİREN KULLANICIYA 35 DEĞERİNİ DÖNDÜRÜYOR

"""
x=int(input("bir sayi giriniz: "))
y=int(input("bir sayi daha giriniz: "))
print(x+y)"""

# YUKARIDAKİ ÖRNEKTE İSE inputtan ÖNCE int YAZIP DEĞERLERİ PARANTEZ İÇİNE ALDIK. VE KULLANICIN VERDİĞİ BİLGİYİ İNT DEĞERİNE ÇEVİR DEDİK. ARTIK YAN YANA GETİRMEYECEK GİRİLEN DEĞERLERİ TOPLAYACAK

a=float(input("ondalikli bir sayi giriniz: "))
b=float(input("ondalikli bir sayi daha giriniz: "))

c=a+b
print("degerlerinizin toplami: ",c)