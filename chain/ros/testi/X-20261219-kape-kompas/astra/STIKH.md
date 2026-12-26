# Kdaj ima lahko H bližnji rez

Astra, 20. decembra 2026. **V hipotetični 262-kapi ima vsaka smer H=(100,100,62) vsaj en oddaljen veliki rez. Če drugi veliki rez ni oddaljen, je vsebovan v 112-kapi. V oddaljenem rezu je tedaj najmanj 18 hiperravnin z vsaj 41 točkami. Med hiperravninami s točno 41 točkami obstaja vsaj devet neurejenih parov s presekom na vsaj 16 točkah.** Izrek velja ob poljubni prisotnosti E=(101,101,60) in F=(101,100,61).

```text
python -I -S -B -X utf8 stikh.py
```

[Program](stikh.py), [potrdilo](stikh.json), [izpis](rezultati/stikh.txt). Za ta korak zadošča standardna knjižnica Pythona 3.10+. Prejšnji geometrijski in klasifikacijski vhodi ostanejo, med njimi tudi C++ izračuni. Nobenega novega pregleda stikov pri 100 ne predpostavljamo.

## Razcep in vhodi

Po [PRESEK](PRESEK.md) in [HIST100](HIST100.md) je vsak veliki rez H v razredu M ali D. M pomeni vsebovanost v 112-kapi, D presek največ 83 z vsako 112-kapo. Če imamo M, ga vzamemo za prvo vrstico X. Druga velika vrstica je Y. Uporabimo 156 že prepovedanih profilov iz [PREOSTANE262](PREOSTANE262.md) do vključno DVOJNI97. Za E uporabimo [MESANI101](MESANI101.md), za F [POGOJ100](POGOJ100.md), [FG262](FG262.md) in HIST100. Vsi veliki rezi E in F, torej tudi 100 v F, so v D. Nobena od teh izločitev ne uporablja sedanjega rezultata.

V obeh vejah vzamemo obe siti iz [VRH263](VRH263.md) s pragom 102 in 27 označenih točk iz [SIDRO](SIDRO.md). Osnovno ceno izračuna `trije263.params`. Za D pri 100 uporabimo [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OD98.md), za D pri 101 zlasti [STO_ENA §§2–4](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/STO_ENA.md).

| X,Y | Mreže | Največja cena |
|---|---:|---:|
| M,M | 4.541.188 | −69.688.168.702 |
| M,D in v Y največ 17 nivojev 41+ | 3.490.500 | −45.521.095.115 |

### Oba vsebovana

V prvi vrstici sta označeni obe središči. Za X uporabimo vseh 924 podizborov šestih izmed dvanajstih izbrisanih točk po [VRH265](VRH265.md). Funkcija `restore` tamkajšnji izračun izvede pri 100 točkah. Kadar je v prečni smeri profil E ali F, mora vsaka njena plast s 100 ali 101 točko ustrezati oddaljenosti. Pri 100 sme imeti drugi največji števec največ 41. Pri 101 velja isto in če je največji vsaj 43, je drugi največ 39. V smeri z indeksom k so te trojice

    (xᵢ, yᵢ₊ₖ, zᵢ₋ₖ),   i = 0,1,2.

To omeji natanko tiste mreže, pri katerih isti šop gledamo hkrati iz H in iz E ali F. Posebnega pogoja za G ni treba dodati. Pri teh omejitvah je cena strogo negativna za vsako mrežo in bi imela na pravem objektu nenegativno vsoto.

### En vsebovan, drugi oddaljen

V drugi vrstici tabele ne potrebujemo nobene dodatne prečne omejitve za E in F, niti šestčlanskih podizborov. Če bi v Y bilo največ 17 nivojev 41+, bi imela cena

    17 − 364·#{i : yᵢ ≥ 41}

nenegativno vsoto. Z utežjo 63.681.214.988 iz potrdila in drugimi členi bi morala na vsaj eni mreži skupna cena doseči nič. Pregled da nasprotje. Zahteva najmanj 18 nivojev je torej dokazana.

Po OD98 je večji od 41 največ eden. Izberimo 17 hiperravnin s točno 41 točkami. Na vsaki točki Y preštejmo, na koliko izbranih hiperravninah leži. Vsota števcev je 697, zato je vsota binomskih koeficientov drugega reda najmanjša pri 3 šesticah in 97 sedmicah. To da 2.082. Isti seštevek dobimo po velikostih presekov 136 parov. Če bi vsi preseki imeli največ 15 točk, bi dobili največ 2.040. Posamezni presek ima največ 20 točk po štirirazsežni meji, pri vzporednem paru je prazen. Za razliko 42 potrebujemo vsaj ⌈42/5⌉=9 parov s 16 ali več točkami.

Iz numeričnega iskanja z več pogoji je izhajala še višja zahteva. Tukaj uporabljamo le dokazani prag iz navedene tabele. Za odpravo bližnje H bi zadoščala izključitev zahtevanih presekov.
