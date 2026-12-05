# Pilot IR

## Podstawowe informacje

- Nazwa: pilot podczerwieni.
- Model: pilot z zestawu, bateria pastylkowa w środku.
- Typ: nadajnik ręczny.
- Zastosowanie: klawisze dla `ir-receiver`.
- Zasada działania: klawisz włącza diodę IR impulsami 38 kHz w układzie bitów danego protokołu. Oko tego nie widzi. Aparat telefonu zwykle widzi fioletową kropkę.
- Producent: pilot z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Zasilanie | bateria pastylkowa w pilocie |
| Nośna | około 38 kHz |
| Zasięg | kilka metrów na wprost odbiornika |
| Interfejs | brak przewodów do Uno |

## Budowa i pinout

Brak pinów do płytki. Z przodu ciemne okienko diody. Bateria wsuwa się zgodnie z rysunkiem w komorze.

## Zasada działania, krok po kroku

1. Wciskasz klawisz.
2. Dioda w pilocie mruga nośną 38 kHz.
3. Odbiornik na D2 składa z tego numer przycisku.

## Schemat podłączenia

Pilota nie lutujesz. Celujesz w `ir-receiver`.

Okablowanie i schemat ideowy: [lekcja 17](/pl/components/17-laser-and-ir-remote/).

## Przykładowy kod

Kod jest po stronie odbiornika, w nocie `ir-receiver`.

W aparacie telefonu widać błysk w okienku, gdy klawisz działa, a bateria jest dobra. Brak błysku to pusta bateria albo odwrotnie włożona pastylka.

## Ograniczenia i problemy

- Plastikowe okienko zarysowane i słońce w odbiornik skracają zasięg, nie pilot.
- Kody z innego pilota w domu nie pasują do tabeli, którą spisałeś z tego egzemplarza.

## Zastosowania

- Klawiatura bez przewodów do zestawu z odbiornikiem.

## Źródła

- Lekcja w tym repozytorium: [lekcja 17](/pl/components/17-laser-and-ir-remote/).
