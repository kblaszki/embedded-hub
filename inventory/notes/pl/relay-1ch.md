# Przekaźnik 1-kanałowy

## Podstawowe informacje

- Nazwa: moduł przekaźnika.
- Model: jeden kanał, na płytkach z zestawu zwykle załącza się stanem LOW.
- Typ: aktuator.
- Zastosowanie: włączenie obwodu, który nie ma chodzić przez pin GPIO: żarówka na bezpiecznym napięciu, inny zasilacz, elektrozawór w granicach styków.
- Zasada działania: cewka przyciąga styk. COM to wspólny biegun. NO jest zwarte z COM, gdy cewka pracuje. NC jest zwarte, gdy cewka spoczywa. Optoizolacja na płytce oddziela logikę od styków tylko wtedy, gdy masa cewki i masa obciążenia są naprawdę osobne. Na biurku i tak łączysz masy strony sterującej.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Cewka | 5 V, około 70 mA. Dwa takie moduły naraz to już powód, żeby wziąć zewnętrzne 5 V |
| Wejście | IN, zwykle active-LOW |
| Styk | COM, NO, NC. Napis na obudowie podaje napięcie i prąd. Nie przekraczaj go |
| Dioda | świeci, gdy cewka jest włączona |

## Budowa i pinout

![Przekaźnik: VCC, GND, IN oraz COM, NO, NC](../images/relay-1ch-pinout.svg)

Po stronie niskiej: VCC, GND, IN. Po stronie zacisków: COM, NO, NC. Śrubokręt na zacisku nie jest pin logiczny.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | strona cewki | 5 V cewki |
| GND | strona cewki | masa logiki |
| IN | strona cewki | LOW zwykle włącza |
| COM | zacisk | wspólny biegun obciążenia |
| NO | zacisk | zwarte z COM po załączeniu |
| NC | zacisk | zwarte z COM w spoczynku |

## Zasada działania, krok po kroku

1. LOW na IN puszcza prąd cewki.
2. Styk przeskakuje z NC na NO. Słychać klik.
3. HIGH albo wejście puszczone puszcza styk z powrotem.

## Schemat podłączenia

![Uno: D7 do IN, dioda na NO](../images/relay-1ch-wiring.svg)

Na biurku obciążeniem jest dioda z rezystorem 220 Ω, nie sieć. COM dostaje 5 V, NO idzie przez rezystor na anodę, katoda do masy. IN na D7.

| Arduino Uno | Przekaźnik 1-kanałowy | Uwagi |
| --- | --- | --- |
| 5V | VCC | cewka |
| GND | GND | masa sterowania |
| D7 | IN | active-LOW |
| 5V | COM | bezpieczne demo |
| NO | LED przez 220 Ω | świeci po kliknięciu |

Okablowanie i schemat ideowy: [lekcja 15](/pl/components/15-relay-1ch-switching/).

## Przykładowy kod

Active-LOW. Biblioteka nie jest potrzebna. Nie wstawiaj sieci do tego szkicu.

```cpp
void setup() {
  pinMode(7, OUTPUT);
  digitalWrite(7, HIGH);
}

void loop() {
  digitalWrite(7, LOW);
  delay(500);
  digitalWrite(7, HIGH);
  delay(500);
}
```

Klik i dioda co pół sekundy znaczą, że IN jest active-LOW i NO jest właściwym zaciskiem. Dioda świeci w spoczynku: wpiąłeś NC. Brak kliku: cewka bez 5 V albo bez masy.

## Ograniczenia i problemy

- Styk iskrzy przy obciążeniu indukcyjnym. Do cewki po stronie NO potrzebna jest dioda gasząca.
- Prąd cewki z pinu 5 V, razy kilka modułów, resetuje USB.
- Napięcie sieci na zaciskach szkolnego modułu zostawiam poza tym stołem. Zacznij od 5 V i diody.

## Zastosowania

- Włączenie lampki 5 V albo 12 V z osobnego zasilacza.
- Izolowane włączanie odbiornika, który klika, zamiast buczeć jak tranzystor.

## Źródła

- Lekcja w tym repozytorium: [lekcja 15](/pl/components/15-relay-1ch-switching/).
