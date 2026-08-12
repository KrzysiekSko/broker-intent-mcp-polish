# Broker Intent MCP — Polish

> Broker-neutralny, zgodny z zasadą **compliance-first** serwer MCP do analizy
> portfela, kontroli ryzyka i przygotowywania intencji zleceń dla polskich
> inwestorów.

[![Status: RFC](https://img.shields.io/badge/status-RFC-orange.svg)](docs/rfcs/0001-initial-scope.md)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

## Status projektu

Projekt znajduje się w fazie **RFC / publicznej dyskusji**. Nie zawiera jeszcze
produkcyjnego serwera ani adaptera składającego zlecenia.

Pierwszy profil zgodności dotyczy mBank eMakler/mInwestor. Publiczny audyt nie
potwierdził detalicznego API zleceń, a aktualne regulaminy zabraniają używania
nieautoryzowanych aplikacji automatyzujących. Dlatego profil eMakler jest
świadomie ograniczony do:

- importu danych wyeksportowanych przez użytkownika;
- analizy portfela, historii i P&L;
- kontroli ryzyka;
- tworzenia niezmiennej intencji zlecenia;
- generowania biletu do **ręcznego** wykonania w oficjalnym kanale brokera;
- lokalnego dziennika audytowego.

W profilu detalicznym eMakler nie będą dostępne narzędzia `place_order`,
`modify_order`, `cancel_broker_order`, automatyczne logowanie, reverse
engineering prywatnego API ani automatyzacja UI.

## Dokumenty do konsultacji

- [RFC-0001: zakres i architektura](docs/rfcs/0001-initial-scope.md)
- [Roadmap wdrożenia](docs/ROADMAP.md)
- [Profil zgodności mBank/eMakler](docs/compliance/emakler-profile.md)
- [Analiza API brokerów GPW i architektury MCP](docs/research/gpw-broker-api-landscape-and-mcp-architecture.md)
- [Model zagrożeń](docs/threat-model.md)
- [Tekst otwierający GitHub Discussions](docs/DISCUSSION_SEED.md)
- [Zasady współpracy](CONTRIBUTING.md)
- [Polityka bezpieczeństwa](SECURITY.md)
- [Zastrzeżenia prawne i produktowe](DISCLAIMER.md)

## Proponowana architektura

```text
Klient MCP (Claude/Codex/Cursor)
              |
              v
     Capability/Policy Gateway
        |       |       |
        v       v       v
   Importer   Risk    Intent Store
   CSV/PDF    Engine  + Audit Log
        |       |       |
        +-------+-------+
                |
                v
       Manual Order Handoff
                |
                v
  użytkownik -> oficjalny kanał brokera
```

Adapter wykonawczy może powstać wyłącznie dla oficjalnego, udokumentowanego i
autoryzowanego interfejsu, np. MQL4 w mForex, umownego FIX/DMA albo brokera z
publicznym API. Każdy taki adapter wymaga oddzielnego RFC i audytu.

## Kogo szukamy

Projekt jest w fazie RFC i potrzebuje niezależnych recenzentów — nie deklaracji
poparcia ani zatrudnienia.

- **Independent Compliance/Legal Reviewer** — przegląd zakresu regulacyjnego
  i granic profilu eMakler: [Issue #11](https://github.com/KrzysiekSko/broker-intent-mcp-polish/issues/11).
- **Independent Security Reviewer** — przegląd threat modelu i granic
  capabilities: [PR #9](https://github.com/KrzysiekSko/broker-intent-mcp-polish/pull/9)
  lub nowe issue oznaczone `needs-audit`.
- **Technical Contributor / Domain Expert** — model domenowy, syntetyczne
  fixtures i testy: [Discussion #2](https://github.com/KrzysiekSko/broker-intent-mcp-polish/discussions/2)
  oraz issues oznaczone `help wanted`.

Zasady ról, w tym No Self-Approval i brak obietnicy wynagrodzenia, opisuje
[CALL_FOR_EXPERTS.md](CALL_FOR_EXPERTS.md).

### Who we're looking for

We need independent reviewers, not endorsements: Compliance/Legal
([Issue #11](https://github.com/KrzysiekSko/broker-intent-mcp-polish/issues/11)),
Security/Trust Architecture
([PR #9](https://github.com/KrzysiekSko/broker-intent-mcp-polish/pull/9)),
and Technical Governance contributors
([Discussion #2](https://github.com/KrzysiekSko/broker-intent-mcp-polish/discussions/2)
and issues labelled `help wanted`). See [CALL_FOR_EXPERTS.md](CALL_FOR_EXPERTS.md)
for role scope and the No Self-Approval rule.

## Jak dołączyć do dyskusji

1. Przeczytaj [RFC-0001](docs/rfcs/0001-initial-scope.md).
2. Otwórz GitHub Discussion lub issue typu RFC.
3. Podeprzyj twierdzenia o API linkiem do oficjalnej dokumentacji i datą
   dostępu.
4. Nie publikuj sekretów, numerów rachunków, cookie ani prawdziwych eksportów.

Planowana konsultacja RFC trwa 30 dni. Po niej dokument otrzyma status
`ACCEPTED`, `REVISED` albo `REJECTED`.

## English summary

This is an unofficial, broker-neutral and compliance-first MCP project for
portfolio analytics, pre-trade risk checks and immutable manual order intents.
The retail eMakler profile does **not** automate login, private endpoints or
order execution. Executable adapters require an official broker API and a
separate security/compliance review.

## Zastrzeżenie

Projekt jest nieoficjalny i nie jest powiązany, sponsorowany ani zatwierdzony
przez mBank S.A., Biuro maklerskie mBanku ani innych wymienionych brokerów.
Projekt nie świadczy doradztwa inwestycyjnego. Szczegóły znajdują się w
[DISCLAIMER.md](DISCLAIMER.md).

## Licencja

[Apache License 2.0](LICENSE).
