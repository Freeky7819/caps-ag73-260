# Pokritje trditve K pred prvim računom

Vse operacije v koordinatah so v F₃. Premisi H1 in H2 prevzamem iz
semena. Ni treba, da je v seznamu za H1 vsak razred naveden enkrat.

## Dve označeni osi

Nevzporedni smeri dasta neodvisni linearni funkciji. Dopolnimo ju do
koordinat. Vsaka permutacija treh vrednosti je oblike t ↦ at+b, a ≠ 0
(šest različnih možnosti). Zamenjava funkcij da transpozicijo.
Torej smemo obravnavati dobesedno vsako vhodno tabelo M in na njej
zahtevati prvi rez r=0 in prvi rez s=0. Vsak je 40-kapa. Skupni presek
je **ena** množica X v štirirazsežnem prostoru W, |X|=M₀₀.
Vrstični rez ima celici Y,Z v vrstnem redu s=1,2. Stolpčni rez ima
U,V v vrstnem redu r=1,2. Štiri ciljne velikosti beremo po vrsticah.

## Označene pojavitve

Za vsak model iz H1 vzamemo vsako neničelno linearno funkcijo ℓ do
skalarja (121 možnosti), vsak nivo b in oba predznaka ε. Na modelu
uporabimo t=ε(ℓ−b) in še štiri linearne koordinate, ki z ℓ tvorijo
bazo duala, na primer izpustimo koordinato s prvim neničelnim
koeficientom v ℓ. Obdržimo trojico ravno tedaj, ko urejeni profil
ustreza iskani osi. Enakost zadnjih dveh velikosti ne izbriše nobenega
predznaka. Če je več rezin velikosti M₀₀, ima vsaka svoj b.

H1 prenese iskani rez na model. Koordinata t po tem prenosu je ena
od navedenih afin. Vsaka druga dopolnitev s tem istim t se od izbrane
razlikuje za
`(w,t) ↦ (Aw+c+tv,t)`, kjer A pripada GL(4,3), c,v ∈ W.
To sledi po blokih obrnljive matrike, saj ostane zadnja koordinata
fiksna. Na t=0 je to poljubna afina izomorfnost preseka.

## Lepljenje in avtomorfizmi

Razvrstimo vse pojavitve po afini ekvivalenci X. Za vsak razred
izberemo en X in za vsako pojavitev eno afino identifikacijo z njim.
Podaljšamo jo enako na vse tri plasti te osi. Iskanje izomorfnosti
je končno. Slike afine baze iz X določijo preslikavo na njegovi
ovojnici. Poskusimo vse neodvisne slike, preverimo enakost celotnih
množic in po potrebi dopolnimo bazo na obeh straneh na vse načine.
Za X=X dobimo celotno skupino G=Aut(X) v AGL(4,3). Pri pospešitvi
smemo zahtevati ujemanje invariant, ki jih afina preslikava ohranja.
Za presek velikosti vsaj 15 je ovoj vse W. V trojici dimenzij bi za
n točk kape veljalo C(n,2) ≤ (27−n)⌊n/2⌋, saj pari z istim tretjim
členom nimajo skupnega krajišča. Za n ≥ 15 to ni mogoče. Če te
predpostavke ni, optimizirana izvedba brez dopolnjevanja ne sme
zaključiti pokritja.

Po identifikaciji X smemo na obeh oseh hkrati uporabiti
`(w,r,s) ↦ (Aw+c+r u+s v,r,s)`. Na preseku morata biti A in c
skupna. Vektorja u in v sta neodvisna in ju lahko oba odpravimo.
Zato par (Y,Z) obravnavamo modulo (Y+v,Z−v), enako (U,V) modulo u.
Za predstavnika zadošča minimum po strigih. Lahko zahtevamo 0 v
prvi neprazni plasti, saj jo vedno lahko tako prestavimo in s tem
dobimo isti seznam iz vsakega člana orbite. G deluje na teh razredih,
ker konjugacija striga zgolj preslika njegov vektor z A.

