#--------------------------
'''
Feladat: Első karakter a szövegfájlban
Írj egy függvényt elso_karakter_a_fajlban néven, amely visszatér egy szövegfájl első karakterével.
A függvény bemenő paramétere a fájl neve.
'''

def elso_karakter_a_fajlban(test_file):
    #import io
    with open(test_file, 'r') as f:
        print(f)
        c = f.read(1)
        print(f)
        print(c)
        return c

#--------------------------
'''
Feladat: String fájlba írása
A string_fajlba nevű függvény az első paraméterként kapott sztringet fájlba írja.
A fájl nevét második paraméterként kapja meg a függvény.
'''

def string_fajlba(sztring, file):
    with open(file, 'w') as f:
        f.write(sztring)
        return

#--------------------------
'''
Feladat: Páratlan számok száma egy szövegfájlban.
Írj egy függvényt paratlan_szamok_szama_a_fajlban néven, amely visszatér egy szövegfájlban levő páratlan számok számával.
A függvény bemenő paramétere a fájl neve.
'''

def paratlan_szamok_szama_a_fajlban(file):
    with open(file, 'r') as f:
        db = 0
        sztring = f.read().split()
        szamok = [int(i) for i in sztring]
        for x in szamok:
            if x % 2 != 0:
                db += 1
                continue
            else:
                continue
        return db

#--------------------------
'''
A sorok_szama nevű függvény
paraméterként egy fájlnevet kap és
visszatér a fájlban levő sorok számával.
'''

def sorok_szama(file):
    with open(file, 'r') as f:
        db = f.readlines()
        x = len(db)
        print(x)
        return x

#--------------------------
'''
Feladat: Pozitív számok száma egy szövegfájlban.
Írj egy függvényt pozitiv_szamok_szama_a_fajlban néven, amely visszatér egy szövegfájlban levő pozitiv számok számával.
A függvény bemenő paramétere a fájl neve.
'''

def pozitiv_szamok_szama_a_fajlban(file):
    with open(file, 'r') as f:
        x = 0
        for i in f:
            if int(i) > 0:
                x += 1
                continue
        return x

#--------------------------
'''
Feladat: Páros számok száma egy szövegfájlban.
Írj egy függvényt paros_szamok_szama_a_fajlban néven, amely visszatér egy szövegfájlban levő páros számok számával.
A függvény bemenő paramétere a fájl neve.
'''

def paros_szamok_szama_a_fajlban(file):
    with open(file, 'r') as f:
        x = 0
        for i in f:
            if int(i) % 2 == 0:
                x += 1
                continue
        return x

#--------------------------
'''
A leghosszabb_sor_hossza(fname) függvény
paraméterként egy fájlnevet kap és
visszatér a  fájlban levő leghosszabb sor hosszával.
'''

def leghosszabb_sor_hossza(file):
    with open(file, 'r') as f:
        listsor = f.readlines()
        intsor = len(listsor[0])
        for i in listsor:
            if len(i) > intsor:
                intsor = len(i)
                continue
        return intsor

#--------------------------
'''
Feladat: Párosok egy szövegfájlból.
Írj egy függvényt parosok_a_fajlbol néven, amely visszatér a szövegfájlban levő páros számokkal mint listával.
A függvény bemenő paramétere a fájl neve.
'''

def parosok_a_fajlbol(file):
    with open(file, 'r') as f:
        lista = []
        for i in f:
            if int(i) % 2 == 0:
                lista.append(int(i))
                continue
        print(lista)
        return lista

#--------------------------
'''
Feladat: Pozitívok egy szövegfájlból.
Írj egy függvényt pozitiv_a_fajlbol néven, amely visszatér a szövegfájlban levő pozitiv számokkal mint listával.
A függvény bemenő paramétere a fájl neve.
'''

def pozitiv_a_fajlbol(file):
    with open(file, 'r') as f:
        lista = []
        for i in f:
            if int(i) > 0:
                lista.append(int(i))
                continue
        return lista

#--------------------------
'''
Feladat: Neggyel osztható számok a szövegfájlban.
A neggyel_oszthato_szamok_a_fajlban függvény
egy függvényt neggyel_oszthato_szamok_a_fajlban néven, amely visszatér a szövegfájlban levő neggyel osztható számok listájával.
A függvény bemenő paramétere a fájl neve.
'''

def neggyel_oszthato_szamok_a_fajlban(file):
    with open(file, 'r') as f:
        lista = []
        for i in f:
            if int(i) % 4 == 0:
                lista.append(int(i))
                continue
        return lista

