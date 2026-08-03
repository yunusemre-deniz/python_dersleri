a=int(input("islem yapmak istediginiz ilk sayiyi giriniz: "))
print("ilk sayiniz: ",a)
b=int(input("islem yapmak istediginiz ikici sayiyi giriniz: "))
print("ikinci sayiniz: ",b)

c =int(input("""1-> toplama  |  2-> cikartma  |  3-> carpma  |  4-> bolme
Yapmak istediginiz islemi giriniz: """))

if(c==1):
    print("islem sonucu: ",a+b)
elif(c==2):
    print("islem sonucu: ",a-b) 
elif(c==3):
    print("islem sonucu: ",a*b)
elif(c==4):
    if(b==0):
        print("bir sayi 0'a bölünemez")
    else:
        print("islem sonucu: ",a/b) 

else:
    print("size ayrilan sirayi dogru degerlendiremediniz.")