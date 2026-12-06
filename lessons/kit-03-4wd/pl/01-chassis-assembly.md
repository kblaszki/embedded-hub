# Lekcja 01 — Podwozie

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/01-chassis-assembly.md)

## Cel

Złożyć dolny pokład z czterema silnikami i mostkiem oraz przygotować górny, jeszcze bez przykręcenia na stałe. Po tej lekcji auto toczy się ręką, a baterie leżą obok.

## Kryteria sukcesu

- [ ] Cztery opony dotykają stołu naraz.
- [ ] Każde koło kręci się ręką i nie ociera o akryl.
- [ ] Lewa para przewodów jest opisana `L`, prawa `R`, obie idą do środka.
- [ ] Górny pokład da się zdjąć bez wyginania akrylu. Port USB jest z boku albo z tyłu.

## Części

| Ilość | Część | id |
| --- | --- | --- |
| 2 | Płyta akrylowa | `chassis-acrylic-4wd` |
| 4 | Silnik TT | `gear-motor-tt` |
| 4 | Uchwyt silnika | `motor-mount-tt` |
| 4 | Opona | `tire-tt` |
| 1 | Mostek L298N | `l298n-motor-driver` |
| 1 | Płytka pod Uno | `uno-mount-plate` |
| 1 | Płytka czujników | `sensor-board-mount-4wd` |
| 1 | Zestaw uchwytów głowicy | `mounting-bracket-set-4wd` |
| 1 | Koszyk 4×AA | `battery-holder-4aa` |
| 1 | Dystanse i śruby | `standoff-screw-kit` |
| 1 | Kartka złożeniowa | `assembly-drawings-4wd` |

Tarcze `encoder-disc-tt` zostaw w woreczku. Bez czujnika szczelinowego tylko ocierają o przewody. Notatka silnika: [gear-motor-tt](../../../inventory/notes/pl/gear-motor-tt.md).

## Podstawowe informacje

Dolny pokład nosi ciężar: cztery silniki i mostek. Górny nosi Uno, koszyk i później głowicę. Między pokładami zostawiasz przejście na przewody sterujące.

Wał napędowy każdego silnika wychodzi na zewnątrz. Przewody wychodzą do środka, w stronę zacisków `OUT`.

## Specyfikacja techniczna

| Rzecz | Wartość |
| --- | --- |
| Napięcie silnika | 3–6 V na blaszkach, nie na GPIO |
| Dwie blaszki | nie ma plusa na obudowie. Zamiana blach odwraca kierunek |
| Opona | wcisk na spłaszczony wał. Siła idzie w obudowę przekładni, nie w akryl |
| Akryl | pęka przy otworze, gdy nakrętka M3 jest dociągana „do oporu” |

## Budowa i pinout

![Plan pokładów](../images/01-chassis-layout.svg)

![Dwie blaszki silnika TT](../../../inventory/notes/images/gear-motor-tt-pinout.svg)

Otwory porównaj z kartką `assembly-drawings-4wd`. Rysunek powyżej mówi, co gdzie stoi, nie zastępuje otworów twojej płyty.

## Zasada działania, krok po kroku

1. Zdejmij papier ochronny z obu stron akrylu, zanim wkręcisz śrubę.
2. Do każdego silnika dwa miękkie przewody, około 12–15 cm, jeśli fabryka ich nie dała. Odciąż je przy obudowie opaską albo kroplą kleju. Pociągnięcie za blaszkę wyrywa styk ze szczotki.
3. Uchwyty `motor-mount-tt` w wycięcia dolnej płyty. Silnik między nimi, wał na zewnątrz.
4. Śruby M3 najpierw lekko, sprawdź symetrię, potem z wyczuciem.
5. Oponę wciśnij osiowo. Kciuk podpiera drugą stronę żółtej obudowy.
6. Mostek na krótkich dystansach na środku dolnej płyty, lutami do góry. `OUT1` i `OUT2` w stronę lewej pary, `OUT3` i `OUT4` w stronę prawej.
7. Oznacz pary `L` i `R`. Zanim zakręcisz górę, przyłóż na sekundę jedną baterię AA do przewodów jednego silnika i taśmą oznacz żyłę, przy której koło jedzie do przodu. To nie jest zasilanie robota. To próba kierunku, sekundowa.
8. Długie dystanse w narożnikach. Uno na płytce `uno-mount-plate`, USB dostępne. Koszyk z tyłu, **bez ogniw**. Górnego pokładu nie skręcaj na stałe do końca lekcji 02. Zaciski mostka mają być widoczne.

## Schemat podłączenia

Elektrycznie jeszcze nic. Mechanicznie:

| Zacisk, od lekcji 02 | Para |
| --- | --- |
| `OUT1` i `OUT2` | przód-lewy i tył-lewy, równolegle |
| `OUT3` i `OUT4` | przód-prawy i tył-prawy, równolegle |

Dwa silniki po jednej stronie mają kręcić w tę samą stronę. Gdy jeden jest założony „do góry nogami”, koła tej strony walczą ze sobą.

## Przykładowy kod

Nie ma. Ręką popchnij dolny pokład. Ma jechać prosto, z oporem przekładni, bez trzasków.

## Co może uszkodzić sprzęt

- Dociągnięcie nakrętki, aż akryl zbielał przy otworze. Płyta pęka przy następnym dokręceniu.
- Wyrwana blaszka silnika. Nowy przewód już się tam nie trzyma.
- Wciskanie opony, gdy druga ręka opiera się o akryl. Płyta pęka przy wycięciu.
- Metalowy dystans w otwór Uno bez izolacji. Ścieżka przy otworze montażowym potrafi się zewrzeć do masy. Nylon albo prześwit, który sprawdzisz wzrokiem.
- Ogniwa w koszyku podczas skręcania. Przewód zahacza o śrubę i robi zwarcie.
- Tarcze enkodera na wewnętrznym wale „na zapas”. Ocierają i klinują koło.

## Weryfikacja

- [ ] Pchnięty dolny pokład toczy się prosto.
- [ ] Cztery koła kręcą się ręką, nakrętki nie stukają.
- [ ] `L` i `R` są opisane, mostek stoi na dystansach, ogniw nie ma w koszyku.
- [ ] Górny pokład trafia na dystanse bez wyginania płyty.

## Dalej

[Lekcja 02 — Pierwszy prąd](02-l298n-motor-driver.md)
