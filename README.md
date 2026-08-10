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
- [RFC-0002: Contribution Ledger v0.1 — Discussion Draft](docs/rfcs/0002-contribution-ledger.md)
- [Roadmap wdrożenia](docs/ROADMAP.md)
- [Profil zgodności mBank/eMakler](docs/compliance/emakler-profile.md)
- [Model zagrożeń](docs/threat-model.md)
- [Tekst otwierający GitHub Discussions](docs/DISCUSSION_SEED.md)
- [Zasady współpracy](CONTRIBUTING.md)
- [Status finansowy i wkładu](docs/governance/contribution-status.md)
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

## Jak dołączyć do dyskusji

1. Przeczytaj [RFC-0001](docs/rfcs/0001-initial-scope.md).
2. Otwórz GitHub Discussion lub issue typu RFC.
3. Podeprzyj twierdzenia o API linkiem do oficjalnej dokumentacji i datą
   dostępu.
4. Nie publikuj sekretów, numerów rachunków, cookie ani prawdziwych eksportów.

Planowana konsultacja RFC trwa 30 dni. Po niej dokument otrzyma status
`ACCEPTED`, `REVISED` albo `REJECTED`.

## Governance / Contribution

> **Financial/Contribution Status:** Tokenization system: **NOT IMPLEMENTED**.
> No contributor, author or project-manager balances currently exist.
> `snapshot.csv` is used exclusively for workload tracking, not for reputation
> or payment purposes.

RFC-0002 jest wyłącznie szkicem do dyskusji. Nie uruchamia punktów, Genesis
Block, wynagrodzeń, udziałów ani automatycznego naliczania za role lub aktywność
w GitHubie.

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
