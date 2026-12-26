# Skupen presek dveh 40-kap v F₃⁶

V [MODELI40](MODELI40.md) imamo seznam 6.326 predstavnikov 40-kap v F₃⁵. Za namene tega koraka zadošča pokritje vseh afinih razredov, dovoljene bi bile tudi ponovitve. Dve taki kapi v različnih nevzporednih hiperravninah imata v skupni 4-ravnini isti presek z opazovano množico. Za vsako možnost z vsaj 16 skupnimi točkami izračunamo oba sosednja nivoja **glede na isto stvarno razporeditev skupnih točk**.

## Preverljivi vhod

    python -I -S -B -X utf8 poravnave40.py

[Overitelj](poravnave40.py), [predloge](poravnave40.json), [preslikave](poravnave40.xz), [izpis](rezultati/poravnave40.txt). Zadošča Python 3.10+ s standardno knjižnico in podporo za `lzma`. Primerjavo celotnega seznama modelov s klasifikacijo v MODELI40 izvedemo posebej. Predloge s 16, 17, 18 in 19 točkami izhajajo iz [tabel Senc](https://github.com/Freeky7819/vmes-lab/tree/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/rezultati) za [QQ40](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/QQ40.md). Za 20 uporabimo dopolnitev predstavnika z 19 točkami. Popolnosti teh tabel pri poravnavanju ne predpostavimo. Vsaka potrebna slika se v potrdilu izrecno identificira z eno predlogo.

## Način zapisa

Točko predstavlja število Σ xᵢ3ⁱ z i od 0 naprej. Za model v vrstnem redu [modeli40.json](modeli40.json) vzamemo vse neničelne normale d v naraščajočem vrstnem redu z d<−d v tej številski oznaki. Nivoje beremo v vrstnem redu 0,1,2. V vseh treh izpustimo koordinato, ki ustreza prvi neničelni koordinati normale. Skupaj z odčitkom je to obrnljiva linearna sprememba koordinat.

Pri vsakem nivoju z vsaj 16 točkami preberemo po dekompresiji datoteke XZ natanko sedem bajtov v obliki `<H5B`. Prvi dve mesti sta indeks j predloge od nič naprej, ostale vrednosti so slike 0,e₀,e₁,e₂,e₃ za eno afino preslikavo g. Overitelj preveri obrnljivost linearnega dela in enakost celotne slike izbranega nivoja s predlogo j. Nato uporabi **isti g** še na obeh drugih nivojih. Uredi ju po velikosti, ob enakosti hrani obe možnosti. Dvojnike odstrani z enakostjo točkovnih seznamov. Preveri tudi, da za zadnjim zapisom nič ne ostane.

| Velikost preseka | Predloge | Pojavitve | Različni zapisi sosednjih nivojev |
|---:|---:|---:|---:|
|16|748|295.770|381.980|
|17|143|117.822|110.376|
|18|20|100.048|97.011|
|19|1|2.781|2.743|
|20|1|706|792|

Več zapisov kot pojavitev je mogoče, ker pri izenačenju zapišemo obe orientaciji. Od 913 predlog ostanejo prazne štiri s 16 točkami. Posledico obravnava [ŠTIRJE16](STIRJE16.md).

## Zakaj se osi lahko srečata le pri isti predlogi

Za nobeni dve predlogi iste velikosti ni afine preslikave ene na drugo. Najprej razdelimo po afino invariantni multimnožici števila sekant. Znotraj skupine to preverimo z naštevanjem vseh slik afinega okvira iz [lice18.transforms](lice18.py) in [stici.affine](stici.py). Za predlogo z vsaj 16 točkami okvir obstaja, saj ima kapa v F₃³ največ devet točk. Isti postopek tvori celotno grupo avtomorfizmov vsake predloge. Preverimo tudi vsako njeno permutacijo na vseh 81 točkah.

Zato se vsak par osi, ki se dejansko sreča na skupni množici x, po poravnavanju obeh pojavi pri isti predlogi j. Ostane izbira avtomorfizma te predloge in neodvisnih strigov v obeh smereh. Za ponovljivost overitelj izpiše SHA-256 združenega besedilnega vhoda vseh 913 blokov, z vrstičnimi konci LF. Enak je pri prvotni iskalni izdelavi in pri tej neodvisni obnovi iz potrdila.
