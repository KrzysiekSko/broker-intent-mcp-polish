# Roadmap wdrożenia

## Etap 0 — publiczne RFC, dni 1–30

- publikacja zakresu, źródeł i threat modelu;
- włączenie GitHub Discussions i przypięcie wątku RFC;
- zebranie informacji o oficjalnych eksportach i API;
- brak kodu łączącego się z rachunkiem.

Bramka: RFC otrzymuje status `Accepted`, `Revised` albo `Rejected`.

## Etap 1 — domena i provenance, tygodnie 5–6

- modele AccountSnapshot, Position, CashBalance, Transaction, Instrument,
  OrderIntent, RiskDecision i AuditEvent;
- kanoniczne liczby, waluty i czas;
- capability registry;
- syntetyczne fixtures;
- ADR o profilu eMakler read-only/manual.

Bramka: property tests dla ilości, cen, walut i zaokrągleń.

## Etap 2 — importer, tygodnie 7–8

- importer oficjalnego CSV po potwierdzeniu formatu;
- parser PDF dopiero po stabilizacji CSV;
- wersjonowanie formatu, duplikaty i brakujące pola;
- raport jakości i świeżości;
- redakcja PII.

Bramka: nieznany format jest odrzucany; fixtures nie zawierają prawdziwych
danych.

## Etap 3 — MCP read-only alpha, tygodnie 9–10

- transport stdio;
- narzędzia importu, pozycji, gotówki, historii i P&L;
- scopes `portfolio:import` i `portfolio:read`;
- kontraktowe testy odpowiedzi.

Bramka: każda odpowiedź pokazuje źródło i czas snapshotu.

## Etap 4 — order intent beta, tygodnie 11–13

- hash, TTL i idempotency key;
- policy/risk engine;
- walidacja parametrów i kosztorys;
- manual order ticket;
- rejestr ręcznego wykonania;
- niezależny ekran zatwierdzania.

Bramka: zmiana jednego pola unieważnia hash; brak poświadczeń brokera.

## Etap 5 — hardening, tygodnie 14–16

- prompt-injection i abuse tests;
- retry, concurrency, crash recovery;
- CodeQL, Dependabot, secret scanning i SBOM;
- przegląd prawny/regulaminowy;
- backup/restore i incident response.

Bramka: 0 high/critical oraz niezależny review.

## Etap 6 — v1.0

Zakres stabilny:

- lokalny serwer MCP;
- import i analiza snapshotów;
- kontrola ryzyka;
- manual order ticket;
- kompletny audit trail.

Poza zakresem:

- automatyczne zlecenia eMakler/mInwestor;
- scraping i prywatne API;
- zdalny multi-tenant SaaS;
- automatyczne rekomendacje inwestycyjne.

## Tory opcjonalne

- `mForex/MQL4` — osobny RFC i testy na koncie demo.
- `mBm FIX/DMA` — dopiero po umowie, specyfikacji i certyfikacji.
- `official-retail-api` — adapter do brokera z publicznym API jako wykonawczy
  proof of concept.
