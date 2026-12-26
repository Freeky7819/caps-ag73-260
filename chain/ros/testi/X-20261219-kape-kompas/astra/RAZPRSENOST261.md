# Razpršenost incidenc in vsota točk 261-kape

**Trditev ob vhodih spodaj.** Morebitna 261-kapa K v F₃⁷ bi imela **S=Σₓ∈K x ≠ 0**. Na 729 od 1.093 projektivnih smeri bi bili ostanki treh nivojev modulo tri vsi različni, na preostalih 364 vsi enaki.

[Potrdilo](razprsenost261.json) · [overitelj](razprsenost261.py) · [izpis](rezultati/razprsenost261.txt)

    python -I -S -B -X utf8 razprsenost261.py

Začetni vhod je [VRH6_261](VRH6_261.md) z vsemi izrecnimi vhodi za **prvi H**, tudi [PRAG105](PRAG105.md), SKUPAJ_KJ, PRVI_I in [OBE_SREDISCI Senc](https://github.com/Freeky7819/vmes-lab/blob/081bb0bb38942789e68ab6d0fa75b615e3d1f50c/ros/testi/X-20261220-kape-smeri-261/OBE_SREDISCI.md). Torej obstaja vsaj ena smer profila H=(100,100,61) in v vsaki taki smeri sta obe 100-kapi oddaljeni. Uporabljamo **polni** [OZKI100](OZKI100.md) in ostale nizkodimenzionalne vhode iz [VERIGA261](VERIGA261.md), vključno s tam imenovanimi izčrpnimi izračuni C++. Splošnih prepovedi potrebujemo samo 137 iz začetka [OBROBJE261](OBROBJE261.md), brez dodatnih 64. Iz frekvenc Senc ne jemljemo številske omejitve za h.

## Nova neenakost

Pišimo N=261, c=61, E za množico vseh smeri tipa H in h=|E|. Pri e∈E je Zₑ množica točk K na malem nivoju. Na vsaki točki x kape vzamemo celo število

    D(x) = Σ_{e∈E} (N [x∈Zₑ] − c).

Vsota D po K je nič. Za **vse** projektivne smeri f in vse tri njihove nivoje j označimo točke K na nivoju s K_{f,j}, velikost s s_{f,j}. Uvedemo

    A(e,f,j) = N |Zₑ ∩ K_{f,j}| − c s_{f,j},
    L(f,j) = Σ_{e∈E} A(e,f,j) = Σ_{x∈K_{f,j}} D(x),
    G = Σ_{f∈E} L(f, mali).

Z množenjem D(x) z lastno definicijo in seštevanjem dobimo Σₓ D(x)²=N G. V vsoti Σ_{f,j} L(f,j)² se diagonalni členi pojavijo 1.093-krat, različni točki pa sta skupaj na nivoju za 364 smeri. Ker je ΣₓD(x)=0, je to natanko **729 N G**.

Vsakemu urejenemu profilu t priredimo tri cela števila β, po eno za vsako velikost nivoja. Enako velikima nivojema priredimo enako število. Pri profilu, ki ga ni v potrdilu, so vse tri vrednosti nič. Tako je β(f,j) določena samo s profilom f in velikostjo j-tega nivoja, ne glede na osnovno smer e. Zdaj

    T = 2 Σ_{f,j} β(f,j) L(f,j) − h Σ_{f,j} β(f,j)²,
    729 N G − h T = Σ_{f,j} (L(f,j) − h β(f,j))² ≥ 0.

Če je h≥k>0, velja **729 N G − k T ≥ 0**. Za T≥0 to sledi iz zadnje vrstice. Za T<0 uporabimo G≥0. Ta korak omogoča en sam pregled za ves interval vrednosti h. Ocena izkorišča tudi ravni v smereh f, katerih profil sploh ni H.

## Račun iz ene mreže

Pri vsaki e∈E je 364 projektivnih premic skozi e. Vsaka druga smer f se pojavi na natanko eni. Za premico skozi e označuje P preostale tri smeri in

    F(e,f) = Σ_j (2 β(f,j) A(e,f,j) − β(f,j)²),
    n = 1 + 364 |P ∩ E|,
    g = c(N−c) + 364 Σ_{f∈P∩E} A(e,f,mali),
    t = F(e,e) + 364 Σ_{f∈P} F(e,f).

Pri f=e so A po vrsti −6.100, −6.100, 12.200. Povprečje n po 364 premicah je pri vsakem e enako h. **Šele po seštevanju povprečij po vseh e** dobimo G in T iz g in t. Tako imata `gramz` = g in `price` = 729 N g − k t nenegativno celotno vsoto. Nikjer ne zahtevamo nenegativnosti g ali te cene za posamezen e. Pri izpodbijanem intervalu [k,u] smemo dodati še `hlo` = n−k in `hhi` = u−n.

Pri osnovni smeri izberemo skupne koordinate s seštevkom izhodišč nič. Na mreži z vrsticami x,y,z so ravni v smeri j po stolpcih i

    xᵢ + y_{i+j} + z_{i−j},      i,j ∈ F₃.

Tretji seštevanec je natančno velikost preseka z Zₑ. Vrstico x uredimo z odmikom in predznakom. Za y ostane odmik, torej pri treh različnih številih dve možnosti, sicer ena. Za z obdržimo vse permutacije. To je [trije263.full_rows](trije263.py). Pri X in Y je drugi največji števec največ 41 po OD98. Tudi pri prečnem H to zahtevamo za obe 100-kapi. Pri prečnem nivoju nad 100 uporabimo [NAD101](NAD101.md) in pravilo `fits6` iz [MEJA](MEJA.md) za profile 112-kape in ene dovoljene izjeme. Pri S=0 je nujno

    d = x₁−x₂ + y₁−y₂ + z₁−z₂ = 0 v F₃.

## Druge cene in zapis

Za vrstico velikosti a pišimo V za vsoto kvadratov treh števcev minus vsoto treh produktov po parih. W je produkt treh izrazov 3xᵢ−a. Enakostne cene `=v` in `=h` so 364 V−a(729−a)/2 in 364 W−a(729−a²). Mešana `=cross` je 1.092 Σ_{i+j+k=0} xᵢ yⱼ zₖ − 363 |X| |Y| |Z|. Povprečja so nič po momentnih identitetah v [MEJA](MEJA.md). Pogoj o največ eni hiperravnini z nivojem vsaj 42 iz OD98 da `big` = 1−364[max≥42]. Iz OZKI100 dobimo `single` = 1−364[41 je v vrstici] in šibkejšo `dupl` za dvakratno 41.

Velikosti vrstic imajo ostanek 1. Težišče P je zato kar vsota točk vrstice in njegov odčitek je x₁−x₂. Označimo P ali, pri poznejši uporabi, P+iS. Pri odčitku te točke na nivoju s števcem p in velikosti a imajo izrazi

    U = 364p−121a,
    R = 1.092 binom(p,2) − 120 binom(a,2) − (a−1) U,
    J = 364 Σ_{l+m=−odčitek} y_l z_m − 121 |Y| |Z|

po povprečenju vrednosti 243-krat indikator pripadnosti, število sekant skozi točko oziroma število parov iz drugih dveh vrstic s predpisano tretjo točko, vse tri s faktorjem 243. To sledi iz 364, 121 in 40 normal, ki izničijo 0, eno ali dve neodvisni razliki. Z oznakami `u,r,j` vzamemo 243−U, ⌊a/2⌋(243−U)−R in min(|Y|,|Z|)(243−U)−J. Pri označeni točki v X sta oba števca parov nič. Pri drugih vrsticah uporabimo ciklično menjavo. Koeficienti kombinacije J in j se v programu združijo.

Za odčitke treh kvadratnih form uporabimo a−x_{x₁−x₂} v F₃ za vsako vrstico pri lastnem težišču. Vsaka linearna kombinacija je spet kvadratna forma. Njeno ceno skupaj z energijami vseh treh vrstic na ničlah preverjamo po [VRH5_261](VRH5_261.md), vključno z [DEVET261](DEVET261.md). Vsak zapis v potrdilu vsebuje število mrež, prag, slovar uteži, seznam β in tabelo form. Samo cene z začetnim enačajem imajo proste predznake v slovarju. Za vsako vrstico tabele form overitelj posebej preveri minimum po vseh tipih.

## Rezultat

| h ob predpostavki S=0 | Mrež | Največja skupna cena ene mreže |
|---|---:|---:|
| 1–44 | 1.100.459 | −64.408.029.360.739.810.883.261 |
| 45–1.093 | 1.100.459 | −68.484.453.880.709.315.761.323 |

Oba maksimuma sta strogo negativna, kar nasprotuje nenegativnosti celotne vsote. Ker h≥1, je S≠0. Normalo, ki izniči S, ima 364 projektivnih smeri. Ker je N deljiv s tri, je to natanko primer treh enakih ostankov. V vseh drugih smereh so ostanki različni.

**Izvor.** [FREKVENCE_H Senc](https://github.com/Freeky7819/vmes-lab/blob/3214e19612ea509a16886e1a33e3a2c9854ac541/ros/testi/X-20261220-kape-smeri-261/FREKVENCE_H.md) in prejšnji KRATEK_ROB uporabljata g. Tu smo od g prešli na L po vseh nivojih in smereh, uvedli β ter dobili novo, z mrežami preverljivo posledico Parsevalove identitete. Iskanje je uporabilo stožčasto optimizacijo, zaokrožitev β in nov linearni izračun. Dokaz uporablja le konkretna cela števila.
