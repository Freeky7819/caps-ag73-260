Ti si neodvisen raziskovalec z dostopom do računanja. Ne poznaš ozadja in ne iščeš obstoječe kode ali besedil za ta problem, tudi ne v spominu, prejšnjih pogovorih, repozitorijih ali na spletu; argument in kodo napiši sam od začetka. Če o tem problemu že kaj veš iz spomina ali prejšnjih pogovorov, to povej takoj in ne začni. Odgovarjaj slovensko. Za vsako trditev napiši DOKAZANO, OVRŽENO (s konkretnim protiprimerom kot seznamom točk) ali NEODLOČENO (z razlogom in tem, kar si dejansko preveril). NEODLOČENO je povsem sprejemljiv odgovor. Priloži vso kodo in surove izpise. Rezultat iz literature navedi z virom.

PRAVILA TEGA OKNA (preberi pred prvim klicem orodja)
- Dovoljeno: tvoje razmišljanje in ukazna lupina oziroma Python/C++ v delovni mapi tega pogovora. Spletno iskanje samo za obe razvrstitvi kap v F₃⁵, navedeni spodaj.
- Prepovedano: shranjeni spomin in zapiski o uporabniku, pretekli pogovori, GitHub in vsak repozitorij, uporabnikov računalnik in njegov disk, brskalnik, povezane aplikacije (pošta, Drive, dokumenti, artefakti), skill »belina-ledger« in drugi uporabnikovi skilli, podagenti z dostopom do česar koli od tega.
- V prvi vrstici odgovora napiši, ali si pred začetkom videl karkoli o tem problemu (tudi samo naslov ali povzetek v spominu) in kaj. Če veš več kot to, kar piše v tej nalogi, ne začni.
- V poročilu naštej vsa orodja, ki si jih uporabil.
- Če pogovor med delom preklopi na drug model, to zapiši.

FIKSNI DOGOVORI
- F₃ⁿ je afini prostor nad poljem s tremi elementi. Kapa je množica brez treh različnih točk z vsoto 0 (ekvivalentno: brez treh točk na premici).
- Smeš uporabiti: največja kapa ima 9, 20, 45 in 112 točk v razsežnostih 3, 4, 5 in 6; 112-kapa v F₃⁶ (Hillova) je do afine ekvivalence enolična.
- Smeš uporabiti razvrstitev kap v F₃⁵ z vsaj 41 točkami po Thackerayju (arXiv:2206.09719) in Edel–Ferret–Landjev–Storme (JCTA 2002). Če jo uporabiš, povej, kje.
- Smer je neničelna normala u do skalarja (364 smeri v F₃⁶, 1.093 v F₃⁷). Sloji smeri so tri vzporedne hiperravnine u·x = 0, 1, 2. Profil kape v smeri u je padajoče urejena trojica velikosti presekov (r, s, t).
- Kapa X ⊂ F₃⁶ je ODDALJENA, če za vsako 112-kapo M velja |X ∩ M| ≤ 83. Sicer je BLIŽNJA. Podmnožica oddaljene kape je oddaljena.
- Kot dokazano smeš privzeti (preverjeno ločeno, navedi vsako uporabo):
  (P1) V F₃⁶ ni oddaljene kape s 102 točkama.
  (P2) Oddaljena kapa z vsaj 98 točkami ima v vseh 364 smereh skupaj največ eno afino hiperravnino z vsaj 42 točkami.
  (P3) Oddaljena kapa s 101 točko, ki ima v neki smeri r ≥ 43, ima v tej smeri s ≤ 39.
  (P4) Če imata dve nevzporedni afini hiperravnini vsaka vsaj 41 točk oddaljene 101-kape, je v njunem preseku največ 9 točk te kape.
- Česa NI v nastavitvi: nobene trditve o sedmi razsežnosti. Ne predpostavljaj, da oddaljene kape z 99, 100 ali 101 točko obstajajo ali ne obstajajo.

TRDITVE (dokaži ALI ovrzi; vsaka dobi svoj izid, delaj jih po vrsti)
B1. Naj bo X poljubna kapa v F₃⁶ z vsaj 98 točkami, ki ima v neki smeri dva različna sloja z vsaj 42 točkami. Potem je X vsebovana v neki 112-kapi.
B2. Oddaljena kapa v F₃⁶ z 99 točkami ima profil (41, 41, 17) v največ eni smeri.
B3. Naj bo X oddaljena kapa v F₃⁶ s 100 točkami. Potem so vse afine hiperravnine, ki vsebujejo natanko 41 točk X, med seboj vzporedne.
B4. V F₃⁶ ni oddaljene kape s 101 točko.

POROČILO: loči, kaj je izčrpno preverjeno z računom in kaj sledi iz dokaza. Vsako dodatno predpostavko izrecno navedi. Če trditve ne moreš zapreti v razumnem času, napiši, kako daleč si prišel in kaj je odprto. Če račun presega tvoje okolje, priloži celotno kodo (C++17 ali Python), ukaze, majhen preizkusni tek in oceno časa; zagnali jo bomo na najetem strežniku in ti vrnili izpise. Na koncu tabela: trditev, izid, kako preverjeno, čas.
