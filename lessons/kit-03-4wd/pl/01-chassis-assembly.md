# Lekcja 01 — Montaż mechaniczny podwozia 4WD

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/01-chassis-assembly.md)

## Cel

Złożyć dwie akrylowe płyty podwozia, cztery silniki z przekładnią TT, uchwyty, koła, mosiężne dystanse, płytkę pod Arduino Uno oraz koszyk na baterie 4×AA w sztywną, równą bazę 4WD z czysto poprowadzonymi przewodami. Na tym etapie jeszcze bez wgrywania kodu.

## Kryteria sukcesu

- [ ] Wszystkie cztery opony równomiernie dotykają płaskiego stołu (podwozie się nie buja).
- [ ] Wszystkie cztery koła obracają się ręką płynnie (z naturalnym oporem przekładni), bez ocierania o uchwyty ani o akryl.
- [ ] Przewody lewej i prawej pary silników są rozdzielone, opisane i wyprowadzone w stronę środka podwozia.
- [ ] Górny pokład ma luz nad radiatorem L298N, a port USB Arduino Uno oraz wyłącznik koszyka baterii są łatwo dostępne.

## Części

| Ilość | Część | `parts.yaml` id | Rola w tej lekcji |
|-------|-------|-----------------|-------------------|
| 2 | Płyta podwozia z akrylu | `chassis-acrylic-4wd` | Dolny pokład (silniki + L298N) i górny (Uno + baterie + głowica) |
| 4 | Silnik z przekładnią TT (3–6 V) | `gear-motor-tt` | Napęd 4WD (Przód-Lewy, Tył-Lewy, Przód-Prawy, Tył-Prawy) |
| 4 | Uchwyt montażowy silnika TT | `motor-mount-tt` | Akrylowe uchwyty typu T mocujące silniki do dolnej płyty |
| 4 | Koło z oponą (~65 mm) | `tire-tt` | Wciskane na zewnętrzne spłaszczone wały silników TT |
| 4 | Tarcza enkodera (opcjonalna teraz) | `encoder-disc-tt` | Zostaw w woreczku aż do Lekcji 09 (chyba że montujesz transoptory) |
| 1 | Płytka montażowa Arduino Uno | `uno-mount-plate` | Podstawa pod Uno na górnym pokładzie |
| 1 | Płytka montażowa czujników | `sensor-board-mount-4wd` | Przednie mocowanie dla 3× czujników linii IR |
| 1 | Zestaw uchwytów montażowych | `mounting-bracket-set-4wd` | Uchwyty serwa SG90 + HC-SR04 (przygotuj na Lekcje 05–06) |
| 1 | Koszyk na baterie 4×AA | `battery-holder-4aa` | Montowany z tyłu (**zostaw baterie WYJĘTE podczas montażu!**) |
| 1 | Dystanse, śrubki i nakrętki | `standoff-screw-kit` | Śrubki M3 i słupki dystansowe między pokładami |
| 1 | Papierowy rysunek złożeniowy 3D | `assembly-drawings-4wd` | Wzór rozkładu otworów dokładnie dla Twojej wersji płyt akrylowych |

## Wymagania wstępne

- [Lekcja 00 — Przegląd zestawu i architektura zasilania](00-kit-overview-and-power.md)

## Budowa mechaniczna — warstwy i rozmieszczenie

![Rozstrzelony widok warstw mechanicznych robota 4WD](../images/kit-03-4wd-exploded-layers.jpg)

![Plan rozmieszczenia elementów: dolny vs górny pokład](../images/pl/01-chassis-layout.svg)

## Na co uważać przy montażu mechanicznym

1. **Akryl jest kruchy!** Zdejmij brązową folię/papier ochronny z obu stron każdej płytki *zanim* przykręcisz śruby. Nakrętki M3 dokręcaj z wyczuciem — zbyt mocne dokręcenie wywołuje pęknięcia wokół wycięć.
2. **Blaszki lutownicze silników TT łatwo wyrwać!** Jeśli Twoje silniki `gear-motor-tt` nie mają jeszcze fabrycznie przylutowanych przewodów, przylutuj miękkie przewody ~12–15 cm i odciąż je małą opaską zaciskową (trytytką) albo kroplą kleju na gorąco przy obudowie. Pociągnięcie za samą blaszkę wyrywa styk ze szczotkotrzymacza!
3. **Symetryczna polaryzacja par silników oszczędza nerwy:**
   - Spójrz na parę po lewej stronie (Przód-Lewy i Tył-Lewy): oba wały wychodzą w **lewo**, więc oba silniki są ustawione tak samo. Połącz ich górne styki razem i dolne razem, aby oba lewe koła kręciły się w **tę samą stronę**.
   - Zrób symetrycznie to samo po prawej stronie (Przód-Prawy + Tył-Prawy).
   - **Pro tip:** zanim przykręcisz górny pokład, przyłóż na sekundę pojedynczą baterię 1,5 V AA do przewodów każdego silnika — od razu sprawdzisz, przy której polaryzacji koło kręci się **do przodu**, i oznaczysz przewód `+` kawałkiem taśmy!
