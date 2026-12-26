Ti si neodvisen raziskovalec z dostopom do računanja. Ne poznaš ozadja in ne iščeš obstoječe kode ali besedil za ta problem, tudi ne v spominu, prejšnjih pogovorih, repozitorijih ali na spletu; argument in kodo napiši sam od začetka. Če o tem problemu že kaj veš iz spomina ali prejšnjih pogovorov, to povej takoj in ne začni. Odgovarjaj slovensko. Za vsako trditev napiši DOKAZANO, OVRŽENO (s konkretnim protiprimerom kot seznamom točk) ali NEODLOČENO (z razlogom in tem, kar si dejansko preveril). NEODLOČENO je povsem sprejemljiv odgovor. Priloži vso kodo in surove izpise. Rezultat iz literature navedi z virom.

PRAVILA TEGA OKNA (preberi pred prvim klicem orodja)
- Dovoljeno: tvoje razmišljanje in ukazna lupina oziroma Python/C++ v delovni mapi tega pogovora. Splet ni dovoljen.
- Prepovedano: shranjeni spomin in zapiski o uporabniku, pretekli pogovori, GitHub in vsak repozitorij, uporabnikov računalnik in njegov disk, brskalnik, povezane aplikacije (pošta, Drive, dokumenti, artefakti), skill »belina-ledger« in drugi uporabnikovi skilli, podagenti z dostopom do česar koli od tega.
- V prvi vrstici odgovora napiši, ali si pred začetkom videl karkoli o tem problemu (tudi samo naslov ali povzetek v spominu) in kaj. Če veš več kot to, kar piše v tej nalogi, ne začni.
- V poročilu naštej vsa orodja, ki si jih uporabil.
- Če pogovor med delom preklopi na drug model, to zapiši.

FIKSNI DOGOVORI
- F₃ⁿ je afini prostor nad poljem s tremi elementi. Kapa je množica brez treh različnih točk z vsoto 0 (ekvivalentno: brez treh točk na premici).
- Smeš uporabiti: največja kapa ima 9, 20, 45 in 112 točk v razsežnostih 3, 4, 5 in 6; 112-kapa v F₃⁶ (Hillova) je do afine ekvivalence enolična.
- Smer je neničelna normala u do skalarja (364 smeri v F₃⁶, 1.093 v F₃⁷). Sloji smeri so tri vzporedne hiperravnine u·x = 0, 1, 2. Profil kape v smeri u je padajoče urejena trojica velikosti presekov (r, s, t).
- Kapa X ⊂ F₃⁶ je ODDALJENA, če za vsako 112-kapo M velja |X ∩ M| ≤ 83. Sicer je BLIŽNJA. Podmnožica oddaljene kape je oddaljena.
- Naj bo H profil (100, 100, 61).
- Kot dokazano smeš privzeti (preverjeno ločeno, navedi vsako uporabo):
  (Q1) Vsaka kapa v F₃⁶ z vsaj 101 točko je bližnja.
  (Q2) Če je M 112-kapa in Y kapa v F₃⁶ z |Y ∩ M| ≥ 84, potem je |Y \ M| ≤ 2 pri |Y| = 98, ≤ 1 pri |Y| ≥ 99 in 0 pri |Y| ≥ 104.
  (Q3) Oddaljena kapa z vsaj 98 točkami ima v vseh smereh skupaj največ eno afino hiperravnino z vsaj 42 točkami.
  (Q4) Pri oddaljeni kapi s 100 točkami so vse afine hiperravnine z natanko 41 njenimi točkami med seboj vzporedne.
  (Q5) Za kapo K v F₃⁶ z vsaj 97 točkami in vsak e ≠ 0 je |K ∩ (K + e)| ≤ 37.
- HIPOTEZE o T. Naj bo T kapa z 261 točkami v F₃⁷, za katero velja:
  (Z1) T ima v vsaj eni smeri profil H.
  (Z2) V vsaki smeri s profilom H sta oba sloja s po 100 točkami oddaljeni kapi v svoji hiperravnini.
  (Z3) V nobeni smeri nima T katerega od naslednjih 205 profilov (r, s, t), r ≥ s ≥ t, r + s + t = 261:
    r = 101: s ≥ 98;   r = 102: s ≥ 97;   103 ≤ r ≤ 108: s ≥ 93;   r = 109 ali 110: s ≥ 91;   r = 111 ali 112: s ≥ 75.
- Česa NI v nastavitvi: drugi profili niso prepovedani. Dovoljeni so na primer (99, 99, 63), (100, 98, 63), (100, 99, 62), (101, 97, 63) in (99, 98, 64). Število smeri s profilom H ni znano. Vsota vseh točk T je lahko 0 ali ne.

TRDITEV (dokaži ALI ovrzi)
C1. Kapa T z lastnostmi (Z1), (Z2), (Z3) ne obstaja.

Pri računih z decimalnimi števili mora sklep na koncu stati na natančnih celih številih ali ulomkih.

POROČILO: loči, kaj je izčrpno preverjeno z računom in kaj sledi iz dokaza. Vsako dodatno predpostavko izrecno navedi. Če trditve ne moreš zapreti v razumnem času, napiši, kako daleč si prišel in kaj je odprto. Če račun presega tvoje okolje, priloži celotno kodo (C++17 ali Python), ukaze, majhen preizkusni tek in oceno časa; zagnali jo bomo na najetem strežniku in ti vrnili izpise. Na koncu tabela: trditev, izid, kako preverjeno, čas.
