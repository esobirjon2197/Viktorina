import random

SAVOLLAR_FAYLI = "savollar.txt"
NATIJALAR_FAYLI = "natijalar.txt"
HARFLAR = ("A", "B", "C", "D")


def savollarni_yuklash():
    savollar = []
    try:
        with open(SAVOLLAR_FAYLI, "r", encoding="utf-8") as fayl:
            for qator in fayl:
                qismlar = qator.strip().split("|")
                if len(qismlar) == 7:
                    savol = {
                        "mavzu": qismlar[0],
                        "matn": qismlar[1],
                        "variantlar": qismlar[2:6],
                        "javob": qismlar[6],
                    }
                    savollar.append(savol)
    except FileNotFoundError:
        print(f"{SAVOLLAR_FAYLI} fayli topilmadi.")
    return savollar


def mavzu_tanlash(savollar):
    mavzular = set()
    for savol in savollar:
        mavzular.add(savol["mavzu"])

    royxat = sorted(mavzular)
    for raqam, mavzu in enumerate(royxat, 1):
        print(f"  {raqam}. {mavzu}")

    while True:
        try:
            raqam = int(input("Mavzu raqami: "))
        except ValueError:
            print("Faqat son kiriting.")
            continue

        if 1 <= raqam <= len(royxat):
            break
        print("Bunday mavzu yo'q.")

    tanlanganlar = []
    for savol in savollar:
        if savol["mavzu"] == royxat[raqam - 1]:
            tanlanganlar.append(savol)
    return tanlanganlar


def javob_sora():
    while True:
        javob = input("Javob (A/B/C/D): ").strip().upper()
        if javob in HARFLAR:
            return javob
        print("Faqat A, B, C yoki D kiriting.")


def savol_ber(raqam, savol):
    print(f"\n{raqam}-savol. {savol['matn']}")
    for harf, variant in zip(HARFLAR, savol["variantlar"]):
        print(f"  {harf}) {variant}")

    if javob_sora() == savol["javob"]:
        print("To'g'ri!")
        return True

    print(f"Noto'g'ri. To'g'ri javob: {savol['javob']}")
    return False


def baho_ber(foiz):
    if foiz >= 85:
        return "A'lo"
    elif foiz >= 70:
        return "Yaxshi"
    elif foiz >= 50:
        return "Qoniqarli"
    else:
        return "Yana mashq qiling"


def oyna(savollar):
    aralash = savollar.copy()
    random.shuffle(aralash)

    togri = 0
    for raqam, savol in enumerate(aralash, 1):
        if savol_ber(raqam, savol):
            togri += 1

    foiz = round(togri / len(aralash) * 100)
    print(f"\nNatija: {togri}/{len(aralash)} ({foiz}%) - {baho_ber(foiz)}")
    return foiz


def natijani_saqlash(ism, foiz):
    with open(NATIJALAR_FAYLI, "a", encoding="utf-8") as fayl:
        fayl.write(f"{ism};{foiz}\n")


def reyting():
    natijalar = []
    try:
        with open(NATIJALAR_FAYLI, "r", encoding="utf-8") as fayl:
            for qator in fayl:
                ism, foiz = qator.strip().split(";")
                natijalar.append((int(foiz), ism))
    except FileNotFoundError:
        print("Hali natijalar yo'q.")
        return
    except ValueError:
        print("Natijalar faylida xato qator bor.")

    natijalar.sort(reverse=True)
    for orin, natija in enumerate(natijalar[:5], 1):
        foiz, ism = natija
        print(f"{orin}. {ism:<15} {foiz}%")
