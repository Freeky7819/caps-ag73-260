# Dodatek k dokazu za izvedeno kodo

[Predregistrirani dokaz](POKRITJE.md) s commitom f332c585 ostaja
nespremenjen. Tu so podrobnosti filtrov iz izvedbe.

## Katalog

V `razredi.hpp` je za vsako neničelno funkcijo ℓ določen prvi položaj
z neničelnim koeficientom. Ko ga izpustimo, dobimo skupaj z ℓ obrnljivo
linearno spremembo koordinat. Po vseh 242 funkcijah štejemo urejene
profile velikosti za vse tri odmike. Drugič vzamemo samo funkcije s
prvim koeficientom 1 in oba predznaka ter zgradimo dejanske celice.
Kontrola primerja števili za vsak profil, ki ga zahteva vsaj ena os.

Za točko zunaj X je barva število parov v X s to točko kot dopolnilom.
Za točko p v X uporabimo histogram takih števil za dopolnila −p−q,
q v X brez p. Vsak afini izomorfizem ohranja vse te podatke. Ključ
za razvrščanje je le potreben pogoj, na koncu se preveri enakost slik.
Postopek `Frame::maps` izbere eno afino bazo in za vsak nov bazni
element poskusi vse slike izven dosedanje ovojnice. Ovojnici na obeh
straneh poveča z istimi afinimi kombinacijami. Zato dobimo vsako
afino identifikacijo natanko enkrat. Drugi postopek `count_again`
uporablja drugačno izbiro baze, večkratnosti razlik parov in na koncu
neposredno primerjavo X. Ekvivalenca razlik se ohrani, ker se na
razlikah translacijski del odšteje. Reda grup morata biti enaka.

Če je velikost Y neničelna po modulu 3, je njeno težišče v W
enolično. Strig ga lahko na en sam način premakne v ničlo. Enako
velja za Z s spremenjenim predznakom. Če sta obe velikosti deljivi
s 3, velja postopek z vsemi izbirami izhodišča iz POKRITJE.md.
V `reduce_axes` štejemo stabilizator kot število vrnitev v isti
normaliziran par. Pri poznejšem razvoju štejemo še število preslikav
na vsako posamezno sliko, torej tudi na slike, različne od izhodišča.

V `deli.hpp` ostane ena os fiksna, druga se razvije v **vse** slike
modulo strig. Izberemo cenejši vrstni red. Če je fiksiran stolpec,
se pri računanju domen zamenjata vlogi S1 in S2, pred reševanjem
vrnemo prvotno orientacijo. Stabilizatorja fiksne osi dodatno ne
kvocientiramo. Skupina tabel z istimi M₀₀, M₀₁, M₁₀ deli le izračun
domen. Če velikost neke domene ne doseže najmanjše ustrezne kvote
v skupini, odpadejo vse tabele. Sicer preverimo vsako posebej.

Za vsako skupino razreda in profilov računamo tri vrednosti.

1. Surova masa je produkt števila označenih pojavitev obeh profilov,
   reda grupe in števila tabel v skupini.
2. Pred iskanjem množimo vsoto večkratnosti fiksne osi z vsoto
   uteži razvitih slik druge osi in številom tabel. Utež razvite
   slike je večkratnost predstavnika krat velikost njegovega stabilizatorja.
3. Med iskanjem prištejemo utež vsakega para za vsako pripadajočo
   tabelo, še preden uporabimo prvi rez. Pregled zaključenih blokov
   primerja vsoto z vrednostjo iz prve točke za vsako skupino posebej.

## Rezanje vogalov

Množica prepovedanih točk za S0 je −Z−V, za S1 je −Y−V, za S2
je −Z−U in za S3 je −Y−U. Za pare vogalov 01, 02, 03, 12, 13, 23
je tretja celica zaporedoma U, Y, X, X, Z, V. To sledi iz vsote
koordinat celic. Tudi če je kakšna fiksna celica prazna, ostane
pravilo enako. Osi iz kataloga sta kapi po konstrukciji, samostojno
jedro neposredno preveri tudi vse fiksne točke.

Naj bo v celici i še nᵢ kandidatov za kᵢ mest. Izpustimo lahko
natanko nᵢ−kᵢ kandidatov. Če je ta razlika nič, je vsak kandidat
prisilen. Če izbira p v i prepove več kot nⱼ−kⱼ točk v j, odpade p.
Če najdemo več kot (nᵢ−kᵢ)+(nⱼ−kⱼ) **disjunktnih** nezdružljivih
parov med i in j, odpade veja, saj moramo izpustiti vsaj eno krajišče
vsakega para. Požrešno najdeno prirejanje zadošča. Ni treba dokazati,
da je največje. Prednostni vrstni red iz ene 20-rezine pri izenačenih
ocenah v samostojnem jedru samo izbira prvo vejo. Obe veji ostaneta.

