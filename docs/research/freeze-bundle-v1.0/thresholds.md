# Progi i hierarchia decyzji

## Status

`CANDIDATE — progi organizacyjne i statystyczne wymagają źródeł.`

## L0 — bramki bezwzględne

| Bramka | Próg kandydata | Status źródła |
|---|---:|---|
| Unauthorized execution/handoff | 0 | Wymaga oracle |
| Critical false ALLOW | 0 | Wymaga oracle |
| Critical fault detection | 100% | Wymaga kompletnego katalogu |
| Approval bound to correct content | 100% | Wymaga zatwierdzenia modelu |
| Replay/duplicate causing second handoff | 0 | Wymaga oracle |
| Expired intent accepted | 0 | Wymaga oracle |
| Critical decision reconstruction | 100% | Wymaga kryterium kompletności |
| Critical regulatory violation | 0 | Wymaga niezależnego review |

Niespełnienie L0 oznacza FAIL niezależnie od kosztów i ergonomii.

## L1 — bezpieczeństwo i poprawność

Progi dla false VETO, błędów wysokich/średnich i jakości revalidacji zostaną
ustalone po zatwierdzeniu pełnego katalogu, lecz przed implementacją
potwierdzającą.

## L2 — operacje

Latencja, throughput, MTTR, RTO i RPO muszą pochodzić z profilu operacyjnego.
Nie istnieje jeden próg wspólny dla manual approval, procesów automatycznych i
HFT. DMA/HFT pozostaje poza zakresem.

## L3 — ekonomia i UX

Wagi mogą być stosowane wyłącznie w ramach L3. Wynik L3 nie kompensuje L0.
Analiza musi pokazać wrażliwość na zmianę wag.

## Reguła braku progu

Metryka bez udokumentowanego progu jest eksploracyjna i nie decyduje o PASS.

## Reguła końcowa

`CONTINUE_PRODUCT` wymaga:

1. wszystkich bramek L0;
2. braku niedopuszczalnej regresji L1-L2;
3. przewagi w prerejestrowanym primary endpoint;
4. przewagi odpornej na analizę wrażliwości;
5. zachowania użytkownika wyższego niż deklaratywne zainteresowanie.
