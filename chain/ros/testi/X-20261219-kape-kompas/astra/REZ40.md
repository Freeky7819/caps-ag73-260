# Šestnajst profilov za vse 40-kape

Naj bo X poljubna 40-kapa v F₃⁵. **Vsaj ena od njenih 121 smeri ima enega od naslednjih profilov**, pri čemer ravni uredimo padajoče.

| Največji nivo a | Drugi nivo b | Tretji nivo |
|---:|---|---:|
| 20 | 16, 17, 18, 19, 20 | 20−b |
| 19 | 15, 16, 17, 18, 19 | 21−b |
| 18 | 15, 16, 17, 18 | 22−b |
| 17 | 16, 17 | 23−b |

V isti smeri je torej a≥17, b≥15 in c≤7. To je močnejša informacija za razvrščanje kot zgolj obstoj 17 ali več točk v hiperravnini. Slednjega so za 40-kape s kvadratno formo dokazale [Sence](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261219-kape-sence/znotraj/REZULTATI.md). Dokaz tukaj uporablja le meji 9 v treh in 20 v štirih razsežnostih iz [MEJA](MEJA.md). Ne potrebuje klasifikacije 4-kap, 5-kap, geometrije iz C++ ali domneve o sedmih razsežnostih.

    python -I -S -B -X utf8 rez40.py

[Overitelj](rez40.py), [dve ceni](rez40.json) in [izpis](rezultati/rez40.txt). Prvi del obnovi 18 kritičnih profilov po dveh momentih. Nato je v prvi veji 4.826 mrež z največjo ceno −416.509.616, v drugi 2.461 z največjo ceno −10.744.708.830.

## Dokaz

Označimo z v(p) in h(p) polinoma iz [MEJA](MEJA.md). Po vseh 121 smereh je vsota v enaka 40·203/2 in vsota h enaka 40·(243−40²). Od vsakega para vrednosti odštejemo par za najbolj uravnotežen profil (14,13,13). Vsi ostali imajo pozitivno prvo razliko. Zato je razmerje vsot teh razlik uteženo povprečje razmerij na manj uravnoteženih smereh. Vsaj ena doseže razmerje kvečjemu enako skupnemu. Funkcija `meja.critical` s celoštevilskim primerjanjem dobi 16 profilov tabele in še (16,16,8) ter (20,15,5).

1. Če manjka 17 profilov razen (16,16,8), se mora pojaviti t=(16,16,8). Prva cena da protislovje. Ostane torej zahteva po vsaj enem izmed 17.
2. Če manjka 16 profilov tabele, se mora po prvi veji pojaviti t=(20,15,5). Druga cena dovoli tudi (16,16,8) med prečnimi smermi in spet da protislovje.

To ne prepoveduje posameznih odstranjenih profilov. Zagotavlja izbiro ene smeri na krajšem seznamu.

## Ceni

Uporabimo isti način obračuna kot v [PETRR](PETRR.md), razsežnost manj. V vsaki smeri s predpisanim t so trije nivoji s kapami v F₃⁴. Okoli te smeri je 40 šopov. Prvo vrstico x uredimo, za drugo y vzamemo obe možni orientaciji do cikličnega premika in za tretjo z vse permutacije. Premik, predznak in strig druge koordinate omogočajo to normalizacijo. Vse celice imajo med nič in devet točk. Za vsako od štirih smeri šopa preverimo vsote nivojev do 20 in odsotnost izključenih profilov.

Cena šopa je vsota lokalnih cen za **vse** njegove smeri s profilom t. Pri dveh enako velikih nivojih dodamo obe njuni ureditvi. Vrstni red druge koordinate znotraj pogleda se lahko za vsak šop izbere posebej. Ne vpliva na ceno, saj v vsakem pogledu sledimo afinim točkam in pogojem z ničelno vsoto.

Prvih šest členov sta momenta `meja.entries` v štirih razsežnostih na vsaki od treh vrstic. Sedmi je

    120 Σ_{i+j+k=0} xᵢ yⱼ zₖ − 39 t₀t₁t₂.

Povprečja so nič. Pri mešanem členu je vsota izbrane trojice vedno neničelna in jo anihilira 13 od 40 normal. Sledijo tri cene za vsako od devetih u s Σuᵢtᵢ=1. Za točko p=ΣuᵢSᵢ iz vsot plasti Sᵢ naj bo njena plast velikosti n, odčitek h, velikost celice na tem odčitku k. Drugi vrstici poimenujmo y,z. Potem vzamemo

    F = 40k − 13n
    A = 120 binom(k,2) − 12 binom(n,2) − (n−1)F
    J = 40 Σⱼ yⱼ z₋ₕ₋ⱼ − 13|y||z|.

Povprečje F je 27-kratnik incidence točke, pri A je to 27-kratnik števila sekant v njeni plasti, pri J pa 27-kratnik števila mešanih parov s vsoto −p. Za A primerjamo število normal, ki so nič na obeh razlikah od p. Za neodvisni razliki jih je 4, za kolinearni 13. Če je p sama v kapi, člen z (n−1)F odpravi pare s p. Zato so vse tri vrste povprečij nenegativne.

Uteži po prvih sedmih enačbah so nenegativne. Vsaka označena smer v pravem objektu nastopi v vseh svojih 40 šopih, zato je celotna vsota cen nenegativna. Strogo negativne zgornje meje v obeh vejah dokazujejo trditev. Numerično iskanje uteži ni del overitve.

## Uporaba

Pri razvrstitvi tako odpade celotno sidranje v 16-kapi s profilom (16,16,8), ki bi zahtevalo obravnavo 748 tipov v F₃⁴. Za velikosti 17, 18, 19, 20 jih je skupaj 165. V tej rundi sem izčrpni pregled s sidrom 16 začel, nato ga po 224 blokih zaradi prve cene ustavil. Noben delni seznam iz tega pregleda ni vhod dokaza.
