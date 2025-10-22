import random
sayi=random.randint(1, 100)
#print(sayi)
i=0
while 3==3:
    i+=1
    tahmin=int(input("1 ile 100 arası sayı gir"))

    if tahmin<sayi:
        print("sayiyi büyüt")
    elif tahmin>sayi:
        print("sayiyi küçült")
    else:
        print("sayıyı buldun bravo")
        print(i,"denemede doğru cevabı buldunuz")
        break

