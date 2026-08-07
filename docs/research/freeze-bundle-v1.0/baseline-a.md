# Wariant A — certyfikowany stos kompozycyjny

## Status

`PENDING_CERTIFICATION`

## Architektura referencyjna

```text
Agent
  → IAM/PAM
  → API Gateway
  → policy engine
  → approval workflow
  → OMS adapter
  → OMS
```

Wariant A musi używać dostępnych funkcji komponentów i idiomatycznych wzorców.
Nie wolno celowo pomijać mechanizmów, które mogłyby zastąpić funkcję Broker
Intent.

## Certyfikatorzy

| Rola | Osoba | Organizacja | Konflikt interesów | Podpis | Data |
|---|---|---|---|---|---|
| OMS/EMS architect | TBD | TBD | TBD | TBD | TBD |
| IAM/API/policy architect | TBD | TBD | TBD | TBD | TBD |
| Security/compliance architect | TBD | TBD | TBD | TBD | TBD |

## Lista certyfikacyjna

- [ ] Spełnia wspólny kontrakt wymagań.
- [ ] Stosuje właściwe funkcje IAM/PAM.
- [ ] Stosuje właściwe funkcje API Gateway.
- [ ] Stosuje właściwe funkcje policy engine.
- [ ] Wykorzystuje możliwości workflow i OMS.
- [ ] Posiada równoważną obserwowalność i testy.
- [ ] Ograniczenia dostawców są udokumentowane.
- [ ] Glue code został zidentyfikowany i sklasyfikowany.
- [ ] Implementatorzy otrzymali równoważny budżet czasu i wiedzy.
- [ ] Red team nie zidentyfikował sztucznego osłabienia baseline'u.

## Wynik

Dozwolone wartości:

```text
CERTIFIED
CERTIFIED_WITH_LIMITATIONS
REJECTED_BASELINE
```

Aktualny wynik: `NOT_EVALUATED`

## Ograniczenia

TBD — muszą zawierać ograniczenia techniczne, vendor lock-in, brak dostępu do
schematu OMS oraz elementy wynikające z polityki organizacji, a nie z
architektury kompozycyjnej.
