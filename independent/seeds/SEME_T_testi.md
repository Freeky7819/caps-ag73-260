Ti si neodvisen pisec testov. Napisal boš testne primere za programe, ki jih NE vidiš in ne smeš iskati. Testi morajo nastati samo iz spodnje definicije in tvoje lastne kode. Odgovarjaj slovensko.

PRAVILA TEGA OKNA (preberi pred prvim klicem orodja)
- Dovoljeno: tvoje razmišljanje in ukazna lupina oziroma Python/C++ v delovni mapi tega pogovora.
- Prepovedano: splet, shranjeni spomin in zapiski o uporabniku, pretekli pogovori, GitHub in vsak repozitorij, uporabnikov računalnik in njegov disk, brskalnik, povezane aplikacije, uporabnikovi skilli, podagenti z dostopom do česar koli od tega.
- V prvi vrstici odgovora napiši, ali si pred začetkom videl karkoli o tem problemu in kaj. Če veš več kot to, kar piše v tej nalogi, ne začni.
- V poročilu naštej vsa uporabljena orodja. Če pogovor preklopi na drug model, to zapiši.

FIKSNI DOGOVORI
- F₃⁶ = {(w₀,w₁,w₂,w₃,r,s)}. Točka w ∈ F₃⁴ ima kodo w₀ + 3w₁ + 9w₂ + 27w₃ (0 do 80). Celica (r,s) je množica točk z danima r in s.
- Kapa je množica brez treh različnih točk z vsoto 0.
- Znane celice: X = (0,0), Y = (0,1), Z = (0,2), U = (1,0), V = (2,0). Iskane celice: S₀ = (1,1), S₁ = (1,2), S₂ = (2,1), S₃ = (2,2).
- 112-kapa v F₃⁶ (Hillova) je do afine ekvivalence enolična. Zgradiš jo sam in preveriš.

VPRAŠANJE, na katero odgovarjajo programi
Dane so X, Y, Z, U, V (seznami kod), števila k = [k₀,k₁,k₂,k₃] in prag d (celo število ali null). Ali obstajajo S₀,…,S₃ z |Sᵢ| = kᵢ, tako da je unija vseh devetih celic kapa in, če d ni null, ima ta unija z vsako 112-kapo največ d skupnih točk?

FORMAT: datoteka testi.jsonl, ena vrstica na primer:
{"id":"T001","X":[...],"Y":[...],"Z":[...],"U":[...],"V":[...],"k":[k0,k1,k2,k3],"d":null ali število,"odgovor":"obstaja" ali "ne","prica":[[S0],[S1],[S2],[S3]] ali null}
Pri vsakem primeru mora biti unija X, Y, Z, U, V sama kapa. "prica" je obvezna pri "obstaja".

KAJ POTREBUJEMO
1. Razred R (»pravi«): |X|+|Y|+|Z| = 40, |X|+|U|+|V| = 40, 16 ≤ |X| ≤ 20, |Y| ≥ |Z|, |U| ≥ |V|, skupna velikost vseh devetih celic 101. Vsaj 120 primerov, od tega vsaj 40 z odgovorom »obstaja« pri d = null, vsaj 40 z odgovorom »ne« pri d = null in vsaj 40 z d = 83. Pri d = 83 naj odgovor ne temelji samo na eni 112-kapi.
2. Razred M (»majhen«): poljubne velikosti, tudi prazne celice in kᵢ = 0, vsaj 150 primerov z obema odgovoroma v podobnem številu.
3. Težki robni primeri: »ne«, ki postane »obstaja«, če pozabiš natanko eno vrsto premic (znotraj celice; med dvema novima celicama in eno znano; med dvema znanima in eno novo, za vsako od takih trojk celic posebej), ali če zmanjšaš en kᵢ za 1, ali če zamenjaš k₁ in k₂, ali če prag d spremeniš za 1. Za vsako naštetih napak naj bosta vsaj dva primera, ki jo razkrijeta. V dodatni datoteki napake.csv napiši: vrsta napake, id primerov, ki jo razkrijejo.
4. Vsak odgovor potrdi z dvema različnima postopkoma (na primer lastno izčrpno iskanje in SAT). Primere, pri katerih se postopka ne ujemata ali eden ne konča, izpusti in navedi, koliko jih je bilo.
5. Dokaži, da je tvoj postopek za pogoj »vsaka 112-kapa« popoln. Če tega za kakšen primer ne moreš, uporabi samo primere, kjer odgovor trdno sledi, in to napiši.

Če kakšnega dela ne zmoreš v razumnem času, povej, kaj manjka. Manj zanesljivih testov je bolje kot več negotovih.

ODDAJ: testi.jsonl, napake.csv, vso kodo, surove izpise in kratko poročilo (število primerov po razredih in odgovorih, kako preverjeno, čas).
