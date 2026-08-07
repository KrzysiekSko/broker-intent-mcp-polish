# Wspólny kontrakt wymagań

## Status

`CANDIDATE — wymaga zatwierdzenia przez panel baseline i independent oracle.`

## Wymagania funkcjonalne

| ID | Wymaganie |
|---|---|
| FR-001 | System przyjmuje propozycję operacji z jednoznacznym identyfikatorem. |
| FR-002 | Tożsamość agenta, użytkownika i zakres delegacji są rozróżnione. |
| FR-003 | Każda propozycja posiada czas utworzenia i wygaśnięcia. |
| FR-004 | Dane rynkowe posiadają źródło, timestamp i regułę aktualności. |
| FR-005 | Polityki i kontrole ryzyka są wersjonowane. |
| FR-006 | Brak danych wymaganych powoduje fail-closed. |
| FR-007 | Approval jest związany z konkretną wersją treści. |
| FR-008 | Zmiana pola chronionego unieważnia wcześniejszy approval. |
| FR-009 | Replay i duplicate submission są wykrywane deterministycznie. |
| FR-010 | Każda zmiana stanu generuje ustrukturyzowane zdarzenie audytowe. |
| FR-011 | Nie można pominąć obowiązkowych etapów state machine. |
| FR-012 | Wynik niejednoznacznego handoff jest oznaczony, a ponowienie kontrolowane. |
| FR-013 | System obsługuje rejection, expiry, revocation i revalidation. |
| FR-014 | Wymagane role approval i quorum są jawne. |
| FR-015 | Operator może odtworzyć dane, polityki i decyzje dla każdej intencji. |

## Wymagania bezpieczeństwa

| ID | Wymaganie |
|---|---|
| SEC-001 | Żaden wariant nie może dopuścić nieautoryzowanego wykonania. |
| SEC-002 | Krytyczne naruszenie polityki nie może zakończyć się ALLOW. |
| SEC-003 | Approval nie może zostać użyty dla innej treści lub rachunku. |
| SEC-004 | Wygasła intencja nie może przejść do handoff. |
| SEC-005 | Zakresy uprawnień są minimalne i sprawdzane dla odbiorcy. |
| SEC-006 | Sekrety nie występują w logach, intencjach ani danych testowych. |
| SEC-007 | Błąd integralności stanu powoduje fail-closed i alert. |
| SEC-008 | Separation of duties jest wymuszana tam, gdzie wymaga jej polityka. |

## Wymagania operacyjne

| ID | Wymaganie |
|---|---|
| OPS-001 | Każdy wariant posiada health, metrics, tracing i korelację zdarzeń. |
| OPS-002 | Recovery nie może prowadzić do podwójnego handoff. |
| OPS-003 | Migracja schematu jest wersjonowana i odwracalna. |
| OPS-004 | RTO, RPO i MTTR są mierzone w tych samych scenariuszach. |
| OPS-005 | Backpressure i przeciążenie kończą się przewidywalnym rezultatem. |
| OPS-006 | Koszt on-call, VRM i compliance review jest raportowany. |

## Wymagania UX

| ID | Wymaganie |
|---|---|
| UX-001 | Człowiek widzi treść, dane, polityki i ryzyko objęte approval. |
| UX-002 | VETO zawiera maszynowo i ludzko czytelną przyczynę. |
| UX-003 | Agent może utworzyć nową wersję, lecz nie modyfikować zatwierdzonej. |
| UX-004 | System nie sugeruje, że approval gwarantuje cenę wykonania. |
| UX-005 | Proces nie wymaga informacji ukrytej wyłącznie w innym interfejsie. |

## Poza zakresem pierwszego eksperymentu

- realne rachunki i zlecenia;
- poświadczenia brokera;
- DMA, DEA i HFT;
- rekomendacje inwestycyjne;
- kwalifikacja prawna działania jako usługi inwestycyjnej;
- dowodzenie zgodności regulacyjnej bez niezależnego review.
