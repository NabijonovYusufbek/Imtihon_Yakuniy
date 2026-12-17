from ombor import conn,cur

def qoshish(categoriya,nomi,soni,narxi):
    cur.execute("""
    INSERT INTO mahsulotlar(categoriya,nomi,soni,narxi) VALUES (?,?,?,?)
""",(categoriya,nomi,soni,narxi))
    conn.commit()
    print("\n===========Ma'lumot yozildi=========")


def korish():
    cur.execute("""
    SELECT * FROM mahsulotlar
""")
    data = cur.fetchall()
    if len(data) == 0:
        print("\n=======Ma'lumotlar mavjud emas!========")
    else:
        print ("\n==========Barcha mahsulotlar============")
        for mahsulot in data:
            print (f"ID: {mahsulot[0]}: Kategoriyasi: {mahsulot[1]}: Nomi: {mahsulot[2]}: Soni(kg): {mahsulot[3]}: Narxi: {mahsulot[4]} so'm: Kuni: {mahsulot[5]}"
)


def chiqim(nomi):
    cur.execute("SELECT * FROM mahsulotlar WHERE nomi = ?", (nomi,))
    data = cur.fetchone()
    if data is None:
        print ("\nBunday mahsulot mavjud emas!")
    else:
        son = int(input("Nechta sotildi: "))
        if son <= 0:
            print ("\nMusbat son kiriting!")
        elif son > data[3]:
            print (f"\nOmborda yetarli mahsulot yo'q! Mavjud: {data[3]} ta")
        else:
            yangi_son = data[3] - son
            cur.execute(
                "UPDATE mahsulotlar SET soni = ? WHERE nomi = ?",
                (yangi_son, nomi),
            )
            conn.commit()
            if yangi_son == 0:
                print ("\n========Mahsulot soni tugadi!==========")
            else:
                print ("\n===========Mahsulot soni yangilandi!========")


def yangilash(id):
    cur.execute("""
    SELECT * FROM mahsulotlar WHERE  id = (?)
""",(id,))
    data = cur.fetchone()
    if data == None:
        print ("\n========Bunday ID mavjud emas=======")
    else:
        print ("Nimani o'zgartirmoqchisiz (tanlang)")
        print ("""
        1.Nomi
        2.Soni
        3.Narxi
        4.Kategoriya
    """)
        tanlov = int(input(">>>> "))
        match tanlov:
            case 1:
                ism = input("Yangi nomini kiriting: ")
                cur.execute("UPDATE mahsulotlar SET nomi = ? WHERE id = ?",(ism,id))
                conn.commit()
                print ("\n=======Ma'lumot Yangilandi=======")
            case 2:
                son = int(input("Yangi sonini kiritng: "))
                if son <= 0:
                    print ("\nMusbat son kiritng")
                else:
                    cur.execute("UPDATE mahsulotlar SET soni = ? WHERE id = ?",(son,id))
                    conn.commit()
                    print ("\n=======Ma'lumot Yangilandi=======")
            case 3:
                narx = int(input("Yangi narxni kiriting: "))
                if narx <= 0:
                    print ("\nMusbat son kiriting")
                else:
                    cur.execute("UPDATE mahsulotlar SET narxi = ? WHERE id = ?",(narx,id))
                    conn.commit()
                    print ("\n=======Ma'lumot Yangilandi=======")
            case 4:
                categoriya = input("Yangi kategoriyani kiriting: ")
                cur.execute("UPDATE mahsulotlar SET categoriya = ? WHERE id = ?",(categoriya,id))
                conn.commit()
                print ("\n=======Ma'lumot Yangilandi=======")


def ummumiy_narx(nom):
    cur.execute("SELECT * FROM mahsulotlar WHERE nomi = ?",(nom,))
    data = cur.fetchone()
    if data == None:
        print ("\n=======Bunday mahsulot mavjud emas=======")
    else:
        print (f"{nom}ni ummumiy narxi: {data[3] * data[4]} so'm")


def ochirish(nom):
    cur.execute("SELECT * FROM mahsulotlar WHERE nomi = ?",(nom,))
    data = cur.fetchone()
    if data == None:
        print ("\n======Bunday mahsulot mavjud emas=====")
    else:
        cur.execute("DELETE FROM mahsulotlar WHERE nomi = ?",(nom,))
        conn.commit()
        print ("\n======Mahsulot Muffoqiyatli O'chirildi=======")


def kam_qolgan_mahsulot():
    cur.execute("SELECT * FROM mahsulotlar WHERE soni <= 5")
    data = cur.fetchall()
    if not data:
        print ("\n========Kam Qolgan Mahsulotlar Mavjud Emas==========")
    else:
        print ("\n=====Kam Qolgan Mahsulotlar=======")
        for mahsulot in data:
                print (f"ID: {mahsulot[0]}: Kategoriyasi: {mahsulot[1]}: Nomi: {mahsulot[2]}: Soni(kg): {mahsulot[3]}: Narxi: {mahsulot[4]} so'm: Kuni: {mahsulot[5]}")


def soni_qoshish(nomi):
    cur.execute("SELECT * FROM mahsulotlar WHERE nomi = ?", (nomi,))
    data = cur.fetchone()
    if data is None:
        print ("\nBunday mahsulot mavjud emas!")
    else:
        son = int(input("Nechta Qo'shildi: "))
        if son <= 0:
            print ("\nMusbat son kiriting!")
        else:
            yangi_son = data[3] + son
            cur.execute(
                "UPDATE mahsulotlar SET soni = ? WHERE nomi = ?",
                (yangi_son, nomi),
            )
            conn.commit()
            print ("\n===========Mahsulot soniga qo'shildi!========")


def show_menyu():
    print ("""\n=====MENYU=====
    1.Yangi Mahsulot qo'shish
    2.Mahsulot o'chirish
    3.Mahsulot sotish
    4.Mahsulot yangilash
    5.Kam qolgan mahsulotlar
    6.Mahsulot ummumiy narxi
    7.Mahsulot qoshish(soni)
    8.Barcha mahsulotlarni ko'rish
    0.Chiqish
""")
    tanlov = int(input(">>>>>> "))
    return tanlov

