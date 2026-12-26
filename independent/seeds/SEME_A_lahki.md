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
- Smeš uporabiti tudi razvrstitev kap v F₃⁵ z vsaj 41 točkami po Thackerayju (arXiv:2206.09719) in Edel–Ferret–Landjev–Storme (JCTA 2002). Če jo uporabiš, povej, kje.
- Smer je neničelna normala u do skalarja (364 smeri v F₃⁶, 1.093 v F₃⁷). Sloji smeri so tri vzporedne hiperravnine u·x = 0, 1, 2. Profil kape v smeri u je padajoče urejena trojica velikosti presekov (r, s, t).
- Trditve A1, A2, A3 so neodvisne. Vsaka dobi svoj izid. V A3 ne predpostavljaj, da kapa z 261 točkami obstaja ali ne obstaja.

TRDITVE (dokaži ALI ovrzi)
A1. Naj bo K kapa v F₃⁶ z vsaj 97 točkami in e neničelni vektor. Potem je |K ∩ (K + e)| ≤ 37, kar pomeni, da ima med 243 premicami smeri e največ 37 premic po dve točki K.
A2. Naj bo M kapa s 112 točkami v F₃⁶ in Y kapa v F₃⁶ z |Y ∩ M| ≥ 84.
  (a) Če je |Y| = 98, je |Y \ M| ≤ 2.
  (b) Če je |Y| ≥ 99, je |Y \ M| ≤ 1.
  (c) Če je |Y| ≥ 104, je Y ⊂ M.
A3. Naj bo T kapa z 261 točkami v F₃⁷. Potem ima T v vsaj eni od 1.093 smeri profil (r, s, t) iz naslednjega seznama 136 profilov (vedno r ≥ s ≥ t, r + s + t = 261):
  r = 99: s = 99;
  r = 100 ali 101: 98 ≤ s ≤ r;
  102 ≤ r ≤ 105: 97 ≤ s ≤ r;
  106 ≤ r ≤ 112: 96 ≤ s ≤ r.

POROČILO: loči, kaj je izčrpno preverjeno z računom in kaj sledi iz dokaza. Vsako dodatno predpostavko izrecno navedi. Če trditve ne moreš zapreti v razumnem času, napiši, kako daleč si prišel in kaj je odprto. Če račun presega tvoje okolje, priloži celotno kodo (C++17 ali Python), ukaze, majhen preizkusni tek in oceno časa; zagnali jo bomo na najetem strežniku in ti vrnili izpise. Na koncu tabela: trditev, izid, kako preverjeno, čas.
