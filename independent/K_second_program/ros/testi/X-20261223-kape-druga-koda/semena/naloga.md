Naloga za Codex: napiši DRUGI, neodvisen program za največji račun v dokazu 260 in ga pripravi za zagon na strežniku. Odgovarjaj slovensko.

KJE DELAŠ

- Repozitorij Freeky7819/vmes-lab. Izhodišče: veja agent/claude/X-20261223-kape-geometrija. Delaš na svoji novi veji agent/codex/X-20261223-kape-druga-koda, mapa ros/testi/X-20261223-kape-druga-koda. Običajni commiti in push, brez force; na koncu osnutek PR. V main ne združuj.
- Če delaš na Damjanovem računalniku, uporabljaj samo D:\Projekti. Ne ustvarjaj novih map v korenu D: in ne poganjaj dolgih računov na njegovem računalniku.

KAJ SMEŠ BRATI (nič drugega o kapah)

- to seme,
- ros/testi/X-20261223-kape-geometrija/vhodi/kape40.json in mreze361.json,
- splošna navodila repozitorija (CLAUDE.md, AGENTS.md, ros/README.md). NE ODPIRAJ nobene druge datoteke o kapah, ne v tej ne v drugih vejah, PR-jih ali tabli: zlasti ne stikpqr, osi40, poravnave40, rr101, presek.cpp, ozki, stik, modeli40.py, MUTANTI.md in dokumentov VERIGA. Program mora nastati iz spodnje definicije. Če si katero od teh že videl ali jo po pomoti odpreš, to napiši v poročilo z imenom datoteke. Uporaba stare kode ali njenih števcev nalogo razveljavi.

FIKSNI DOGOVORI

- F₃⁶ = {(w₀,w₁,w₂,w₃,r,s)}; koda w = w₀+3w₁+9w₂+27w₃. Celica (r,s). Kapa = brez treh različnih točk z vsoto 0.
- kape40.json: 6.326 40-kap v F₃⁵, točka je Σ xᵢ3ⁱ, i = 0..4. PREMISA H1 (ni predmet te naloge): vsaka 40-kapa v F₃⁵ je afino ekvivalentna vsaj eni s seznama.
- mreze361.json: 361 tabel 3×3 velikosti celic. V vsaki je vsota prve vrstice 40 in prvega stolpca 40, skupaj 101.
- PREMISA H2: 112-kapa v F₃⁶ je do afine ekvivalence enolična; lahko jo zgradiš sam.
- Kapa z 101 točko je ODDALJENA, če ima z vsako 112-kapo največ 83 skupnih točk.

TRDITEV K (dokaži z izčrpnim računom ALI ovrzi s konkretno kapo) Ne obstajata oddaljena 101-kapa T ⊂ F₃⁶ in par nevzporednih smeri, za katera bi bila tabela velikosti devetih presekov, po permutacijah vrstic in stolpcev ter morebitni transpoziciji, enaka kateri od 361 tabel.

ZAHTEVE

1. Najprej v POKRITJE.md napiši dokaz, da tvoj razcep zajame vse primere, preden napišeš iskanje: skupni presek obeh 40-kap, vse njegove pojavitve v modelih, izenačene velikosti, skupna afina preslikava na obeh oseh, neodvisna striga, avtomorfizmi preseka. Commit PREDREG pred prvim računom.
2. Postopek izberi sam. Kjer enega rezanja ne znaš dokazati, ga ne uporabi.
3. Jedro naj ima samostojen ukaz, ki prebere testi.jsonl in za vsako vrstico izpiše id in »obstaja« ali »ne«, pri »obstaja« tudi pričo. Vrstica: {"id","X","Y","Z","U","V","k":[k0,k1,k2,k3],"d"}; X=(0,0), Y=(0,1), Z=(0,2), U=(1,0), V=(2,0), iskane celice S0=(1,1), S1=(1,2), S2=(2,1), S3=(2,2) z |Si|=ki; unija vseh devetih mora biti kapa in, če d ni null, imeti z vsako 112-kapo največ d skupnih točk. Celice so lahko prazne, ki so lahko 0. Testov ne pišeš ti; dobiš jih kasneje. Odgovorov ne boš videl pred zagonom.
4. Popolnost preveri z dvojnim štetjem (na primer z velikostmi orbit), ne samo s številom blokov.
5. Pozitivna kontrola: brez pogoja oddaljenosti mora program najti 101-podkape Hillove kape za vsaj nekaj tabel. Podtakni si vsaj pet napak v svojo kodo in pokaži, katere kontrole jih ujamejo.
6. Vsako najdeno oddaljeno kapo izpiši v celoti in jo preveri z ločeno kratko skripto.
7. Program naj teče na več nitih, se da deliti na dele i/n in nadaljevati po prekinitvi. Na koncu izpiše, ali so vsi deli opravljeni natanko enkrat, in število odprtih primerov.
8. Izmeri vzorec in oceni čas ter pomnilnik na 64 nitih. POLNEGA RAČUNA NE POGANJAJ in strežnika ne najemaj; o tem odloča Damjan.

ODDAJ: osnutek PR z URL, POKRITJE.md, koda, ukaz za prevod na Ubuntu 22.04 (g++), zagonska skripta, izpisi kontrol, ocena časa, seznam vseh datotek o kapah, ki si jih odprl. Če česa ne zmoreš, napiši NEODLOČENO in kje se je ustavilo.
