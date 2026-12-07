# day02 - szivas

Na ez a resz borzalmasan favago modszerrel lett megoldva es gagyin is de leszarom.
Kurvajo volt, koszi Bence a logikai helpet :)

## Feladat:
Kihozni az inputbol a maximumot, vagyis, hogy a leheto legnagyobb "koltseggel" haladjon a robot, vagyis mindig a leghosszab utat kelljen megtennie a kovetkezo betuig. 

## Ratyisztani megoldas:
Ez ugy erheto el, ha az inputot "ujrarendezzuk" koltseg szerint csokkeno sorrendben, ez talalhato az ```ujsorrend``` nevu tombben.
```python
ujsorrend=["r","v","b","g","y","o"]
```

Emlekeztetoul a robot haladasi sorrendje: ```roygbv```

A peldaban szereplo ```rvvvbg``` mintaadatra amelynek eredmenye ```33```, keszitettem szegyen szemre egy seged-tablazatot (repoban fuggvenyekkel egyutt fentvan), hogy lassam vizualisan, hogyan fugg ossze az index az ertekek kozti tavolsaggal.

|char|r||v||b||g||y||o|szamolas|
|-|-|-|-|-|-|-|-|-|-|-|-|-|
|index|0||1||2||3||4||5|listaelem sorszama, adott|
|count|1||3||1||1||0||0|listaelem, adott|
|dist||5||17||5||5||-1||count*const-(kovetkezoElemindex-aktualisElemindex)
|defaultdist|6||18||6||6||0||0|count*const
|kul|1||1||1||1||-1|||dist-defaultdist

Tehat lenyegeben mi tortenik?
Osszevetem az aktualis elem indexet (ez mutatja a tavolsag egyik aranyat) azzal, hogy alapbol milyen tavolsagra lenne ha default 6 lenne, es az igy keletkezett esetleges kulonbseget osszeadom a vegen.
Na ez jol tul lett bonyolitva.

## Kod magyarazat:
meghatarozzuk egy listaban az uj koltsegsorrendet
```python
ujsorrend=["r","v","b","g","y","o"]
``` 
a dbszam listaba betesszu, melyik "ujsorrend" ertek hanyszor fordul elo"
```python
for i in range(len(ujsorrend)):
     dbszam.append(ex.count(ujsorrend[i]))
print(dbszam)
```

letrehozunk egy csomo indokolatlan valtozot, hogy jobban ertsuk:

```python
const=6 #konstans ertek arra vonatkozoan, hogy alapbol hany "kort" megy a robot ha ugyanoda kell visszajutnia
dist=0 #tenyleges tavolsag beleszamitva, hogy melyik elem hanyszor marad ki
defaultdist=0 #tenyleges szamitott tavolsag (ez az ami kajakra jo elv)
dif=0 #ezt szerintem hot foloslegesen hagytam itt de mar mindegy
actindex=0 #aktualis elem indexe, leszarom hogy az a ciklusvaltozoval egyenlo, akkoris kulon valtozoba tettem mert kulonben nemertenem a sajat kodomat se
sum=0 #ebben remenykedunk majd, hogy kiirja a vegso jo ertekeet
```
hires neves ciklus:
```python
for i in range(len(dbszam)): #vegigmegyunk azon, mi hanyszor szerepel
    actindex=i #folosleges de ertjuk miertvan
    count=(dbszam[i]) #ahanyszor szerepel az aktualis betu
    dist=count*const-(i+1-actindex) #szamolas indexbol
    defaultdist=count*const #szamolas default tavolsagbol
    kul=abs(defaultdist)-abs(dist) #kulonbseg es azert abs, mert csak pozitiv szamu kulonbseget erzekelunk jelen algo-ban, nincs -1 tavolsag
    print(defaultdist,dist,kul) #kiirjuk hogy fejbe is peldaadaton tudjunk szamolni
    sum=((defaultdist+sum)-kul) #a leglenyegesebb muvelet: az alap 6 distance-val emeljuk az osszdistance erteket ugy, hogy beleszamoljuk azt, hogy hany karakterSZER volt valozas, tehat hany plusz lepest kellett a robotnak megtennie, hogy a kovetkezo megtalalt karakterhez eljusson
```
mondani se kell, kiirjuk:
```python
sum=sum-1 #azert a -1, mert az utolso elem utan nincs distance
print(sum) #ez azert van, hogy tudjuk, mia  faszt kell beirni a submit mezobe :D
```