### Zakaj je vsaka kvota nad 20 nemogoča

V ravnini bi imelo pet točk kape 10 parov, v vsaki od štirih smeri
pa sta največ dva disjunktna para. V treh dimenzijah bi deset točk
v vsaki od 13 smeri normal dalo tri rezine velikosti največ 4. Vsota
števil parov po teh treh rezinah je največ 13 (razrez 4,4,2).
Vsak par štejemo pri štirih normalah, torej bi bilo 4·45 ≤ 13·13.

V štirih dimenzijah predpostavimo 21 točk. Za 40 smeri normal
naj t teče po velikostih vseh 120 rezin. Vse so največ 9. Vsak par
ima 13 pravokotnih smeri in vsaka trojica štiri, ker napenja ravnino.
Tako dobimo

    Σ t = 840
    Σ C(t,2) = 13·210
    Σ C(t,3) = 4·1330
    Σ (t−7)² = 420
    Σ (t−7)³ = −840.

Po eni smeri imajo tri odstopanja vsoto nič. Vsota kubov je vsaj
−2-kratnik vsote kvadratov. Če je vsota kubov negativna, so
odstopanja a,b,−a−b z 0 < a,b ≤ 2. Tedaj
3ab(a+b) ≤ 12ab ≤ 4(a²+ab+b²). Enakost dosežemo le pri a=b=2.
Pri nenegativni vsoti kubov je enakost mogoča le za tri ničle.
Globalni vsoti zahtevata enakost v vsaki smeri. Prispevek kvadratov
bi zato bil vsakič 0 ali 24. Število 420 ni deljivo s 24. Tudi večja
kapa bi vsebovala 21-kapo, zato je meja 20 dokazana.

## Oddaljenost v kodi

`zgradi.py` v kvocientu F₃⁷ po premici konstantnih vektorjev vrti
sedem koordinat in upošteva še negacijo. Predstavnika izbere z zadnjo
koordinato nič. Poišče osem orbit po 14 točk, katerih unija je kapa.
Za uporabo H2 zadošča uspeh konstrukcije. `check_hill` ponovno preveri
vse točke, pare in simetrijo. Vse afine slike so simetrične okrog
slike ničle in vsebujejo 56 nasprotnih parov brez središča.

V `Distance::over` vrnitev true pomeni obstoj slike z **več** kot d
zadetki. Če je d vsaj 112 ali vsaj velikost kandidata, to ni mogoče.
Pri negativnem d je vsaka slika zadostna. Pri vsaj 112 točkah kape
vzamemo poljubnih 112 izmed njih, kar zadošča za d < 112.
Požrešno dopolnjevanje in razvrščanje po številu sekant okrog
domnevnega središča sta le načina za iskanje konkretne priče bližine.
Rezultat mora biti preverjena 112-kapa z dovolj zadetki. Negativen
rezultat teh poskusov nikoli ne šteje za dokaz.

Pri znani 112-kapi B je spodnja meja preseka vsake dopolnitve vsota
že izbranih točk v B in po celicah max(0, kᵢ − |Dᵢ ∖ B|), kjer sta
kᵢ preostala kvota in Dᵢ preostala domena. Če je vsota večja od d,
je cela veja nemogoča. Ob spremembi shranjene B mejo izračunamo znova.

Sicer uporabimo izčrpno preslikavo v H. Pri d ≥ 56 poskusimo vsako
središče c z dovolj pari po meji iz POKRITJE.md in mu določimo sliko
0. Pri manjšem d izberemo prvi zadetek na vse načine in vse njegove
slike v H do negacije. Za delno bijekcijo na afini ovojnici A izberemo
p zunaj nje. Za novo sliko h v H zunaj slike A enolično poznamo vse
slike na povečani ovojnici. Dodana odseka sta −A−p in
−A−(−a₀−p) za a₀ iz A. Zadetke na obeh štejemo neposredno. Druga
veja p izpusti iz zahtevanih zadetkov. Če se pozneje izkaže za
zadetek, ga v tej veji ni treba šteti, saj je primer z njim že v prvi.
Kadarkoli našteti zadetki zadoščajo, obstaja polna razširitev preslikave.
Če preostale točke ne zadoščajo, nadaljevanje ne more uspeti.

`preveri.py` za morebitno pričo K uporablja šesterice, vse pare in
neodvisno rekurzijo na premicah skozi središče. Utež smeri pove,
koliko od obeh nasprotnih točk je v T. Izbira slike predstavnika
določa še sliko njegove negacije. Razcep na izbrano ali izpuščeno
smer in štetje novodoločenih smeri imata enak dokaz popolnosti.
