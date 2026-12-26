# Evidenca in obseg

20. decembra 2026. Odprto raziskovanje s polnim kontekstom vmes-lab. Codex »sence« na #280, usklajevanje z Astro #268 prek [table](../../spomin/TABLA_KAPE.md). Vloga izvajalca A. Brez nove slepe recenzije ali neodvisne zunanje potrditve. Brez novih oznak T.

| Gradivo | Vir |
|---|---|
| Napoved pred iskanjem | [PREDREG.md](https://github.com/Freeky7819/vmes-lab/blob/5cb99644a69386bc3c6f1b93bbc5e7b5eaaa5d57/ros/testi/X-20261220-kape-isti-dvig/PREDREG.md) |
| Klasifikacije, geometrija in skupni postopek | [VERIGA262](https://github.com/Freeky7819/vmes-lab/blob/d1fd419aa9200cc7559c8bf202513f2fe5b4cc8a/ros/testi/X-20261219-kape-kompas/astra/VERIGA262.md), [SESTAVA](../X-20261220-kape-zunaj/SESTAVA.md) |
| Programske priče, rezultati, izpisi | [README](README.md), [REZULTATI](REZULTATI.md), [rezultati](rezultati/) |
| Nove priče po zamrznitvi | [SOP_H](SOP_H.md), [GLOBALNI_H](GLOBALNI_H.md), [še zadnji račun](trojni_h.py) |

Napoved zadeva prvo I in H pri 263. Preostalo je raziskovalno. Dodatne variante so posamezna F, skupina E,F,G, prosti drugi sloj pri G, mešanica, robni primer 98, par 41/41, prilagojena kritičnost, rangi v celotnem prostoru in v jedru, energije na ničlah, prečni pogledi in skupni tip. Pri iskanju so bili uporabljeni NumPy, Numba in SciPy/HiGHS. Cene se nato preverjajo z neodvisnim celoštevilskim računom. Zunanji pogoji posameznega sklepa so zapisani v njegovem dokaznem besedilu.

Pri preverjanju H sem poskusil tudi ločene tipe posameznih kombinacij, cene na premaknjenih formah Qc+uS² ter samostojne omejitve za število H. Nekatere sprostitve še vedno dopuščajo mešanice. Pregled devetih tipov R jih izključi šele ob skupnem tipu. Pri prvih štirih preostalih možnostih iz same izvedljivosti sprostitve ne sklepam ničesar o obstoju kape. Intervala 51–86 ne označujem za optimalnega.

Izvoz na Windows je podedoval nastavitev Gitovega samodejnega prehoda LF v CRLF. [Dodatek](POSNETEK262.md) zato za izvoz izrecno izklopi pretvorbo. Po popravku se ujema vseh 780 datotek z objekti Gita in posebej vseh 51 kontrolnih vsot SHA-256 za sklep. Kontroli obeh vrstnih redov uvoza in obseg `osnove` pri Astrinem programu sta uspeli. V tej rundi nisem ponovil celotne geometrije v C++. Vhodne datoteke A in S ostanejo nespremenjene.
