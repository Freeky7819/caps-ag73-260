# Dve smeri s po dvema prerezoma 41

**Lema.** Naj bo K kapa v F₃⁶ s 99 ali 100 točkami in naj ima z vsako 112-kapo največ 83 skupnih točk. Tedaj ima kvečjemu ena smer profil (41,41,|K|−82). Trditev se nanaša na smeri z obema največjima slojema velikosti **točno** 41.

## Vhodi

Potrebujemo meje 9, 20, 45 za razsežnosti 3, 4, 5 in pokritje za 41-kape v F₃⁵. Uporabljamo iste klasifikacijske vhode kot v [SESTAVA §1](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/SESTAVA.md), med njimi Thackeray, izrek 6.3 in tabela 2 s pripadajočo računsko prilogo. [modeli.py](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/modeli.py) da iz 9.033 zapisov 278 predstavnikov. Za 45-kape vzamemo masni pregled iz [MEJA §A](https://github.com/Freeky7819/vmes-lab/blob/85fe36b65a37eeecc9ce946c71bdcfcbc45113d6/ros/testi/X-20261219-kape-kompas/astra/MEJA.md). Za oddaljeno kapo uporabimo sklep [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/OD98.md), da ima med vsemi smermi največ en sloj z vsaj 42 točkami. Tukajšnji programi teh zunanjih vhodov ne ponavljajo.

## 1. V vsaki taki smeri lahko izberemo 41-kapo, ki se ne dopolni do 45

Recimo, da sta obe 41-kapi v 45-kapah P,Q. Neodvisni premiki P in Q so dovoljeni, ker se prenesejo na premik in strig celotnega prostora. Tretji sloj mora ležati zunaj množice vseh −x−y za x,y iz preostalih delov P,Q. Iščemo vsaj 17 prostih mest po osmih izbrisih.

[osem.py](osem.py) ponovi 3.936 okvirjev s po 22·22 izbirami. Za vsako mesto razvrsti predstavitve v dvodelnem grafu s stranema P in Q. Robovi za isto mesto so paroma disjunktni. V 22 zrcalnih primerih je prostih 22 mest, zasedena imajo vsaj devet predstavitev. Program preveri zrcalnost in neposredno preveri, da je sam prosti del kapa. Po osmih izbrisih ostane isti. Polna P,Q in ta del dajo 112-kapo, ki vsebuje K.

Pri vseh preostalih parih program preveri, da število prostih mest minus število izbrisov do vključno osmih ne doseže 9. To da pri osmih največ 16. Zadošča naslednji razvejitveni postopek, prirejen po OD98 §1.

* Hranimo zahtevani dodatni pribitek `need` do 9 in preostali proračun `left`. V začetku odštejemo že prosta mesta. Mesto z več kot `left` predstavitvami izpustimo, ker ga ob preostalih izbrisih ni mogoče izprazniti.
* Iz čim več seznamov vzamemo po en rob, pri čemer so izbrani robovi disjunktni. Vsak zadeti seznam stane vsaj en lasten izbris, če ga izpraznimo. Če je seznamov brez izbranega roba manj kot zahtevani pribitek, lahko zaključimo.
* Sicer izberemo najzgodnejši seznam, ki ga bo dejanski izbor izpraznil. Poskusimo vsak indeks, pri katerem še ostane dovolj seznamov. Pri d robovih zaračunamo d izbrisov in dobimo eno mesto. V poznejših seznamih odpišemo vse robove, ki se dotikajo **kateregakoli** krajišča teh d robov. To je sprostitev. Vsak dejanski izbor mora porabiti vsaj po eno krajišče na rob, drugo lahko za preostanek tudi ostane med njegovimi načrtovanimi izbrisi. Nadaljujemo s proračunom `left−d`, ciljem `need+d−1` in ga zmanjšamo še za vsa dodatna prosta mesta. Če je bil dejanski izbor uspešen, je uspešna vsaj ena od vej.

[Izpis](rezultati/osem.txt) vsebuje 1.905.002 nezrcalna para in 444.531.020 vozlišč.

## 2. Izberimo oba posebna prereza hkrati

Privzemimo dve smeri. Za prvo vrstico in prvi stolpec izberemo 41-kapi iz §1. Druga vrstica in drugi stolpec imata po 41 točk. Oznake so

    a b c
    d e f
    g h i

Črke pomenijo velikosti, velike črke ustrezne množice v F₃⁴. Vsak od štirih prerezov z 41 točkami ima na svojih treh celicah enega od 26 profilov, ki jih [dva_para.py](dva_para.py) izračuna iz vseh modelov. Na vsaki diagonali po modulu tri je skupaj največ 45 točk. Pri 41 tam znova zahtevamo enega od teh profilov. Po OD98 je med vsemi šestimi diagonalami največ ena z vsaj 42 točkami.

Iz a,b,d,e dobimo c=41−a−b, g=41−a−d, f=41−d−e, h=41−b−e in i=|K|−164+a+b+d+e. Pregled vseh oblik, tudi s prvotno ničelnimi vogali, da pri 99 skupaj 503 in pri 100 skupaj 680 možnosti. Vsak od a,b,d,e je vsaj 10. Zato prva skupna celica afino razpenja F₃⁴.

Za vsak model izračunamo prosta mesta za dodatne točke. Odložimo ga samo, če z dodatki izrecno preverimo 45-kapo. Ostane 42 modelov. Pri vsakem možnem skupnem prerezu velikosti vsaj 10 uporabimo [stik.py](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/stik.py) in njegove odvisnosti, znižamo prag in sprejmemo le te modele. Enakost skupnih celic se potrdi z afino preslikavo. Po strigu preostalih dveh celic na vsaki osi v nasprotnih smereh ter po morebitni zamenjavi ostane kanonični par. Striga sta neodvisna. Stabilizator skupne celice deluje na obeh oseh hkrati. Na levi zadošča po en predstavnik orbite, na desni obdržimo celotno unijo orbit. Pred uporabo omejitev vrnemo obe orientaciji vsake osi.

## 3. Kaj še dovoljuje ista postavitev

Začetni bazeni možnosti za E,F,H,I so komplementi množic −C−G, −B−G, −C−D, −B−D. Pri parih EF, EH, EI, FH, FI, HI prepoved tretje točke prihaja iz D, B, A, A, C, G. Preverimo tudi vse premice znotraj ene celice.

Na vsaki globini izberemo celico z najmanjšo razliko r med številom možnosti in številom še potrebnih točk. Če je r negativen, je veja nemogoča. V prvih r+1 možnostih mora biti vsaj ena izbrana. Poskusimo vsak prvi zadetek in pri njem odpišemo prejšnje možnosti. Ko dodamo točko, odstranimo prepovedane v vseh štirih celicah.

Prva rešitev je samo predlog za iskanje 112-kape. V vseh 364 smereh preštejemo sloje velikosti največ 22, za predlog vzamemo točke na natanko enajstih takih slojih. **Vsako predlagano množico posebej preverimo**, najprej velikost 112 in nato pri vsakem paru odsotnost tretje točke. Vsak neuspeh šteje kot odprta veja.

Ob uspehu znova začnemo na isti postavitvi s prvotnimi možnostmi. Tokrat mora ostati vsaj n−83 točk zunaj preverjene 112-kape, kjer je n velikost cele kape. Odštejemo že zagotovljene zunanje točke obeh osi. V vsaki od štirih preostalih celic lahko zunaj vzamemo največ minimum med številom še potrebnih in številom preostalih zunanjih mest. Tako hkrati preverimo **vse** druge dopolnitve iste postavitve, tudi če bi prva pripadala bližnjemu primeru.

| n | Pari po izbiri orientacij in oblik | Vozlišča | Ponovni začetki s preverjeno pričo | Odprto |
|---:|---:|---:|---:|---:|
| 99 | 135.529 | 259.639.799 | 4.869 | 0 |
| 100 | 148.857 | 182.605.759 | 3.964 | 0 |

## Ponovitev

Iz tega imenika s sosednjimi mapami iz #267 in #268 v navedenih različicah. V okolju ponovitve sta bila NumPy 2.2.6 in Numba 0.62.1. Izračun je celoštevilski. V prvem ukazu je 3 število niti, brez argumenta teče z eno nitjo.

```sh
python -B -X utf8 osem.py 3
python -B -X utf8 dva_para.py
```

[Drugi izpis](rezultati/dva_para.txt) · [Uporaba pri 262](ROB262.md).
