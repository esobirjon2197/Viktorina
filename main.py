from oyin import savollarni_yuklash, mavzu_tanlash, oyna, natijani_saqlash, reyting

MENYU = (
    "1. Barcha savollar",
    "2. Mavzu bo'yicha",
    "3. Reyting",
    "0. Chiqish",
)


def menyuni_chiqar():
    print("\n=== PYTHON VIKTORINA ===")
    for band in MENYU:
        print(band)


def oyinni_boshla(savollar):
    ism = input("Ismingiz: ").strip().replace(";", "")
    if ism == "":
        ism = "Mehmon"
    foiz = oyna(savollar)
    natijani_saqlash(ism, foiz)


def main():
    savollar = savollarni_yuklash()
    if len(savollar) == 0:
        print("Savollar yo'q, dastur to'xtadi.")
        return

    while True:
        menyuni_chiqar()
        tanlov = input("Tanlang: ").strip()

        match tanlov:
            case "1":
                oyinni_boshla(savollar)
            case "2":
                oyinni_boshla(mavzu_tanlash(savollar))
            case "3":
                reyting()
            case "0":
                print("Xayr!")
                break
            case _:
                print("Bunday bo'lim yo'q.")


main()
