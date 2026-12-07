from ast import While

from numpy._core.strings import endswith
import pandas
def pr0():
    mesta = pandas.read_csv("mesta.csv",encoding="utf-8")
    print(mesta)

def pr1():
    mesta = pandas.read_csv("mesta.csv",encoding="utf-8")
    print(mesta.info(),"\n\n")
    linky=mesta["linky"]
    print(linky,"\n\n")
    print(
        linky.sum(),
        linky.mean(),#prumer
        linky.median(),
        linky.max(),
        linky.min()
    )

def pr2():
    mesta = pandas.read_csv("mesta.csv",encoding="utf-8")
    mesta['vymera']=mesta['vymera'].round(0)
    print(mesta)

def pr3():
    mesta = pandas.read_csv("mesta.csv",encoding="utf-8")
    print(  mesta.iloc[0,0],
        mesta.shape
    )
    mesta.to_csv("mestaOprava.csv")

def pr4(cesta):
    tabul = pandas.read_csv(cesta,encoding="utf-8")
    radky = tabul.shape
    for i in range(radky[0]):
        hodnota= tabul.iloc[i,0]
        hodnota= hodnota.capitalize()
        tabul.iloc[i,0] =hodnota
    tabul.to_csv("oprava"+cesta,index=False,encoding="utf-8")
#pr4("mesta.csv")

def pr5(cesta):
    tabul = pandas.read_csv(cesta,encoding="utf-8")
    radky = tabul.shape
    for i in range(radky[0]):
        hodnota= tabul.iloc[i,2]
        hodnota=hodnota.replace(" ","")
        tabul.iloc[i,2] =hodnota
    tabul.to_csv("oprava"+cesta,index=False,encoding="utf-8")
    tabul.to_html("oprava"+cesta+".html",index=False,encoding="utf-8")
#pr5("mesta.csv")

def pr6():
    tabul = pandas.read_csv("mesta2.csv",encoding="utf-8")
    prumer = tabul["obyvatel"].mean()
    print("Prumerny pocet obyvatel: ",prumer)
    radky = tabul.shape
    for i in range(radky[0]):
        hodnota= tabul.iloc[i,2]
        if hodnota>prumer:
            print(tabul.iloc[i,0],tabul.iloc[i,1], tabul.iloc[i,2])

def pr7():
    mesta = pandas.read_csv("mesta2.csv",encoding="utf-8")
    mesta2=mesta[["kraj","mesto"]].copy()
    jmeno=input("Zadej jmeno: ")
    mesta2.to_csv(jmeno if jmeno.endswith(".csv") else jmeno + ".csv", index=False, encoding="utf-8")

def pr7v2():
    mesta = pandas.read_csv('mesta2.csv',encoding="utf-8")
    mesta2 = mesta[["kraj","mesto"]].copy()
    mesta2 = mesta2.sort_values(by=["kraj","mesto"], ascending=[True,False]) # pyright: ignore
    print(mesta2)
    jmeno=input("Zadej jmeno: ").strip()
    mesta2.to_csv(jmeno if jmeno.endswith(".csv") else jmeno + ".csv", index=False, encoding="utf-8")

def pr8(cesta):
    tabul = pandas.read_csv(cesta,encoding="utf-8")
    for sloupec in range(tabul.shape[1]):
        tabul2=tabul.iloc[:,[sloupec]].copy()
        tabul2.to_csv("sloupec"+str(sloupec+1)+cesta,index=False,encoding="utf-8")
        print("Vytvoren "+"sloupec"+str(sloupec+1)+cesta)

def pr9(cesta):
    tabul = pandas.read_csv(cesta,encoding="utf-8")
    while True:
        volba = input("Vypsat: \n1-celou tabulku\n2-Pocet radku a sloupcu\n3-zobrazit po sloupcich\n4-konec\n:")
        if volba == "1":
            print(tabul)
        elif volba == "2":
            print(f"Pocet radku:{tabul.shape[0]}\nPocet sloupcu:{tabul.shape[1]}")
        elif volba == "3":
            for sloupec in range(tabul.shape[1]):
                tabul2=tabul.iloc[:,[sloupec]].copy()
                print(tabul2)
        elif volba == "4":
            break
        else:
            print("Spatna volba")
#pr9("mesta.csv")

def pr10():
    tabul = pandas.read_csv("mesta_cr_100.csv",encoding="utf-8")
    prumer = tabul["Pocet_Obyvatel"].mean()
    print("Prumerny pocet obyvatel: ",prumer)
    radky = tabul.shape
    for i in range(radky[0]):
        hodnota= tabul.iloc[i,3]
        if hodnota>prumer:
            print(tabul.iloc[i,2],tabul.iloc[i,1], tabul.iloc[i,3])
#pr10()

def pr11(cesta):
    tabulka = pandas.read_csv(cesta,encoding="utf-8")
    tabulka = tabulka[["Kraj","Mesto","Pocet_Obyvatel"]].copy()
    tabulka = tabulka.sort_values(by=["Kraj","Pocet_Obyvatel"], ascending=[True,False]) # pyright: ignore
    print(tabulka)
    tabulka.to_csv("sorted"+cesta,index=False,encoding="utf-8")
#pr11("mesta_cr_100.csv")

def pr12(cesta):
    tabulka = pandas.read_csv(cesta,encoding="utf-8")
    tabulka["hustota"] = round(tabulka["Pocet_Obyvatel"]/tabulka["Rozloha_km2"],1)
    def kategorii(pocet):
        if pocet>=100000:
            return "Velke mesto"
        if pocet >= 20000:
            return "Stredni mesto"
        return "Male mesto"
    tabulka["kategorie"] = tabulka["Pocet_Obyvatel"].apply(kategorii)
    tabulka["kategorie"] = pandas.cut(
        tabulka["Pocet_Obyvatel"],
        bins=[0, 20000, 100000, float("inf")],
        labels=["Male mesto", "Stredni mesto", "Velke mesto"],
        right=False,
    )
    print(tabulka.head(10))
    tabulka.to_csv("hustota"+cesta,index=False,encoding="utf-8-sig")

#pr12("mesta_cr_100.csv")

def pr13(cesta):
    tabulka = pandas.read_csv(cesta,encoding="utf-8")
    tabulka = tabulka[["název","cena","prodáno"]]
    tabulka["trzby"] = tabulka["cena"] * tabulka["prodáno"]
    tabulka["hodnocení_prodeje"] = pandas.cut(
        tabulka["prodáno"],
        bins=[0,50,200,float("inf")],
        labels=["slabe","dobre","bestseller"],
        right=False,
    )
    tabulka = tabulka.sort_values(by=["prodáno"],ascending=False) # pyright: ignore
    print(tabulka)
    ulozit = input("Chcete data ulozit? (Y/n):\n")
    if ulozit in ["n","N"]:
        return
    nazev = input("Zadejte nazev souboru:\n")
    tabulka.to_csv(nazev if nazev.endswith(".csv") else nazev + ".csv")
    print("Tabulka ulozena")
pr13("knihy.csv")
