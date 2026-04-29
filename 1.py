szam = int(input("Adj meg egy egesz szamot: "))
if szam == 0:
    print("A érték nulla")
elif szam>0:
    if szam%2==0:
        print("A szam paros")
    else:
        print("A szam paratlan")
else:
    if szam%2==0:
        print("a szam negativ paros")
    else:
        print("a szem negetiv páratlan")