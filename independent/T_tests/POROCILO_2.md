# Poročilo 2: napaka »prag d−1« in razred R z |X| = 17/18

Tudi v tem nadaljevanju nisem videl ničesar o problemu razen besedila naloge in lastne kode iz prvega dela. Obstoječih 426 testov nisem spreminjal: kontrolni vsoti md5 datotek `testi.jsonl` in `napake.csv` sta enaki kot ob oddaji.

## Novi primeri (32, T427–T458)
| razred | d | obstaja | ne |
|---|---|---|---|
| težki robni (prag d−1) | d = \|A\|−1 | 8 | – |
| R, \|X\| = 17 | null | 0 | 12 |
| R, \|X\| = 18 | null | 0 | 12 |

## Napaka »prag d−1« (T427–T434)
- **Vseh 8 primerov ima d < |A|**, in sicer d = |A|−1 pri |A| = 39, 86, 87, 88, 92, 94, 95 in 101.
- **Pravi odgovor pri d je »obstaja«.** Priča je dopolnitev, ki je ne vsebuje nobena 112-kapa, zato ima z vsako 112-kapo največ |A|−1 = d skupnih točk. To potrdita dva neodvisna izčrpna iskalnika:
  - `contain`: vse afine vložitve priče v C0;
  - `maxint`: središčni pregled z mejo |A∩C| ≤ 56 + n2(c).

  Oba vrneta, da kape s |A| skupnimi točkami ni. Svojo pričo neodvisno najdeta postopek A (C++) in postopek B (SAT) in obe priči sta preverjeni z obema iskalnikoma. V datoteki je zapisana priča postopka A.
- **Pri d−1 je odgovor »ne«.** Dokaz je konkretna 112-kapa v `dokazi_d_2.json` (pri vseh 8 primerih zadošča ena), preverjena kot kapa s 112 točkami. Postopka A in B oba vrneta UNSAT za pogoj |A∩C| ≤ d−1. Vsaka dopolnitev ima torej s to kapo vsaj d skupnih točk.
- **Kako so primeri nastali:** iz celic afinih slik 112-kape (podmnožice), z mejnim k (zadnji k z odgovorom »obstaja«), zato je dopolnitev malo.
- **Majhni primeri z d < |A| niso uspeli.** Pri redkih znanih celicah je dopolnitev toliko, da dokaz pri d−1 potrebuje preveč kap. Tudi majhnih primerov z d = |A| (trivialni »obstaja«) v 15 minutah nisem dobil iz istega razloga; zaradi primerov z d < |A| niso bili potrebni.
- **Število poskusov:** 118 poskusov v gostem načinu. Od tega 40 kandidatov ni bilo »ne« pri d−1, pri 9 pa iskalnik ni končal v časovni meji. Vse sem izpustil, še preden so postali testi. Neujemanj med postopkoma ni bilo.

## Razred R z |X| = 17 in 18 (T435–T458)
- Znane celice sem dobil s SAT (CaDiCaL): X je naključna podmnožica X iz že najdenih znanih delov z |X| = 20, Y, Z, U in V pa poišče SAT. Uspelo je 65 od 80 poskusov (19 za |X| = 17 in 46 za |X| = 18), večina v nekaj sekundah. Vsak rezultat je neposredno preverjen kot kapa.
- Pri vseh 24 izbranih k je odgovor (A in B) »ne«. Primera »obstaja« z |X| = 17/18 nisem našel, enako kot prej pri |X| = 19/20.
- Ti primeri ne razkrijejo nobene od preizkušenih napak: odgovor ostane »ne« pri vseh mutantih (meje 2·10⁷ vozlišč za A in 10⁶ konfliktov za B).

## Preverjanje
`verify2.py` vse primere znova reši z A in B, ponovno preveri priče, odsotnost nadkape (contain in maxint) ter odgovor »ne« pri d−1 s kapami iz dokaza. Preveril je tudi, da kape iz dokaza ne izključijo priče pri d. Rezultat: 32/32 v 24,6 s. Datoteka `napake_2.csv` ima vrstico `prag_d_minus_1` z 8 primeri, ostale vrstice se nanašajo samo na nove primere.

## Orodja in okolje
- Uporabljal sem ukazno lupino (Bash), pisanje datotek (Write), poizvedbo časa (current_time) in pošiljanje datotek (SendUserFile).
- Vse je teklo v oblačni delovni mapi tega pogovora. Seja je bila med tem povezana s tvojim računalnikom, a njegovih orodij nisem uporabil, ker naloga prepoveduje tvoj računalnik.
- Brez spleta, spomina, preteklih pogovorov, repozitorijev in podagentov.
- Model: sistem je ob začetku tega sporočila sporočil preklop na Claude Opus 5.5.

## Čas
Od 10:35 do ~11:00 (Europe/Ljubljana), približno 25 minut.
