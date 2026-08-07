# State machine intencji

## Status

`CANDIDATE — niezatwierdzony przez independent oracle.`

## Stany

| Stan | Znaczenie |
|---|---|
| `DRAFT` | Niekompletna propozycja, bez możliwości handoff |
| `PROPOSED` | Kompletna wersja oczekująca na walidację/approval |
| `NEEDS_CHANGES` | Wymagana nowa wersja intencji |
| `PARTIALLY_APPROVED` | Część wymaganych decyzji została wydana |
| `APPROVED_WITH_CONDITIONS` | Approval zależy od maszynowo sprawdzalnych warunków |
| `APPROVED` | Wszystkie wymagania spełnione dla konkretnego hasha |
| `REJECTED` | Intencja odrzucona |
| `EXPIRED` | Minął termin ważności |
| `REVOKED` | Cofnięto approval albo delegację |
| `INVALIDATED` | Zmieniły się chronione dane, polityki lub warunki |
| `HANDOFF_PENDING` | Rozpoczęto przekazanie do kontrolowanej granicy |
| `HANDED_OFF` | Przekazanie zostało jednoznacznie potwierdzone |
| `HANDOFF_UNCERTAIN` | Brak jednoznacznego potwierdzenia; ponowienie zablokowane |
| `CANCELLED` | Intencja anulowana przed zakończeniem |

## Główne przejścia

```text
DRAFT → PROPOSED
PROPOSED → NEEDS_CHANGES | REJECTED | EXPIRED
PROPOSED → PARTIALLY_APPROVED
PARTIALLY_APPROVED → APPROVED_WITH_CONDITIONS | APPROVED | REJECTED
APPROVED_WITH_CONDITIONS → APPROVED | INVALIDATED | EXPIRED
APPROVED → HANDOFF_PENDING | REVOKED | INVALIDATED | EXPIRED
HANDOFF_PENDING → HANDED_OFF | HANDOFF_UNCERTAIN
HANDOFF_UNCERTAIN → HANDED_OFF | CANCELLED
NEEDS_CHANGES → DRAFT nowej wersji
INVALIDATED → DRAFT nowej wersji
```

## Invariants

1. Tylko `APPROVED` może przejść do `HANDOFF_PENDING`.
2. Approval obowiązuje wyłącznie dla `canonical_content_hash`, który podpisał
   approver.
3. Zmiana chronionego pola tworzy nową wersję i unieważnia approval.
4. `expires_at` jest sprawdzane przy proposal, approval i handoff.
5. `HANDOFF_UNCERTAIN` blokuje automatyczne ponowienie do czasu rozstrzygnięcia.
6. Terminalne stany nie mogą wrócić do wcześniejszego stanu; korekta tworzy
   nową intencję z `supersedes_intent_id`.
7. Brak wymaganych danych, polityki albo quorum powoduje fail-closed.
8. Stan intencji nie jest równoznaczny ze stanem zlecenia w OMS.

## Pola chronione

Co najmniej:

- actor i delegation;
- target/account;
- instrument, side, quantity i typ zlecenia;
- ceny i time-in-force;
- snapshot danych;
- wersja i hash polityki;
- wynik kontroli ryzyka;
- wymagane role i quorum;
- termin ważności.

## Partial i conditional approval

Partial approval nie zezwala na handoff. Warunki approval muszą być możliwe do
sprawdzenia deterministycznie. Warunek opisany wyłącznie językiem naturalnym
pozostawia intencję w stanie wymagającym dodatkowej decyzji.

## Rigidity trap

Automat ogranicza skutki uboczne, ale nie zabrania agentowi utworzenia nowej
wersji, odpowiedzi na VETO ani zaproponowania korekty. Agent nie może zmienić
historii, poziomu kontroli ani treści zatwierdzonej wersji.

## Nierozstrzygnięte kwestie

- granica pól istotnych i nieistotnych;
- wymogi quorum dla konkretnych procesów;
- sposób reprezentacji wieloetapowego approval;
- prawna siła poszczególnych metod potwierdzenia;
- zachowanie przy częściowym wykonaniu po stronie OMS.
