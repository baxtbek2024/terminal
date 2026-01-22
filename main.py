plastik_parol = "1414"
balans = 300000

print("Bankomatga xush kelibsiz")

kiritish_pin = input("PIN kodni kiriting: ")

if kiritish_pin == plastik_parol:
    while True:
        print("-- Menyu ---")
        print("1. Balansni tekshirish")
        print("2. Naqd pul yechish")
        print("3. Chiqish")

        tanlov = input("Funksiyani tanlang: ")

        if tanlov == "1":
            print(f"Joriy balans: {balans} so'm")

        elif tanlov == "2":
            print("naqd pul yechish:")
            print("1. 50 000 so'm")
            print("2. 100 000 so'm")
            print("3. 150 000 so'm")

            yechish = input("Tanlovingizni kiriting: ")

            if yechish == "1":
                miqdor = 50000
            elif yechish == "2":
                miqdor = 100000
            elif yechish == "3":
                miqdor = 150000
            else:
                print("xato tanlov")
                continue

            if miqdor <= balans:
                balans -= miqdor
                print(f"{miqdor} so'm yechildi")
                print(f"Qagan balans: {balans} so'm")
            else:
                print("Balans yetarli emas")

        elif tanlov == "3":
            print("Bankomatdan chiqdingiz")
            break

        else:
            print("xato tanlov")

else:
    print("parolingiz noto‘g‘ri")
