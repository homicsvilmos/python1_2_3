#--------------------------
''' 
    A negativok_szama nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér egy számokat tartalmazó lista negativ számainak számával.
    
    Üres lista esetén 0 a visszatérési érték.
'''

def negativok_szama(lista):
    db = 0
    if lista == []:
        return 0
    else:
        for szam in lista:
            if szam < 0:
                db += 1
                continue
            else:
                continue
    return db

#--------------------------
''' 
    A lista_atlag nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista számainak átlagával.
'''

def lista_atlag(lista):
    if lista == []:
        return 0
    else:
        atlag = sum(lista) / len(lista)
        return atlag

#--------------------------
''' 
    A pozitivok_kivalogatasa nevű függvény,
    visszatér egy listával, 
        amely a paraméterként átadott számokat tartalmazó lista
        pozitiv számait tartalmazza. 
'''

def pozitivok_kivalogatasa(lista):
    poz = []
    for i in lista:
        if i > 0:
            poz.append(i)
            print(poz)
            continue
        else:
            continue
    return poz

#--------------------------
'''
    A negativok_kivalogatasa nevű függvény,
    visszatér egy listával, 
      amely a paraméterként átadott számokat tartalmazó lista
      negatív számait tartalmazza.
'''

def negativok_kivalogatasa(lista):
    db = []
    if lista == []:
        return db
    else:
        for i in lista:
            if i < 0:
                db.append(i)
                continue
            else:
                continue
        return db

#--------------------------
'''
    A kereses_a_listaban nevű függvény.
    Első bemeneti paraméter egy lista,
    második bemeneti paraméter egy szám.
    A visszatérési érték a paraméterként megadott szám
        első előfordulási helye a listában.
    
    A visszatérési érték None, ha a szám nics benne a listában.
'''

def kereses_a_listaban(lista, szam):
    if szam not in lista:
        return None
    else:
        return lista.index(szam)

#--------------------------
'''
    A kereses_a_stringben nevű függvény,
    első paraméterként egy sztringet kap,
    második paraméterként egy betüt.
    Visszatérési érték a paraméterként megadott betü
        első előfordulási helye a stringben. 
    
    A visszatérési érték None, ha a betü nics benne a stringben.
'''

def kereses_a_stringben(sztring, betu):
    if betu not in sztring:
        return None
    else:
        return sztring.index(betu)

#--------------------------
'''
    A paratlanok_kivalogatasa nevű függvény,
    visszatér egy listával, 
        amely a paraméterként átadott számokat tartalmazó lista
        páratlan számait tartalmazza.
'''

def paratlanok_kivalogatasa(lista):
    db = []
    if lista == []:
        return db
    else:
        for i in lista:
            if i % 2 != 0:
                db.append(i)
                continue
            else:
                continue
        return db

#--------------------------
'''
    A parosok_kivalogatasa nevű függvény,
    visszatér egy listával, 
        amely a paraméterként átadott számokat tartalmazó lista
        páros számait tartalmazza.
'''

def parosok_kivalogatasa(lista):
    db = []
    if lista == []:
        return db
    else:
        for i in lista:
            if i % 2 == 0:
                db.append(i)
                continue
            else:
                continue
        return db

#--------------------------
'''
    A benne_van_a_stringben nevű függvény.
    első paraméterként egy stringet kap,
    második paraméterként egy betüt.
    Visszatérési értéke True, ha  a betü benne van a stringben.
    A visszatérési érték False, ha  a betü nics benne a stringben.
'''

def benne_van_a_stringben(sztring, b):
    if sztring == '':
        return False
    else:
        for i in sztring:
            if i == b:
                return True
        return False

#--------------------------
''' 
    Az utolso_karakter nevű függvény,
    paraméterként egy stringet kap és
    visszatér az adott string utolso karakterével.
    
    Üres string esetén None a visszatérési érték.
'''

def utolso_karakter(sztring):
    if sztring == '':
        return None
    else:
        return sztring[-1]

#--------------------------
'''
    A benne_van_a_listaban nevű függvény,
    első paraméterként egy listát kap,
    második paraméterként egy számot.
    A visszatérési érték True, ha  a szám benne van a listában.
    A visszatérési érték False, ha  a szám nics benne a listában.
    
    Üres lista esetén a visszatérési érték False.
'''

def benne_van_a_listaban(lista, szam):
    if lista == []:
        return False
    else:
        for i in lista:
            if i == szam:
                return True
        return False

#--------------------------
''' 
    A paratlanok_szama nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér egy számokat tartalmazó lista páros számainak számával.
    
    Üres lista esetén 0 a visszatérési érték.
'''

def paratlanok_szama(lista):
    if lista == []:
        return 0
    else:
        db = 0
        for i in lista:
            if i % 2 != 0:
                db += 1
                continue
        return db

#--------------------------
''' 
    A szorzat  nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista számainak szorzatával.
    
    Üres lista esetén 1 a visszatérési érték.
'''

def szorzat(lista):
    szam = 1
    for i in lista:
        szam *= i
    return szam

#--------------------------
''' 
    A legnagyobb  nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista legnagyobb számával.
    Üres lista esetén None a visszatérési érték.

    A feladat megoldása során nem használhatod a max függvényt!
'''

def legnagyobb(lista):
    if lista == []:
        return None
    aktualis = lista[0]
    for i in lista:
        if i > aktualis:
            aktualis = i
            continue
        else:
            continue
    return aktualis

#--------------------------
'''
    A faktorialis nevű függvény,
    visszatér a paraméterként megkapott szám faktoriálisával.
'''

def faktorialis(szam):
    import math
    if szam < 0:
        return None
    return math.factorial(szam)

#--------------------------
''' 
    A pozitivok_szama nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér egy számokat tartalmazó lista pozitív számainak számával.
    
    Üres lista esetén 0 a visszatérési érték.
'''

def pozitivok_szama(lista):
    if lista == []:
        return 0
    else:
        db = 0
        for i in lista:
            if i > 0:
                db += 1
                continue
            else:
                continue
        return db

#--------------------------
''' 
    A parosok_szama  nevű függvény,
    visszatér egy számokat tartalmazó lista páros számainak számával.
    
    Üres lista esetén 0 a visszatérési érték.
'''

def parosok_szama(lista):
    if lista == []:
        return 0
    else:
        db = 0
        for i in lista:
            if i % 2 == 0:
                db += 1
                continue
            else:
                continue
        return db

#--------------------------
''' 
    A legkisebb nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista legkisebb számával.
    Üres lista esetén None a visszatérési érték.
    
    A feladat megoldása során nem használhatod a min() függvényt!
'''

def legkisebb(lista):
    if lista == []:
        return None
    aktualis = lista[0]
    for i in lista:
        if i < aktualis:
            aktualis = i
            continue
        else:
            continue
    return aktualis

#--------------------------
''' 
    Az osszeg  nevű függvény,
    paraméterként egy számokat tartalmazó listát kap és
    visszatér a lista számainak összegével.
    Üres lista esetén 0 a visszatérési érték.
    A feladat megoldása során nem használhatod a sum() függvényt!
'''

def osszeg(lista):
    o = 0
    if lista == []:
        return 0
    else:
        for i in lista:
            o += i
        return o

#--------------------------
''' 
    Az elso_karakter nevű függvény,
    paraméterként egy stringet kap és
    visszatér a string első karakterével.
    
    Üres string esetén None a visszatérési érték.
'''

def elso_karakter(sztring):
    if sztring == '':
        return None
    else:
        i = sztring[0]
        return i

#======================================================================================================================/home/vilmos/Downloads/python2-main(1) (2)/python2-main