Dve izbrani identifikaciji se lahko razlikujeta za poljuben element G.
S skupno afino preslikavo postavimo prvo os v izbranega predstavnika
njene G-orbite. Na drugi moramo zdaj dovoliti **celotno** G-orbito.
Vsako tako izbiro lahko hkrati uresničimo na obeh oseh. Po želji
zamenjamo vlogi osi ali vzamemo še orbite druge osi pod stabilizatorjem
prve, vendar le s preverjenimi elementi tega stabilizatorja. To je
natanko razcep po dvojnih odsekih stabilizatorjev. Enak profil na obeh
oseh dovoljuje tudi par iste pojavitve s samo seboj. Vsako rešitev
prevedejo te operacije v obravnavan primer in obratno. Afine bijekcije
ohranjajo kape in po permutaciji vseh 112-kap tudi oddaljenost.

### Dve poti do istega števila

Za vsako tabelo in vsak razred X naj bosta N in P števili surovih
označenih pojavitev obeh profilov. Pred kvocientom je **N P |G|**
trojic (prva pojavitev, druga pojavitev, relativna identifikacija).
Število profilov lahko neodvisno preštejemo z vsemi 242 funkcijami
in tremi konstantami. V drugi smeri naj imata predstavnika osi
večkratnosti a,b med pojavitvami. Če ima druga orbita m različnih
parov modulo strig, ima vsaka njena slika težo a b |G|/m po izreku
o orbiti in stabilizatorju. Če združimo q slik pod stabilizatorjem
prve, težo pomnožimo s q. Vsota mora biti N P |G|. Morebitne ponovitve
v H1 nastopajo na obeh straneh. Štejemo relativne identifikacije po
odpravi strigov. Če štejemo izbire obeh vektorjev pred odpravo, obe
strani pomnožimo z 81². Preverimo tudi velikosti stabilizatorjev in
pokritje delov pri združitvi. Samo število datotek ni dokaz.

## Dopolnitev devetih celic

Za točki p,q je edini tretji člen −p−q. Njegova celica je določena
že z njunima celicama. Trojica je bodisi v eni celici bodisi v treh
različnih celicah na premici afine ravnine reda tri. Na štirih
neznanih vogalih ni cele premice. Zato po preverjanju fiksnih točk
ostanejo natanko tri vrste pogojev.

1. Iz domene vogala izločimo vsako točko, ki dopolni par fiksnih.
2. V dveh različnih vogalih sta točki nezdružljivi, če bi jima
   tretjo točko dala fiksna celica.
3. V vsakem vogalu sproti izločimo dopolnila izbranih parov.

To velja tudi pri praznih množicah. Izbira kandidata in njegova
izključitev razdelita vse možnosti disjunktno. Celico z doseženo
kvoto zapremo. Če preostanek ne zadošča kvoti, veja nima rešitve.
Kandidat brez dovolj združljivih sosedov v kateremkoli drugem
vogalu je nemogoč. Morebitna boljša zgornja meja mora veljati
za vsako dopolnitev. V končnih listih preverimo celotno kapo.

## Oddaljenost

Zgradimo 112 različnih točk H in neposredno preverimo vse pare.
Po H2 so iskane 112-kape natanko afine slike H. Če d ni null, že
d+1 izbranih točk v eni taki sliki izključi vse razširitve. Za
dokončen odgovor lahko enakovredno iščemo afino injekcijo, ki
preslika vsaj d+1 točk kandidata v H. Zadostuje izbrati afino
neodvisno podmnožico zadetkov, ki napenja vse zadetke, in poskusiti
vse neodvisne slike v H. Vsaka taka delna afina bijekcija se razširi
do afine bijekcije prostora z dopolnitvijo baz. Mogoča je tudi
izčrpna delitev glede na središče, če preverimo H=−H. Pri središču
c pokrije 56 nasprotnih parov največ 56+p(c) točk, kjer p(c) šteje
pare kandidata s sredino c. Za izločitev središča mora biti ta meja
največ d. Hevrističen zadetek je uporaben po preverjanju konkretne
slike, njegov izostanek nima dokazne vrednosti.

Popoln negativen izid za vse predstavnike dokaže K pod H1 in H2.
Preverjena oddaljena priča za eno tabelo ovrže K. Nepregledan
preostanek ali neuspešna kontrola brez potrjene priče pomeni
**NEODLOČENO**.
