from funksiyalar import *

while True:
    tanlov = show_menyu()
    match tanlov:
        case 1:
            categoriya = input("Kategoriyani kiriting: ")
            nom = input("Mahsulot nomi: ")
            soni = int(input("Mahsulot soni: "))
            narxi = int(input("Narxini kiritng: "))
            qoshish(categoriya,nom,soni,narxi)
        case 2:
            nom = input("O'chiriladigan mahsulot nomi: ")
            ochirish(nom)
        case 3:
            nom = input("Sotilgan mahsulot nomi: ")
            chiqim(nom)
        case 4:
            id = input("Mahsulot ID: ")
            yangilash(id)
        case 5:
            kam_qolgan_mahsulot()
        case 6:
            nom = input("Mahsulot nomi: ")
            ummumiy_narx(nom)
        case 7:
            nom = input("Mahsulot soniga qoshish kerak bolgan nomi: ")
            soni_qoshish(nom)
        case 8:
            korish()
        case 0:
            print("\n=====Menyudan mufoqiyatli chiqildi!=====")
            break
