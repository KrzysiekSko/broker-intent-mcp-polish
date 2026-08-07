# Wariant D — test absorpcji przez OMS

## Status

`PENDING_SYSTEM_SELECTION`

## Pytanie

Czy rozszerzalny albo AI-native OMS może przejąć funkcje Broker Intent taniej i
bez utraty wymaganej niezależności?

## Wymagany materiał empiryczny

- konkretny produkt lub projekt OMS;
- oficjalna dokumentacja API i rozszerzeń;
- mapowanie wszystkich pól `OrderIntent`;
- prototyp jednej pełnej ścieżki;
- analiza cyklu życia, approval i audytu;
- koszt implementacji i utrzymania;
- lista funkcji, których OMS nie może przejąć.

## Macierz absorpcji

| Funkcja | Native | Extension | External component | Unsupported | Dowód |
|---|---:|---:|---:|---:|---|
| Model intencji | TBD | TBD | TBD | TBD | TBD |
| Policy context | TBD | TBD | TBD | TBD | TBD |
| Risk result | TBD | TBD | TBD | TBD | TBD |
| Human approval binding | TBD | TBD | TBD | TBD | TBD |
| Idempotency/replay | TBD | TBD | TBD | TBD | TBD |
| Structured audit trail | TBD | TBD | TBD | TBD | TBD |

## Interpretacja

- absorpcja większości funkcji: pivot do specyfikacji lub wzorca;
- wartość wyłącznie przy legacy OMS: adapter/sidecar;
- potrzeba niezależności od wielu OMS: argument za wspólnym komponentem;
- brak prototypu: wynik pozostaje opinią Q4 i nie wpływa na primary endpoint.
