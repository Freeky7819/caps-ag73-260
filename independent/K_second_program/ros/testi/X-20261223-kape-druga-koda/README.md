---
id: X-20261223-kape-druga-koda
vrsta: test
naslov: Neodvisni izčrpni program za trditev K v dokazu 260
datum: 2026-12-24
avtor: Codex
veja: kape
kontekst: samo-seme
status: PILOT
izid: ODPRTO
predregistracija: PREDREG.md
trditve: []
povezave: []
---

# Druga koda za trditev K

**NEODLOČENO.** Izvedeni so priprava kataloga, kontrole in kratki
vzorci. Polnega iskanja ni bilo. Prejeta nista bila niti datoteka
s slepimi vrsticami niti seznam pričakovanih odgovorov.

- [Poročilo in ocena za 64 niti](REZULTATI.md)
- [Predregistracija](PREDREG.md), [dokaz pokritja pred pisanjem kode](POKRITJE.md)
  in [dokazi rezov v izvedbi](DOKAZ_IZVEDBE.md)
- [Evidenca datotek](EVIDENCA_DATOTEK.md) in [seme](semena/naloga.md)

## Ubuntu 22.04

Potrebni so Bash, g++ z OpenMP in Python 3.10 s standardno knjižnico.
Na čistem sistemu so paketi `g++`, `python3` in `libgomp1`.
Vsi ukazi tečejo iz `ros/testi/X-20261223-kape-druga-koda`.
Dovoljena JSON morata ostati v sosednji mapi
`../X-20261223-kape-geometrija/vhodi`. Zagon ne potrebuje dostopa
do omrežja.

```bash
mkdir -p .build
g++ -std=c++17 -O3 -march=native -Wall -Wextra -Wshadow -fopenmp druga.cpp -o .build/druga
```

Enak prevod izvede `bash zazeni.sh prevod`. Zaradi `-march=native`
prevajaj na ciljnem stroju. Imenik `.build` vsebuje obnovljive
podatke, kontrolne točke so posebej v `delo`.

### Samostojno jedro

Po prevodu zadostuje en ukaz, brez priprave kataloga.

```bash
bash zazeni.sh jedro testi.jsonl > odgovori.jsonl
```

Enakovredno deluje `python3 jedro.py /pot/do/testi.jsonl`. Brez podane
poti bere `testi.jsonl`. Po vrsticah ohrani `id`. Polje `odgovor` ima
vrednost `obstaja` ali `ne`. Ob uspehu vsebuje `prica` štiri sezname
`S0`, `S1`, `S2`, `S3` v kodah w od 0 do 80. Skupaj s petimi danimi
celicami določajo celotno pričo. Prazne celice so prazni seznami,
kvote so nenegativne, `d` je celo število ali `null`. Neveljaven vhod
povzroči napako izvajanja. Tolmačenje celic sledi semenu.

### Priprava in kratke kontrole

```bash
bash zazeni.sh pripravi
bash zazeni.sh kontrola
python3 -B mutacije.py
python3 -B preizkus_delov.py
g++ -std=c++17 -O3 -march=native -fopenmp preveri_preslikave.cpp -o .build/preslikave
.build/preslikave
python3 -B ponovi.py
bash zazeni.sh vzorec --okna 1024 --sirina 256 --seme 260 --niti 2
```

Priprava preveri vhodna SHA-256 po odstranitvi CR, vseh 6.326 modelov,
vse tabele, identifikacije in dve štetji. Zapiše `.build/podatki`,
`.build/katalog`, `.build/nacrt` in `.build/podpis`. Pred iskanjem
ponovno preveri podpise. Na drugem računalniku ponovi prevod in
pripravo. Identifikator serije povezuje izvorno kodo, vhod in načrt.
Podpis lokalnega izvršnega programa preverjamo ločeno. Priprave ne
ponavljaj sočasno z iskanjem v isti mapi.

`kontrola` uporablja predlogo H, preišče vogale brez omejitve na H
in preslika uspešne primere v katalog. `mutacije.py` prevaja začasno
kopijo. `preizkus_delov.py` opravi šest resničnih blokov v začasni
bazi. `ponovi.py` preveri objavljene podkape, položaje vzorcev,
število primerov v oknih in časovni izračun. Vzorec se nikoli
ne vpiše v bazo opravljenih delov.

### Strežniški ukazi po Damjanovi odločitvi

Spodnja ukaza sta za **celoten** račun na enem gostitelju. Do oddaje
nista bila izvedena.

```bash
bash zazeni.sh del 0/1 --niti 64 --mapa delo
bash zazeni.sh pregled 1 --mapa delo
```

Za razdelitev na n delov uporabi indekse i od 0 do n−1. Primer za
prvi od osmih delov je `bash zazeni.sh del 0/8 --niti 8 --mapa delo`.
Vsak del dobi bloke z indeksom, ki ima ostanek i modulo n. Na istem
gostitelju je praviloma preprosteje uporabiti en proces s 64 nitmi,
ker si delijo razviti katalog. Po delu na več gostiteljih zberi
zaprte datoteke `del-0-od-8.sqlite` do `del-7-od-8.sqlite` v enem
imeniku in poženi `bash zazeni.sh pregled 8 --mapa delo`. Delitev in
serija morata ostati enaki. Za drugo delitev uporabi novo mapo.

Za omejen preizkus je na voljo `--najvec 2` za največ dva nova bloka.
Po prekinitvi ponovi isti ukaz za del. Vsak zaključen blok ima
unikaten primarni ključ in se potrdi v svoji transakciji SQLite.
Nedokončani bloki se ob ponovitvi izvedejo od začetka. Natanko enkrat
pomeni enkrat v dokaznem seštevku. Med prekinitvijo se lahko izgubi
delo tekočega bloka. Za sočasne delavce uporabi ločene dele in
krajevni disk z delujočimi datotečnimi zaklepi.

Pregled preveri meje intervalov, pripadnost, enoličnost, kontrolne
vsote, število primerov in mase vseh dokončanih skupin. Izpiše število
odprtih primerov po tabelah, tudi ko manjkajo cele baze. Samostojni
`pregled` vrne 3 pri nepopolnem pokritju, 2 pri napaki in 0 pri
popolnem pokritju. Uspešen izhod posameznega dela še ne pomeni
popolnega pokritja. Odprt primer je vsak primer v nezabeleženem bloku.

Ob prvi uspešni dopolnitvi posameznega primera izpiše program vrstico
JSON s poljema `tabela` (indeks od nič) in `T` (vse točke v kodi
w+81r+243s). Pred zapisom bloka in še pri skupnem pregledu pokliče
ločeni preverjevalnik. Samostojna ponovitev na izločenih vrsticah
JSON je `python3 -B preveri.py price.jsonl`. Preverjena priča zadostuje
za ovržbo K. Če preverjanje ne uspe, se blok ne potrdi.