#--------------------------
'''
A karakterek_szama nevű függvény
paraméterként egy fájlnevet kap és
visszatér a fájlban levő karakterek számával. 
('\n karakterekkel együtt')
'''

def karakterek_szama(file):
    with open(file, 'r') as f:
        x = f.read()
        print(len(x))
        return len(x)

#--------------------------
'''
Feladat: Legkisebb szám egy szövegfájlban.
Írj egy függvényt legkisebb_szam_a_fajlban néven, amely visszatér egy szövegfájlban levő lekisebb számmal.
A függvény bemenő paramétere a fájl neve.
'''

def legkisebb_szam_a_fajlban(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        r = [int(i) for i in szoveg]
        szam = r[0]
        for i in r:
            if int(i) < int(szam):
                szam = i
                print(szam)
                continue
        return szam

#--------------------------
'''
Feladat: Negatív számok száma egy szövegfájlban.
Írj egy függvényt negativ_szamok_szama_a_fajlban néven, amely visszatér egy szövegfájlban levő negativ számok számával.
A függvény bemenő paramétere a fájl neve.
'''

def negativ_szamok_szama_a_fajlban(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        r = [int(i) for i in szoveg]
        db = 0
        for x in r:
            if x < 0:
                db += 1
                continue
        return db

#--------------------------
'''
Feladat: Számok átlaga egy szövegfájlban.
Írj egy függvényt szamok_atlaga_a_fajlban néven, amely visszatér egy szövegfájlban levő számok átlagával.
A függvény bemenő paramétere a fájl neve.
'''

def szamok_atlaga_a_fajlban(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        r = [int(x) for x in szoveg]
        atl = sum(r)/len(r)
        return atl

#--------------------------
'''
Feladat: Kocka osztály definiálása. 
[Objektumorientált programozás]
Hozz létre egy osztályt Kocka néven.
A Kocka osztály lehetővé teszi a kocka oldalhosszúságának tárolását.
A Kocka osztály rendelkezik egy tefogat() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum térfogatát.
A Kocka osztály rendelkezik egy felszin() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
    visszaadja az adott objektum felszínét.
'''

class Kocka:
    def __init__(self, oldal):
        self.oldal = oldal
    def terfogat(self):
        return self.oldal**3
    def felszin(self):
        return self.oldal**2 * 6

#--------------------------
'''
Az r_betuk_szama nevű függvény
paraméterként egy fájlnevet kap és
visszatér a fájlban levő 'r' betük számával.
'''

def r_betuk_szama(file):
    with open(file, 'r') as f:
        szoveg = f.read()
        return szoveg.count('r')

#--------------------------
'''
A lorem_szavak_szama nevű függvény 
paraméterként egy fájlnevet kap és
visszatér a  fájlban levő "lorem" szavak számával.
'''

def lorem_szavak_szama(file):
    with open(file, 'r') as f:
        szoveg = f.read()
        x = szoveg.count("lorem") + szoveg.count('Lorem')
        return x

#--------------------------
'''
Feladat: Hárommal osztható számok a szövegfájlban.
Írj egy függvényt harommal_oszthato_szamok_a_fajlban néven, amely visszatér a szövegfájlban levő hárommal osztható számok listájával.
A függvény bemenő paramétere a fájl neve.
'''

def harommal_oszthato_szamok_a_fajlban(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        szam = [int(x) for x in szoveg]
        db = []
        for i in szam:
            if i % 3 == 0:
                db.append(i)
                continue
        return db

#--------------------------
'''
Feladat: Leggyakoribb szám a szövegfájlban.
Írj egy függvényt leggyakoribb_szam_a_fajlban néven, amely visszatér a szövegfájlban levő leggyakoribb számmal.
A függvény bemenő paramétere a fájl neve.
'''

def leggyakoribb_szam_a_fajlban(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        szamok = [int(x) for x in szoveg]
        leg = 0
        kar = szamok[0]
        for i in szamok:
            if szamok.count(i) > leg:
                leg = szamok.count(i)
                kar = i
                continue
        return kar

#--------------------------
'''
Feladat: Páratlanok egy szövegfájlból.
Írj egy függvényt paratlanok_a_fajlbol néven, amely visszatér a szövegfájlban levő páratlan számokkal mint listával.
A függvény bemenő paramétere a fájl neve.
'''

def paratlanok_a_fajlbol(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        szamok = [int(x) for x in szoveg]
        db = []
        for i in szamok:
            if i % 2 != 0:
                db.append(i)
                continue
        return db

#--------------------------
'''
Feladat: Számtani sorozat fájlba írása
Készíts függvényt szaz_szam_fajlba néven, amely 1-tól 100-ig egyesével kiírja a számokat egy fájlba.
Minden szám kerüljön új sorba.
A fájl nevét paraméterként kapja meg a függvény.
'''

def szaz_szam_fajlba(file):
    with open(file, 'w') as f:
        for i in range(100):
            szamok = 1 + i
            f.write(f"{szamok}\n")
        return

#--------------------------
'''
A leggyakoribb_karakter(fname) függvény
paraméterként egy fájlnevet kap és
visszatér a  fájlban leggyakrabban előforduló karakterrel.
'''

def leggyakoribb_karakter(file):
    with open(file, 'r') as f:
        szoveg = f.read()
        leg = 0
        kar = szoveg[0]
        for i in szoveg:
            if szoveg.count(i) > leg:
                kar = i
                leg = szoveg.count(i)
                continue
        return kar

#--------------------------
'''
Feladat: Négyzet osztály definiálása. 
[Objektumorientált programozás]
Hozz létre egy osztályt Negyzet néven.
A Negyzet osztály lehetővé teszi a negyzet oldalhosszúságának tárolását.
A Negyzet osztály rendelkezik egy kerulet() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum kerületét.
A Negyzet osztály rendelkezik egy terulet() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum területét.
'''

class Negyzet:
    def __init__(self, oldal):
        self.oldal = oldal
    def kerulet(self):
        return self.oldal*4
    def terulet(self):
        return self.oldal**2

#--------------------------
'''
Feladat: Legnagyobb szám egy szövegfájlban.
Írj egy függvényt legnagyobb_szam_a_fajlban néven, amely visszatér egy szövegfájlban levő legnagyobb számmal.
A függvény bemenő paramétere a fájl neve.
'''

def legnagyobb_szam_a_fajlban(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        szamok = [int(x) for x in szoveg]
        leg = szamok[0]
        for i in szamok:
            if i > leg:
                leg = i
                continue
        return leg

#--------------------------
'''
Feladat: Utolsó karakter a szövegfájlban
Írj egy függvényt utolso_karakter_a_fajlban néven, amely visszatér egy szövegfájl utolsó karakterével.
A függvény bemenő paramétere a fájl neve.
'''

def utolso_karakter_a_fajlban(file):
    with open(file, 'r') as f:
        szoveg = f.read()
        return szoveg[-1]

#--------------------------
'''
Feladat: Számok összege egy szövegfájlban.
Írj egy függvényt szamok_osszege_a_fajlban néven amely visszatér egy szövegfájlban levő számok összegével.
A függvény bemenő paramétere a fájl neve.
'''

def szamok_osszege_a_fajlban(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        szamok = [int(x) for x in szoveg]
        ossz = 0
        for i in szamok:
            ossz += i
        return ossz

#--------------------------
'''
Feladat: Negatívok egy szövegfájlból.
Írj egy függvényt negativok_a_fajlbol néven, amely visszatér a szövegfájlban levő negativ számokkal mint listával.
A függvény bemenő paramétere a fájl neve.
'''

def negativok_a_fajlbol(file):
    with open(file, 'r') as f:
        szoveg = f.read().split()
        szamok = [int(x) for x in szoveg]
        neg = []
        for i in szamok:
            if i < 0:
                neg.append(i)
                continue
        return neg

#--------------------------
'''
Feladat: Téglalap osztály definiálása. 
[Objektumorientált programozás]
Hozz létre egy osztályt Teglalap néven.
A Teglalap osztály lehetővé teszi a téglalap oldalhosszúságainak tárolását.
A Teglalap osztály rendelkezik egy kerulet() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum kerületét.
A Teglalap osztály rendelkezik egy terulet() nevü metódussal, 
    amely az osztály segítségével létrehozott objektum metódusaként 
        visszaadja az adott objektum területét.
'''

class Teglalap:
    def __init__(self, oldal1, oldal2):
        self.oldal1 = oldal1
        self.oldal2 = oldal2
    def kerulet(self):
        return (self.oldal1 + self.oldal2)*2
    def terulet(self):
        return self.oldal1*self.oldal2

#--------------------------
'''
A szavak_szama nevű függvény
paraméterként egy fájlnevet kap és
visszatér a fájlban levő szavak számával.
'''

def szavak_szama(file):
    with open(file, 'r') as f:
        szoveg = f.read()
        x = szoveg.count(' ')
        y = szoveg.count('\n')
        z = szoveg.count('  ')
        c = szoveg.count('\n\n')
        return x + y + 1 - z - c

#======================================================================================================================/home/vilmos/Downloads/python3-main