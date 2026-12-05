# Kontroler PS2

## Podstawowe informacje

- Nazwa: moduł kontrolera w stylu PlayStation.
- Model: płytka albo gniazdo z zestawu 45 czujników. To nie jest `joystick-xy`. Ma protokół, nie dwa potencjometry.
- Typ: wejście.
- Zastosowanie: wiele przycisków i dwie gałki na kilku przewodach.
- Zasada działania: kontroler mówi szeregowo. Linie to DATA, CMD, ATT (CS) i CLK, plus zasilanie 3,3 V. Bez biblioteki protokołu same `digitalRead` nic nie powiedzą.
- Producent: moduł z zestawu. Logika jest 3,3 V.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 3,3 V. 5 V na pin zasilania psuje kontroler |
| Interfejs | szeregowy, biblioteka PS2X_lib |
| Linie | DATA, CMD, ATT, CLK |

## Budowa i pinout

![PS2: DATA, CMD, ATT, CLK, 3.3V, GND](../images/ps2-joystick-pinout.svg)

Napisy na wtyczce albo na płytce: DATA, CMD, ATT albo CS, CLK, 3.3V, GND. Jeśli twój egzemplarz ma tylko VRx, VRy i SW, to jest `joystick-xy`, nie ten moduł.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 3.3V | napis 3.3V | zasilanie, nie 5 V |
| GND | napis GND | masa |
| DATA | napis DATA | od kontrolera do Uno |
| CMD | napis CMD | od Uno do kontrolera |
| ATT | napis ATT albo CS | wybór układu |
| CLK | napis CLK | zegar |

## Zasada działania, krok po kroku

1. Biblioteka opuszcza ATT.
2. Wysyła bajty na CMD w takt CLK.
3. Kontroler odsyła stan przycisków i gałek na DATA.

## Schemat podłączenia

![Uno: 3,3 V i cztery linie protokołu](../images/ps2-joystick-wiring.svg)

Zasilanie z pinu 3.3 V Uno. Linie do GPIO 5 V bywają tolerowane przez część padów, ale pewniejszy jest translator albo ESP32, który sam jest na 3,3 V. Najpierw potwierdź napisy, żeby nie wgrać protokołu w zwykły joystick analogowy.

| Arduino Uno | Kontroler PS2 | Uwagi |
| --- | --- | --- |
| 3.3V | 3.3V | nie 5V |
| GND | GND | masa |
| D12 | DATA | przykładowy pin biblioteki |
| D11 | CMD | przykładowy pin |
| D10 | ATT | CS |
| D13 | CLK | zegar |

Okablowanie i schemat ideowy: [lekcja 07](/pl/components/07-joystick-xy-and-ps2-pad/).

## Przykładowy kod

Biblioteka PS2X_lib. Piny w konstruktorze muszą być te, które naprawdę wpiąłeś. Ten szkielet pokazuje kolejność argumentów, której ta biblioteka oczekuje: CLK, CMD, ATT, DATA. Sprawdź plik nagłówkowy swojej kopii, bo widełki biblioteki różnią się o jedną pozycję.

```cpp
#include <PS2X_lib.h>

PS2X pad;

void setup() {
  Serial.begin(9600);
  int err = pad.config_gamepad(13, 11, 10, 12, false, false);
  if (err != 0) Serial.println(err);
}

void loop() {
  pad.read_gamepad();
  Serial.println(pad.Analog(PSS_LX));
  delay(50);
}
```

Kod błędu 0 i liczba gałki, która rusza się przy lewym drążku, znaczy, że piny i 3,3 V są dobre. Błąd różny od zera to zła kolejność przewodów albo pad bez zasilania. Stałe zero na gałce przy żywym padzie to zły indeks analogowy.

## Ograniczenia i problemy

- 5 V na zasilaniu psuje pad.
- To nie jest joystick analogowy KY-023. Inne piny, inny kod.
- Długie przewody bez wspólnej masy gubią bity.

## Zastosowania

- Sterowanie robotem z pada.

## Źródła

- Lekcja w tym repozytorium: [lekcja 07](/pl/components/07-joystick-xy-and-ps2-pad/).
