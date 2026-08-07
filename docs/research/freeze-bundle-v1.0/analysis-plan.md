# Plan analizy

## Status

`CANDIDATE — wymaga statistical review przed zamrożeniem.`

## Fazy

### Eksploracyjna

Dozwolone są zmiany modelu, state machine, scenariuszy i UX. Wyników nie wolno
przedstawiać jako confirmatory evidence.

### Potwierdzająca

Wszystkie artefakty, dane, progi i skrypty analizy są zamrożone. Zmiana tworzy
nową wersję badania.

## Projekt porównania

- wspólny kontrakt dla A, B i C;
- niezależne zespoły albo układ AB/BA;
- równy budżet czasu i dostępu do ekspertów;
- evaluatorzy nie znają preferowanego wariantu;
- ten sam katalog faults i dane syntetyczne;
- osobny test D, niewłączany automatycznie do primary endpoint.

## Małe próby

- deterministic unit/fault case: binarny wynik oraz reprodukcja między buildami;
- concurrency/nondeterministic case: liczba powtórzeń wynikająca z analizy mocy,
  minimalnego wykrywalnego efektu albo oczekiwanej częstości błędu;
- brak wystarczającej liczebności ogranicza wniosek do benchmarku
  inżynieryjnego.

## Statystyka

Przed freeze reviewer uzupełnia:

- minimalny wykrywalny efekt;
- non-inferiority margins;
- liczbę powtórzeń;
- primary i secondary endpoints;
- korektę wielokrotnych porównań;
- metodę przedziałów ufności;
- zasady braków i outlierów;
- sensitivity analysis.

## Koszty

Raportowane oddzielnie:

- build/change cost;
- run/operations cost;
- VRM/compliance cost;
- incident expected cost;
- opportunity cost.

Wartości Q4-Q5 nie mogą samodzielnie przesądzić o wyniku.

## Interpretacja

| Wynik | Decyzja |
|---|---|
| B przechodzi L0 i daje odporną przewagę | `CONTINUE_PRODUCT` |
| Model wartościowy, runtime bez przewagi | `PIVOT_SPECIFICATION` |
| Wartość głównie przy zamkniętym OMS | `PIVOT_ADAPTER_SIDECAR` |
| OMS może przejąć funkcje | `TRANSITIONAL_BRIDGE` |
| A/C równie dobre lub lepsze | `KILL` |

## Zakres wnioskowania

Wynik obowiązuje wyłącznie dla przebadanych wariantów, jurysdykcji, profilu
obciążenia, danych i wersji bundle'a. Nie stanowi uniwersalnego dowodu
konieczności Broker Intent.
