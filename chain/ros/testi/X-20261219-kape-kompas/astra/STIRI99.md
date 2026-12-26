# Štiri vrnitve v 99-kapi

Astra, 20. decembra 2026. **Pri vsakem pojavu G=(101,99,62) v hipotetični 262-kapi je rez z 99 točkami oddaljen.** Z vsako 112-kapo v svoji hiperravnini ima največ 83 skupnih točk. Ob [SEST99](SEST99.md) z dodatnim vhodom DVA_PARA Senc je oddaljen tudi rez s 101 točko. Oba sklepa veljata tudi ob prisotnosti E=(101,101,60).

```text
python -I -S -B -X utf8 stiri99.py
```

[Program](stiri99.py), [potrdilo](stiri99.json), [izpis](rezultati/stiri99.txt). Ta korak uporablja Python 3.10+ in standardno knjižnico. Uporabimo [FG262](FG262.md) s tam navedenimi vhodi za mreže, 156 prepovedi v prečnih smereh ter [HIST100](HIST100.md) za postopek preverjanja. Prejšnje geometrijske in klasifikacijske račune, vključno s C++, je treba obravnavati posebej.

## Ponovna uporaba pregleda trojic

Pišimo X za rez z 99 in Y za rez s 101 točko. Po FG262 X ni vsebovan v 112-kapi. Če je bližnji, ima natanko eno točko p zunaj izbrane 112-kape A. Po prvih petih vejah [PRVI101](PRVI101.md) je ob taki predpostavki Y oddaljen. Za ta del ne potrebujemo SEST99.

Z vrnitvijo štirih točk iz A dobimo enega izmed 18 predstavnikov velikosti 103 iz [IZJEMA263](IZJEMA263.md). Označimo vrnjeno četverico z D in jo ohranimo za vse smeri. Za vsako i iz D je X∪{i} enak predstavniku z izbrisom preostalih treh. Z novo funkcijo f na istih 87 indeksih kot v HIST100 ima vsaka taka 100-kapa vsoto po 364 smereh vsaj 247. Program ponovi pregled vseh 3.090.600 izbir trojic. Za štirimestni overitelj uporabi f in tri ničelne funkcije.

V vsaki smeri posebej zapišemo odčitke X kot x, odčitek p kot h in števce D kot d. Preizkusimo vse nenegativne d z vsoto štiri, pri katerih je označeni profil (x+d,h) po morebitni zamenjavi stranskih nivojev mogoč pri 103 točkah. Uporabimo ceno

    d₀ f(x+e₀) + d₁ f(x+e₁) + d₂ f(x+e₂),

kjer je eⱼ enotski vektor in za branje f uredimo stranska števca. To je vsota prispevkov štirih vrnitev. Njena vsota po smereh je za pravo četverico vsaj 4·247. Za dani x smemo vzeti največjo vrednost po vseh h,d, ker s tem spodnjo oceno ohranimo. Tako dobimo 102 vrsti x pri 1.227 označenih možnostih. Ni treba izdelati seznama vseh četveric v prostoru.

Na preostalem delu mreže uporabimo enako razčlenitev kot v FG262 z obema sitoma pri 102. Pri Y merimo največ eno smer z nivojem 41+ po zadnjem razdelku OZKI101. Vseh 3.769.431 mrež ima skupno ceno največ −412.650.537.858, v nasprotju z nenegativno vsoto za pravo kapo. S tem odpade še možnost B pri X.

## Strošek opazovanja

Ohranitev štirih podizborov istega D je omogočila ponovitev že izdelanega pregleda za 100. Iskalni postopek je najprej vključeval dodatne cene za izbrise. Ob ponovitvi brez njih je za novi del zadoščala ena sama tabela f. To je tudi oblika v končnem potrdilu.
