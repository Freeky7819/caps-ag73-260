# Vsaj 23 ali 33 smeri I pri 261 točkah

**Trditev ob vhodih [SREDISCE_I](SREDISCE_I.md) in polnem OZKI100.** Naj bo I=(100,99,62) prvi profil 261-kape v F₃⁷ glede na [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md). Vseh smeri I je vsaj **23**. Če ima pri katerikoli od njih sloj Y velikosti 99 neničelno vsoto točk T, je vseh smeri I vsaj **33**. Pri 23 do 32 smereh zato za vsako velja T=0. Za tri take smeri na isti projektivni premici dobimo spodaj le 21 številskih možnosti za celotno mrežo.

## 1. Dve ceni

Po [SREDISCE_I](SREDISCE_I.md) pri vsakem I velja DD. Ohranimo vse vhode in definicije iz [PRVI_I261](PRVI_I261.md), posebej polni OZKI100 za `single`. V [overitelju](frekvence_i.py) sta prvi dve vrstici velikosti 100 in 99. Za smer e vrste I skozi 364 snopov štejemo n=1+364u, kjer je u število drugih smeri I v tekočem snopu. Povprečje n je število vseh smeri I, ne glede na vsote T pri drugih pogledih.

* Če je T=0, lahko odstranimo vsako mrežo z y₁≠y₂ po modulu 3. Vsaki preostali dodamo ceno 22−n.
* Če je T≠0, obdržimo vse mreže DD. Ker ima T ničelni odčitek v 121 smereh, ima člen 121−L(T) povprečje nič. Dodamo še 32−n.

Ostale cene so sedem momentov, omejitve za oddaljena sloja, F, G, R in ker iz [SKUPAJ_KJ §2](SKUPAJ_KJ.md). Funkcija `secants` računa R z odštetimi pari s krajiščem v označeni točki. V obeh vejah program preveri strogo negativnost vsake cene ob predpostavljeni zgornji meji. Predpostavki sta zato nemogoči. Pri obeh vejah je pregledanih 3.453.384 osnovnih mrež.

| Veja | Dopustne mreže | Največja cena | Sklep |
|---|---:|---:|---:|
| T=0 | 1.164.758 | −324.393 | ≥23 |
| T≠0 | 3.426.503 | −725.101 | ≥33 |

Ta sklep ne predpostavlja poznejših splošnih prepovedi pri 261. Števili 23 in 33 sta spodnji meji brez trditve o ostrini.

## 2. Ko je vsota Y enaka nič, se poravnajo tudi izhodišča

Smer I predstavimo z enolično afino funkcijo e, pri kateri imajo Y,Z,X odčitke 0,1,−1. Seštevamo po vseh 261 točkah. V F₃ velja Σe=1 in Σe²=0. Pri celih predstavnikih 0,1,−1 je Σe³=62−100=−38. Če je T=0, je vsota **vsake** afine funkcije f na Y enaka nič v F₃, ker je 99 deljivo s tri. Za dve taki smeri e,f zato dobimo

    Σe²f = Σf − Σ_{Y_e} f = 1,     Σef² = 1     v F₃.

Za vsako celo število je kub modulo 9 enak kubu njegovega predstavnika modulo 3. Zato Σ(e−f)³≡0 mod 9. V četrti smeri e−f sta velikosti nivojev 1 in −1 enaki modulo 9. Ta pogoj velja že za par.

Naj bo zdaj tudi g tretja smer I s T=0 na isti projektivni premici. Na linearnih delih imajo e,f,g vsi vrednost 1 na vsoti točk kape. Preostala smer e−f ima vrednost nič. Zato je g=h+k, kjer je h=−e−f in k konstanta. Po razvoju kuba

    Σh³ ≡ 76−3(1+1) = 70 ≡ −38 ≡ Σg³     modulo 9.

Po drugi strani Σh=1 in 0=Σg²=Σh²+2k v F₃. Sledi Σh²=k. V razvoju Σ(g³−h³) je člen 261k³ deljiv z devet. Preostanek je 3kΣh²+3k²Σh≡6k² mod 9. To prisili k=0. Tako velja **e+f+g=0 kot afine funkcije**, skupaj s konstantnimi členi.

## 3. Mreža treh smeri

Označimo z Mᵢⱼ število točk kape z e=i in f=j. Smer g=−e−f ima iste velikosti nivojev s=(99,62,100). Naj bo d profil e−f v vrstnem redu odčitkov 0,1,2. S seštevanjem štirih premic skozi celico dobimo

    3 Mᵢⱼ = sᵢ + sⱼ + s_{−i−j} + d_{i−j} − 261.

Za i≠j so prvi trije indeksi različni. Zato je na vsaki stranski ciklični diagonali število konstantno. Smeri e in f po potrebi zamenjamo. Za a≥b je mreža oblike

    37+c    b      a
     a      c      b
     b      a     38+c

Tu je a+b+c=62. Iz zgornje meje 45 sledi 0≤c≤7. Iz vsote na Y dobimo a≡b mod 3. Pri a≥37 bi bila 3a≥111, torej bi moral biti (a,a,a) podprofil (45,45,22) ali (40,36,36), kar je nemogoče. Velja a≤36. Četrta smer ima nivoje (75+3c,3a,3b), vsi trije imajo isti ostanek modulo 9. [Kratek izračun](tri_i.py) našteje 21 aritmetičnih možnosti za (a,b,c) in 15 urejenih profilov četrte smeri. To ne zatrjuje izvedljivosti katere od teh mrež ali obstoja take trojice smeri.

## Ponovitev

Iz imenika V, po ukazih iz SREDISCE_I in z dodatki iz te veje

```sh
python -I -S -B -X utf8 frekvence_i.py
python -I -S -B -X utf8 tri_i.py
```

[Izpis cen](rezultati/frekvence_i.txt) in [vseh 21 možnosti](rezultati/tri_i.txt). Koraka uporabljata Python in cela števila. Trditev pri 261 točkah prispeva le nujne pogoje za še odprto mejo 260.
