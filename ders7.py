"""liste=[1,2,3,4,5]
liste[0]=99
print(liste) """ # listelerde degisim yapilabilir 

demet=(1,2,3,4,5)
"demet[0]=99" #TypeError: 'tuple' object does not support item assignment. demetlerdeki degerler degistirilemez
print(demet[0])