# Najmanjša zamenjava, ki je smeri po modulu tri ne zaznajo

Dve 40-kapi v F₃⁵ si delita **36 točk**. V vsaki od 121 smeri se ujemajo vsi trije števci po modulu 3 z ohranjenimi oznakami nivojev. Ujemata se tudi celotni histogram urejenih trojic in število sekant skozi skupno težišče. Prva kapa je popolna, drugi lahko dodamo natanko eno točko. Štiri točke v vsako smer so najmanjša možna menjava v katerikoli razsežnosti.

## Izrek

Naj bosta A in B različni kapi iste velikosti v F₃ᵈ. Za vsak linearni funkcional u in vsak j∈F₃ naj se števili točk z u(x)=j v A in B ujemata po modulu 3. Pišimo X=A∖B, Y=B∖A, k=|X|=|Y|. Potem k≥4. Pri k=4 je X afino neodvisna četverica in Y=2o−X za o=Σₓ∈X x. Velja tudi obrat. Taka zamenjava tetraedra z njegovim odsevom ohrani vse tri ostanke v vseh smereh. Pogoj, da obe množici ostaneta kapi, je treba preveriti posebej.

Pri najmanjši menjavi se dejanske označene meritve razlikujejo v natanko **4·3ᵈ⁻³** projektivnih smereh. V vsaki taki smeri se števca na dveh nivojih spremenita za +3 in −3. Za d=5 je to 36 smeri od 121.

## Dokaz

Skupne točke odštejemo. Za k≤2 so števci na X in Y enaki že kot cela števila. Pri k=3 to še vedno velja v vsaki smeri u, v kateri X ni na enem nivoju. Kadar je u konstanten na X, je konstanten tudi na Y. Ker tri točke X niso kolinearne, obstaja v s številom zadetkov (2,1,0) na X. Smeri v in u+v zato dasta enake označene meritve za X in Y. Trojica (2,1,0) nima netrivialne ciklične simetrije, zato sta obe konstanti za u enaki. Pri vseh teh k bi torej poznali enake celoštevilske meritve povsod. Vsota števcev na nivojih u(z) čez vseh 3ᵈ funkcionalov je

    k·3^(d−1) + 2·3^(d−1)·1_X(z).

Vsaka točka razen z prispeva pri 3^(d−1) funkcionalih, z pri vseh. Zato bi imeli X=Y.

Pri k=4 števci po modulu 3 določajo prvi moment in matriko drugih momentov Σxxᵀ nad F₃. To sledi iz vsot u(x) in u(x)² ter polarizacije, saj je 2 obrnljiv. Obrat sledi iz indikatorja 1−(u(x)−j)². Odštejemo skupno težišče o, ker 4=1 v tem polju. Novo četverico s točkami x₁,…,x₄ in vsoto nič lahko pišemo

    v₁+v₂+v₃,    v₁−v₂−v₃,    −v₁+v₂−v₃,    −v₁−v₂+v₃,

kjer je vᵢ=(x₁+xᵢ₊₁)/2. Če je četverica afino neodvisna, so v₁,v₂,v₃ linearno neodvisni. Sicer je ravninski paralelogram. Po izbiri prvih treh točk 0,e,f so za četrto možne le e+f,e−f,−e+f. V tem primeru je natanko en vᵢ enak 0 in ostala dva sta neodvisna.

Naj bosta V in W matriki neničelnih stolpcev vᵢ za X in Y s prestavljenim izhodiščem. Potem

    VVᵀ = Σ xᵢxᵢᵀ = WWᵀ.

Stolpci V so neodvisni, zato je Vᵀ surjektivna in je slika VVᵀ enaka sliki V. Enako velja za W. Obe matriki imata isti rang r≤3 in W=VM za neko obrnljivo r×r matriko M. Uporaba levega inverza V in njegovega transponiranca da MMᵀ=I. Vsaka vrstica M ima natanko en neničelni člen, ker je število neničelnih členov enako 1 po modulu 3 in največ 3. Torej M le permutira stolpce in spreminja predznake. V rangu dve to ohrani množico, v rangu tri da bodisi isto množico bodisi njen odsev. Zaradi disjunktnosti ostane samo slednji v rangu tri. Odsev ohrani centrirani drugi moment in vsoto nič, kar dokaže tudi obrat.

Če je kateri u(vᵢ)=0, seznama projekcij na obeh tetraedrih sovpadata. Če so vsi trije u(vᵢ) neničelni, so projekcije glede na o sestavljene iz ene ničle in treh enakih neničelnih vrednosti. Odsev zamenja ti dve možni neničelni vrednosti. Neodvisnost vᵢ da 2³·3^(d−3) funkcionalov, ki se po dveh združijo v navedeno število smeri.

## Samostojne priče

    python -I -S -B -X utf8 senci40.py

[Potrdilo](senci40.json), [overitelj](senci40.py) in [izpis](rezultati/senci40.txt) zadoščajo brez drugih vhodov. Bajt z vrednostjo Σᵢ xᵢ3ⁱ kodira točko, i se začne pri 0. Zgledi so bili izbrani iz [MODELI40](MODELI40.md) in afino poravnani. Veljavnost teh zgledov je neodvisna od popolnosti razvrstitve.

* Pri `plus1` zamenjamo {93,102,118,128} z {94,104,117,126} okoli središča 141. Nespremenjenih je 85 označenih meritev in 97 urejenih trojic po posameznih smereh. Histogram je enak. Skozi težišče obeh 40-kap gredo po štiri sekante. Drugi dodamo 36.
* Pri `plus2` sta histogram in število sekant skozi težišče spet enaka, skupnih je 31 točk, največji razširitvi sta 40 in 42. Edini prosti točki 186 in 228 lahko dodamo hkrati. Tu ne zahtevamo enakosti vseh označenih ostankov.
* V `many` je 68 kap z istim histogramom in po štirimi sekantami skozi težišče. Za z označimo s(z) število neurejenih parov različnih točk, ki z z tvorijo premico. Za vsako p v kapi uredimo vrednosti s(−p−q) čez preostale q v kapi. Multimnožica teh vrstic je afina invarianta in je pri vseh 68 različna.

To je omejitev metode povzemanja in samostojen strukturni rezultat. Za izključitev 262-kape v F₃⁷ sam po sebi ne zadošča. Dokaz in izbira prič sta iz tega poskusa, prvenstva v literaturi nisem preveril.
