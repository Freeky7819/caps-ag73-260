# Kaj je še mogoče pri vrhu 101 do 103

**Pogojna trditev.** Ob istih vhodih kot v [OBROBJE261](OBROBJE261.md) ima pri a=103 drugi nivo največ 92 točk. Če je a enak 101 ali 102 in je b enak 95 ali 96, mora prvi nivo v celoti ležati v neki 112-kapi.

[Potrdilo](obrobje2_261.json) · [overitelj](obrobje2_261.py) · [izpis](rezultati/obrobje2_261.txt)

    python -I -S -B -X utf8 obrobje2_261.py

Vse veje uporabljajo le 137 začetnih prepovedi iz OBROBJE261. Pri a=103 in b od 93 do 96 zajamemo tako vsebovanost M kot možnost B z eno izjemo iz [NAD101](NAD101.md). Pri b≥97 že veljajo splošne izločitve do [VRH6_261](VRH6_261.md). Pri a=101 ali 102 in b=95 ali 96 preverimo le B. O obstoju primera M tedaj ni sklepa.

V primeru B uporabimo [PRAG101I](PRAG101I.md), vključno s preverjanjem cen na vseh dopustnih označenih histogramih. Pri B so uteži za člene, ki bi zahtevali vsebovanost celotnega prvega nivoja, nič. Za M uporabljamo [VRH2_261](VRH2_261.md) in projekcijske cene iz OBROBJE261.

Pri **12** vejah je največja cena na **34.876.836** mrežah s ponovitvami **−292.859.458.184**. Sledi protislovje za vsako vejo posebej. Z OBROBJE261 imamo **205** splošnih prepovedi, od tega 73 zunaj C. Dodatne štiri zahteve po vsebovanosti se ne štejejo med splošne prepovedi.

**Izvor.** Novi so konkretne izločitve in celoštevilske cene. Osnovna geometrija in izčrpne razvrstitve so iz [VERIGA261](VERIGA261.md). Iskanje je uporabilo solver. Ponovitev po preverbi vhodov ga ne potrebuje.
