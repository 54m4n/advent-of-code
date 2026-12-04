# day02 - szivas

Na ez a resz borzalmasan favago modszerrel lett megoldva es gagyin is de leszarom.

## Feladat:
Kihozni az inputbol a maximumot, vagyis, hogy a leheto legnagyobb "koltseggel" haladjon a robot. 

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
|dist||5||17||5||5||-1||count*const-(kovetkezo
|defaultdist|6||18||6||6||0||0|
|count|1||1||1||1||-1|||



