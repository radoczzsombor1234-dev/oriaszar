def osztonszex(atlag):
    if atlag>=2 and atlag<3:
        return 8000
    elif atlag>=3 and atlag<4:
        return 25000
    elif atlag>=4 and atlag<4.5:
        return 42000
    elif atlag>=4.5 and atlag<5:
        return 59000

szam = float(input("Adja me gaz ev vegi eredmenyt: "))
while szam<1 or szam>5:
    szam = float(input("Adja me gaz ev vegi eredmenyt: "))


if szam>=1 and szam<2:
    print("hulye vagy mint a faszom")
else:
    print(f"szton szex osszege: {osztonszex(szam)}")






