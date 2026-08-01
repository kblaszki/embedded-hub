# Lekcja NN — Tytuł

| Pole | Wartość |
|------|---------|
| **Stage** | Fundamentals \| Inputs \| Outputs \| Displays \| Sensors \| Buses \| Motion \| Wireless \| Integration |
| **Etap (PL)** | Podstawy \| Wejścia \| Wyjścia \| Wyświetlacze \| Czujniki \| Magistrale \| Ruch \| Bezprzewodowo \| Integracja |
| **Status** | Planned \| Draft \| Ready |
| **Parts focus** | id z `parts.yaml` uczone w tej lekcji |

**Uwaga językowa:** id części, API Arduino, piny (`D8`, `5V`, `GND`) i nazwy plików zostają po angielsku. Komentarze w kodzie — angielski.

## Cel

Jeden jasny efekt w 1–2 zdaniach (co potrafisz po zakończeniu).

## Kryteria sukcesu

- [ ] Potrafisz … (obserwowalne, sprawdzalne)
- [ ] Potrafisz …
- [ ] Potrafisz …

## Części

| Ilość | Nazwa | `parts.yaml` id |
|-------|-------|-----------------|
| 1 | — | `id` |

Używaj wyłącznie id ze statusem `owned` z [inventory/parts.yaml](../../../inventory/parts.yaml), chyba że lekcja jawnie wskazuje wishlist.

## Wymagania wstępne

- Brak albo linki do wcześniejszych lekcji w tym torze (np. [01-…](01-….md)).
- **Nie** wymagaj lekcji z [kit-01-uno](../../kit-01-uno/).

## Pojęcia

Teoria na głębokość potrzebną dla tego komponentu: rola elektryczna, API mikrokontrolera jeśli dotyczy.

## Okablowanie

| MCU / szyna | Pin części | Uwagi |
|-------------|------------|-------|
| — | — | — |

Napięcie, polaryzacja, common anode/cathode, pull-up/pull-down — tutaj.

## Minimalny szkic

Krótki, wystarczająco kompletny szkic Arduino (albo „bez firmware — tylko układ”). Preferuj Uno 5 V, chyba że lekcja jest pod ESP32.

```cpp
void setup() {
  // …
}

void loop() {
  // …
}
```

## Częste błędy

- Pułapka 1 i jak ją rozpoznać
- Pułapka 2

## Weryfikacja

Jak potwierdzić działanie: LED / Serial / multimetr / zachowanie silnika.

## Dalej

1. Naturalna kolejna lekcja (tytuł + dlaczego)
2. Opcjonalnie druga
3. Opcjonalnie trzecia

---

## Rozszerzenia opcjonalne

Dodawaj tylko gdy pomagają. Skille author/expand mogą je wstawiać.

### Bezpieczeństwo

Silniki, cewki, 3.3 V vs 5 V, limity prądu, radiator.

### Pomiary

Prawo Ohma, oczekiwane prądy/napięcia, pomiar multimetru.

### Biblioteki

Nazwa, źródło instalacji (Library Manager / URL), kluczowe API.

### Warianty płytek

Uno vs ESP32 — piny i napięcia dla tego samego pomysłu.

### Lutowanie

Kiedy lut / goldpin pomaga; we wczesnych lekcjach opcjonalne.

### Druk 3D

Uchwyt / obudowa pod robota lub stację.

### Pomysły na kombinacje

Inne posiadane części (id + jedno zdanie).

### Wskazówki pod projekty końcowe

Jak ta umiejętność wraca w stacji pogodowej, RC lub robocie.

### Zobacz też

Opcjonalny link do [projects/NN-name](../../../projects/). Nigdy nie wymagaj kit-01 jako prerequisite.

---

**Dostępne też:** [English](../en/NN-title.md) (podmień na prawdziwą ścieżkę przy tworzeniu lekcji).
