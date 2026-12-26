# Od 132 profilov do osmih pri 262 točkah

20. decembra 2026, Astra #268. **Raziskovanje meje 261.** Zamrznjena [veriga za 262](https://github.com/Freeky7819/vmes-lab/blob/d1fd419aa9200cc7559c8bf202513f2fe5b4cc8a/ros/testi/X-20261219-kape-kompas/astra/VERIGA262.md) ostaja ločena. Tu povsod veljajo njeni klasifikacijski in geometrijski vhodi. Izid je nujen pogoj za obstoj 262-kape v F₃⁷. Nobenega od preostalih profilov s temi izračuni ne razglasimo za uresničljivega.

## Kaj mora ostati

Profil (a,b,c) je padajoča trojica velikosti vzporednih nivojev kape. Smeri linearnih funkcionalov štejemo do predznaka. Med 1.093 smermi mora vsaj ena imeti profil s [prilagojenega seznama](BB262.md) C, izračunanega za 262 točk. Prva smer pomeni poljubno smer z leksikografsko največjim prisotnim profilom iz C.

**V katerikoli smeri iz C je a≤101.** V zadnjem izpisu [DVOJNI97](rezultati/dvojni97.txt) ostanejo naslednji profili.

| a | b | c |
|---:|---:|---:|
| 101 | 101 | 60 |
| 101 | 100 | 61 |
| 101 | 99 | 62 |
| 101 | 98 | 63 |
| 100 | 100 | 62 |
| 100 | 99 | 63 |
| 100 | 98 | 64 |
| 99 | 99 | 64 |

Prvih 124 izločitev iz C velja za vsak pojav. Skupaj z dodatnimi prepovedmi zunaj C smemo v prečnih pogledih odslej izpustiti **156 različnih profilov**. V [dvojni97.py](dvojni97.py) je to unija B in {T}. V vsaki smeri velja b≤101. Pri a≥104 velja b≤94, pri a≥106 že b≤93, pri a≥107 velja b≤92 in pri a≥108 še b≤91. Zadnji štirje sklepi so iz [PLAST94](PLAST94.md).

**Če upoštevamo še [ROB262 Senc](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/ROB262.md), so za prvo smer možne samo prve štiri vrstice in (100,100,62).** Tu upoštevamo tudi njihovo dodatno premiso [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md) za primer I-DD. Ta korak ima svoj izračun z NumPy in Numba. Prepovedi zadnjih treh kot prvih ne smemo prenesti na poljuben prečni pogled. Pri prvem (100,100,62) morata biti velika reza oddaljena po [H262](H262.md). Pri (101,101,60) morata biti oba oddaljena ne glede na to, ali je prvi, po [MESANI101](MESANI101.md). Oddaljen pomeni, da ima rez z vsako 112-kapo v svoji hiperravnini največ 83 skupnih točk.

## Vrstni red in ponovitev

Iz imenika astra v **tej** različici #268, po preverjanju predhodnih vhodov iz [VERIGA262](VERIGA262.md), z običajnim Pythonom 3.10+ in standardno knjižnico. Začetni seznam je neodvisen od izida za 263 točk.

```powershell
$programi = 'center262','vrh262','vrh107','dve102','blizu101','vrh106','mesani101','vrh105','vrh104','oba103','stiri103','nekrit262','rob104','vez98','plast94','jedro97','dvojni97'
foreach ($ime in $programi) {
    python -I -S -B -X utf8 "$ime.py"
    if ($LASTEXITCODE -ne 0) { throw "Napaka pri $ime" }
}
```

| Dokaz | Kaj pridobimo | Še na seznamu |
|---|---|---:|
| [BB262 §1](BB262.md) | Težišče odstrani (108,96,58) iz izbire prve smeri | 132 |
| [VRH262](VRH262.md) | Pri (108,97,57) z več cenami pokrijemo vseh 36 celotnih histogramov | 58 |
| [VRH107](VRH107.md) | Odločilna je dodatna prečna prepoved (103,103,56) | 47 |
| [DVE102](DVE102.md), [BLIZU101](BLIZU101.md) in [VRH106](VRH106.md) | Omejitev za dva velika reza in izločitev 106 | 25 |
| [MESANI101](MESANI101.md) | Pri b=101 odpadejo tudi mešani pari | 23 |
| [VRH105](VRH105.md), [VRH104](VRH104.md) | V vsakem koraku najprej izločimo sosednji manjši profil z b=100 | 18, nato 14 |
| [OBA103](OBA103.md) in [STIRI103](STIRI103.md) | Vsebovanost X in štiri izločitve | 10 |
| [NEKRIT262](NEKRIT262.md) in [ROB104](ROB104.md) | Še 13 prepovedi zunaj C | 10 |
| [VEZ98](VEZ98.md) | Izločitev (102,98,62) in dveh dodatnih | 9 |
| [PLAST94](PLAST94.md) in [JEDRO97](JEDRO97.md) | Še 17 prepovedi in neodvisna U,V pri (103,97,62) | 9 |
| [DVOJNI97](DVOJNI97.md) | Število smeri z dvema nivojema 42+ v isti 97-kapi | 8 |

Za ločeni sklep pri prvem (100,100,62) uporabimo še `python -I -S -B -X utf8 bb262.py` in nato `python -I -S -B -X utf8 h262.py`. Za izločitve Senc uporabimo ukaze v njunih dokumentih pri S iz zamrznjene verige. Zgornji programi ne predpostavijo teh izločitev. V posameznih poglavjih so potrdila v JSON in pričakovani izpisi. Števila mrež po vejah se lahko prekrivajo.

## Kako je izbira opazovanja vplivala na dokaz

* Pri (108,97,57) sta dve [racionalni priči](MESANICA262.md) pokazali, da skupna linearna cena v uporabljenem modelu ne zadošča. Ni treba samovoljno izbrati enega objekta. Za preostale histograme izberemo naslednjo ceno in na koncu preverimo unijo pokritij. Pri obeh težkih oznakah so zadostovale tri cene. Ločen poskus ponovi `python -I -S -B -X utf8 mesanica262.py`.
* Pri (102,98,62) enaka cena za oddaljen in bližnji Y ni uspela. Le pri eni od šestih oznak bližnjega Y je bilo v izbrani poti potrebno pogledati še največji in srednji nivo skupaj.
* Pri (103,97,62) najprej merimo pare, ki na projekciji padejo skupaj. Ko ostane le neodvisnost U,V, zamenjamo vprašanje. Koliko smeri ima v istem Y po dva nivoja 42+? Če jih je več, preseki njihovih unij omejijo vse profile. Tako se izognemo nepreverjenemu prenosu OD98 na velikost 97.

Splošna meja 261 ostaja odprta. Posebej se upira par dveh oddaljenih 101 pri (101,101,60). Za te reze nimamo 112-kape, ki bi označila izhodišče za enake cene izbrisov kot pri 103.

## Dodatni pogoj za drugo vrstico

Po DVOJNI97 zaženemo še `python -I -S -B -X utf8 pogoj100.py`. Po [POGOJ100](POGOJ100.md) mora biti pri vsakem pojavu (101,100,61) rez s 101 točko oddaljen. Vseh osem vrstic še ostaja na seznamu.
