class Bike:
    def __init__(self,gyarto,meret,nem,sebessegfokozatok,ar,evjarat):
        self.Gyarto = gyarto
        self.Meret = meret
        self.Nem = nem
        self.Sebessegfokozatok = sebessegfokozatok
        self.Ar = ar
        self.Evjarat = evjarat

bikes = []
with open("bikes.csv","r",encoding="utf-8") as file:
    file.readline()
    for sor in file:
        darabol = sor.split(';')
        bicaj = Bike(darabol[0],darabol[1],darabol[2],int(darabol[3]),int(darabol[4]),int(darabol[5]))
        bikes.append(bicaj)



