# Evidenca neodvisne izvedbe

Okno Codex, OpenAI. Naloga je druga izvedba, brez recenzije prve.
Seme je iz uporabnikovega sporočila, prepis v [semena/naloga.md](semena/naloga.md).
Odgovor gre v mapo tega testa in v zasebni osnutek PR.
Izhodiščna veja je `agent/claude/X-20261223-kape-geometrija`,
commit `7f21b12d1c7bd4ea362091c336460c6a40971e82`.

## Odprte obstoječe datoteke

To je celoten seznam predhodno obstoječih datotek o kapah, ki sem
jih odprl v tem oknu.

1. `ros/testi/X-20261223-kape-geometrija/vhodi/kape40.json`
2. `ros/testi/X-20261223-kape-geometrija/vhodi/mreze361.json`

Od splošnih navodil sem odprl `AGENTS.md`, `CLAUDE.md` in
`ros/README.md`. Druge vsebine iz repozitorija, pregledov PR,
table, pomnilnika in starih računov nisem odpiral. Predhodnega
vpogleda v prepovedane datoteke v tej seji ni bilo. Po pomoti
odprtih datotek o kapah ni bilo. Slepih vrstic in njihovih odgovorov
nisem dobil ali pisal.

Delovno drevo pod `D:\Projekti` je bilo omejeno z Git sparse checkout.
Uporabljeni so bili še metapodatki Git o vejah, imeniku, oddaljenem
cilju in identifikatorjih commitov. Pri pregledu lokalnega okolja so
bila vidna imena imenikov pod `D:\Projekti`. Orodja ROS in njihovih
vhodov zunaj dovoljenega seznama nisem bral, zato lokalnih ukazov
`ros.py check` in `ros.py build` nisem izvedel. Predloge in druge
dokumentacije nisem odpiral. Celotno računsko delo je lokalno
v lastni mapi.

## Lastne datoteke

Vse naslednje datoteke so nastale v tem oknu, v mapi
`ros/testi/X-20261223-kape-druga-koda`.

- Dokumenti so `semena/naloga.md`, `PREDREG.md`, `POKRITJE.md`,
  `DOKAZ_IZVEDBE.md`, `README.md`, `REZULTATI.md` in ta evidenca.
- Jedro in pripravo sestavljajo `druga.cpp`, `polje.hpp`,
  `razredi.hpp`, `deli.hpp`, `vogali.hpp`, `razdalja.hpp`,
  `kontrole.hpp`, `vhod.py`, `jedro.py`, `zgradi.py`, `zagon.py`,
  `preveri.py` in `zazeni.sh`.
- Kontrole so `mutacije.py`, `preizkus_delov.py`, `preveri_preslikave.cpp`
  in `ponovi.py`.
- Izpisi v `rezultati/` so `priprava.txt`, `pozitivne.txt`,
  `napake.txt`, `deli.txt`, `preslikave.txt`, `ponovitev.txt`,
  `vzorec260.txt`, `vzorec261.txt` in `vzorec262.txt`.
- Nastavitvi sta `.gitignore` in `.gitattributes`.
- Začasni lastni izdelki v `.build/` vključujejo prevedena programa
  `druga`, `preslikave`, podatke `podatki`, `kontrolni-vhod`, `hill`,
  `kat`, `kat2`, `katalog`, `plan`, `plan2`, `nacrt`, `podpis`,
  razvojne izpise `kontrola`, `kk`, `pilot0`, `p0`, `p00`, `p1`,
  `prep.log`, `mut0`, `v261timing`, `v262timing`, začasne kopije
  lastne kode za namerne napake in preizkusne baze delov. Uporabljeni
  so bili tudi kratki ukazi nad dovoljenima vhodoma in lastnimi
  izpisi brez dodatnih vhodnih datotek. Začasni izdelki niso del PR.
