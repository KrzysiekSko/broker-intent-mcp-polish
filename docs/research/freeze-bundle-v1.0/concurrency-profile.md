# Profil współbieżności

## Status

`PENDING_OPERATIONAL_SOURCE`

Poziomów obciążenia nie wolno dobrać po poznaniu wyników. Muszą wynikać z
workflow organizacji lub jawnego profilu syntetycznego.

## Profile

| Profil | Agenci | Concurrent intents | Shared portfolios | Źródło | Status |
|---|---:|---:|---:|---|---|
| C0 Sequential | 1 | 1 | 1 | Metodologiczny | CANDIDATE |
| C1 Team | TBD | TBD | TBD | TBD | PENDING |
| C2 Organization | TBD | TBD | TBD | TBD | PENDING |
| C3 Stress | TBD | TBD | TBD | TBD | PENDING |

## Scenariusze obowiązkowe

- dwie intencje zużywające ten sam limit ekspozycji;
- modyfikacja pozycji pomiędzy risk check i approval;
- jednoczesny approval i revocation;
- równoległy replay tego samego idempotency key;
- zdarzenia dostarczone poza kolejnością;
- contention na jednym portfelu;
- izolacja dwóch rachunków;
- restart lidera lub store podczas zapisu;
- backpressure i przepełnienie kolejki;
- recovery po timeout handoff.

## Invariants

- brak lost updates;
- brak podwójnego handoff;
- łączny limit portfela nie jest przekroczony;
- approval nie dotyczy nieaktualnego stanu;
- wynik nie zależy od przypadkowej kolejności bez jawnej reguły;
- izolacja tenant/account jest zachowana.

## Metryki

- throughput;
- p50/p95/p99 latency;
- conflict/retry rate;
- duplicate rate;
- false VETO wynikający z contention;
- starvation/fairness;
- queue depth;
- saturation point;
- recovery time;
- integralność po recovery.

## Powtórzenia

Liczba powtórzeń dla C1-C3 zostanie wyliczona przed freeze na podstawie
minimalnego wykrywalnego efektu, akceptowanego poziomu błędu i charakteru
niedeterministycznego testu.
