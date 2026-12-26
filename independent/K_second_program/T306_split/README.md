# T306 z razdeljenim iskanjem (26. 12. 2026)

Prvotni ukaz `jedro.py` rešuje T306 na eni niti in ne kaže napredka. Naključni vzorec 30.118 od 11.120.347 podvej (globina 6, strežnik Claude) napove okoli **99 jedrnih ur**; prvi, manjši vzorec (400 podvej) je dal 42, zato je napoved groba.

`razrez.py` iz nespremenjene `vogali.hpp` naredi isto iskanje z izstopom na globini D. Vsaka podveja gre nato skozi prvotno funkcijo `visit`. Pri `d = null` podveje druga na drugo ne vplivajo.

Preverba na znanih testih:

| Test | Celo jedro | Razdeljeno |
|---|---|---|
| T210 | ne, 507.221.799 vozlišč | ne, 507.221.799 |
| T340 | ne, 492.016.243 vozlišč | ne, 492.016.243 |
| T209, T305 | obstaja | obstaja, priča je kapa |

Prekinjen in nadaljevan T210 da isti izid in isto število vozlišč.

Merila se ne spreminjajo. Odgovor »ne« s popolnim številom blokov bo štel kot odgovor jedra K na T306, z izrecno navedbo, da je bilo iskanje razdeljeno in da je ovojnico za razdelitev napisal Claude.

Zagon: `bash t306.sh 8`
