miktar=int(input("Girmek istediğiniz sayi adetini giriniz: "))
print("Girmek istediğiniz sayi adeti: ",miktar)
sayilar=[]
i=0
while(i<miktar):
    sayi=int(input(f"{i+1}, . sayiyi giriniz: "))
    i+=1
    sayilar.append(sayi)
    
print(sayilar)