4. **Dlaczego tarcze `encoder-disc-tt` zostawiamy na razie luzem?** Czarne tarcze szczelinowe wciska się na *wewnętrzny* wał silnika TT. Bez czujnika szczelinowego (`optical-break` z Kit 02, omówionego w Lekcji 09) nie spełniają żadnej funkcji, a potrafią ocierać o przewody lub krawędź płyty. Schowaj je do pudełka do Lekcji 09.
5. **Środek ciężkości i wygoda serwisowa:** Ciężkie elementy (`battery-holder-4aa` oraz `l298n-motor-driver`) umieszczaj nisko i blisko osi środka/tyłu, a **port USB Arduino Uno** skieruj na bok lub do tyłu, abyś mógł wgrywać nowe szkice bez rozkręcania pojazdu!

## Montaż krok po kroku

1. **Rozpakuj i obierz akryl:** Zdejmij papier ochronny z obu płyt `chassis-acrylic-4wd`, `uno-mount-plate`, `sensor-board-mount-4wd` oraz uchwytów `motor-mount-tt`.
2. **Przygotuj 4 silniki TT:** Upewnij się, że wszystkie przewody trzymają się pewnie. Długość ~12–15 cm wystarczy, by wygodnie sięgnąć do środka dolnego pokładu.
3. **Przykręć silniki do dolnego pokładu:**
   - Włóż po dwa uchwyty `motor-mount-tt` w wycięcia dolnej płyty dla każdego silnika (porównaj z `assembly-drawings-4wd`).
   - Wsuń każdy `gear-motor-tt` między uchwyty tak, aby **wał napędowy wystawał na zewnątrz**, a przewody wychodziły **do środka** podwozia.
   - Zabezpiecz długimi śrubami M3 z nakrętkami (najpierw lekko, sprawdź symetrię, potem delikatnie dociągnij).
4. **Załóż 4 koła (`tire-tt`):** Dopasuj spłaszczony otwór piasty do wału silnika i wciskaj osiowo, podpierając kciukiem **przeciwną stronę obudowy przekładni** (nigdy nie opieraj siły o akrylową płytę!).
5. **Zamocuj L298N na środku dolnego pokładu (zalecane):** Przykręć `l298n-motor-driver` na 4 krótkich dystansach M3, aby luty pod płytką nie dotykały śrub ani stołu. Ustaw niebieskie zaciski `OUT1/OUT2` w stronę **lewych** silników, a `OUT3/OUT4` w stronę **prawych**!
6. **Wkręć długie słupki dystansowe:** Przykręć 4–6 mosiężnych dystansów w narożnikach i po bokach dolnego pokładu.
7. **Uporządkuj przewody:** Zostaw wolne przelotki między pokładami na przewody sterujące L298N (Lekcja 02). Spięcie przewodów lewej i prawej strony osobno zapobiega pomyłkom.
8. **Przygotuj górny pokład (nie skręcaj na stałe przed Lekcją 02–03!):**
   - Zamocuj `arduino-uno-r3` (na `uno-mount-plate` lub nylonowych dystansach) z wygodnym dostępem do gniazda USB.
   - Zamontuj `battery-holder-4aa` z tyłu górnego pokładu z dostępem do wyłącznika. **Baterie zostaw wyjęte.**
   - Z finalnym przykręceniem górnego pokładu wstrzymaj się aż sprawdzisz kierunek obrotów silników w Lekcji 02 — dostęp do zacisków śrubowych L298N jest 10× wygodniejszy przy zdjętej pokrywie!

## Schemat ideowy

![Schemat ideowy — Lekcja 01 — Montaż mechaniczny podwozia 4WD](../images/schematics/pl/01-chassis-motors-schematic.png)

## Częste błędy

- **Jeden z silników po tej samej stronie zamontowany „do góry nogami”:** Przód-Lewy kręci do przodu, a Tył-Lewy do tyłu — koła walczą ze sobą i blokują napęd!
- **Przykręcenie Arduino Uno bezpośrednio metalowymi dystansami bez podkładek izolacyjnych:** metalowy dystans może zewrzeć ścieżki przy otworach montażowych płytki! Używaj nylonowych dystansów/podkładek albo dokładnie sprawdź prześwit.
- **Zamknięcie górnego pokładu przed przeciągnięciem przewodów baterii i silników:** zmusza do ponownego odkręcania wszystkich 6 słupków.

## Weryfikacja

- [ ] Postaw dolny pokład z kołami na płaskim stole — pchnięty lekko ręką toczy się prosto (z lekkim oporem przekładni).
- [ ] Obróć każde koło powoli ręką — brak trzasków, ocierania i luźnych nakrętek.
- [ ] Pary przewodów lewych i prawych silników są wyraźnie oznaczone (`L` / `R`).
- [ ] Górny pokład pasuje do wszystkich mosiężnych dystansów bez wyginania akrylu.

## Dalej

[Lekcja 02 — Silniki TT i sterownik L298N (mostek H)](02-l298n-motor-driver.md)
