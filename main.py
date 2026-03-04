#1
def ismi(ism):
    if ism == "Admin":
        return f"Xush kelibsiz, admin"
    else:
        return "Oddiy foydalanuvchi"

x = "Admin"

res = ismi(x)
print(res)


#2
def tekshir(matn):
    if matn.startswith("salom"):
        return "Salomlashuv bor"
    else:
        return "Salomlashuv yo'q"

matn = input("Matn kiriting: ")
natija = tekshir(matn)
print(natija)


3
def o_harf(harf):
    if harf[-1] == "a":
        return True
    else:
        return False

x = "Dilnura"

res = o_harf(x)
print(res)


#4
def uzunlik(a):
    if len(a) > 5:
        return f"Uzun so'z"
    else:
        return f"Qisqa so'z"

x = "Privetchiq"

res = uzunlik(x)
print(f"{x} so'zi {res}")


#5
def login(a):
    if a == " ":
        return f"Xato login"

    return f"To'g'ri login"
