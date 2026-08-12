# Call for Independent Experts / Zaproszenie dla niezależnych ekspertów

> **Status:** public invitation to review an RFC-stage open-source project.
> **Important:** this is not a job offer, legal engagement, audit certificate
> or promise of paid work. Commercial terms require a separate written agreement.

## English

### Project and boundaries

`broker-intent-mcp-polish` is an unofficial, broker-neutral and
compliance-first MCP project for portfolio analytics, pre-trade risk controls
and immutable order intents handed off for manual execution in an authorised
broker channel.

The project is at the **RFC / public-review stage**. It does not contain a
production trading server and does not authorise automated login, private-API
reverse engineering, browser automation or execution through an undocumented
interface.

### Why independent review matters

The project follows **No Self-Approval**: an author or interim owner may prepare
evidence and coordinate work, but may not provide the required independent
approval of the same deliverable. A review outcome should be recorded as
`APPROVE`, `REQUEST_CHANGES` or `BLOCK`, with reasons and a bounded scope.

We welcome independent contributions in three tracks:

1. **Compliance / Legal** — review the proposed Compliance Officer mandate,
   RACI, Stage 0 gates, privacy/data-flow evidence and regulatory applicability.
   Coordination: [Issue #11](https://github.com/KrzysiekSko/broker-intent-mcp-polish/issues/11).
   Material under review: [PR #12](https://github.com/KrzysiekSko/broker-intent-mcp-polish/pull/12).
2. **Security / Trust Architecture** — challenge the threat model, capability
   boundaries, auditability, secret/PII handling, approval separation and
   fail-closed behaviour. Material under review:
   [PR #9](https://github.com/KrzysiekSko/broker-intent-mcp-polish/pull/9).
3. **Technical Governance** — review how requirements become testable controls,
   evidence and release gates; challenge MCP boundaries, schema validation,
   idempotency and manual hand-off assumptions. Start with
   [RFC-0001](docs/rfcs/0001-initial-scope.md), the
   [threat model](docs/threat-model.md) and
   [Stage 0 status](docs/STAGE0_STATUS.md).

Open pull requests are proposals under review, not approved policy.

### What a useful first contribution looks like

A useful contribution can be small: one unsupported assumption, missing source,
inconsistent responsibility, security edge case or testable control. Precise
findings are more valuable than generic endorsements.

Do not publish personal or account data, credentials, confidential legal advice
or non-public broker documentation.

### How to participate

1. Read the relevant issue and source material.
2. For Compliance, comment on [Issue #11](https://github.com/KrzysiekSko/broker-intent-mcp-polish/issues/11).
   For a Security/Technical finding, open a focused issue under
   [CONTRIBUTING.md](CONTRIBUTING.md).
3. State the bounded review scope, any conflict affecting independence, whether
   findings may be public, and one concrete observation or question.
4. Do not post private contact details publicly. A private channel can be
   agreed later if needed.

An observation does not create an employment, advisory, legal or paid-services
relationship. Before substantial work, both sides should agree the deliverable,
independence conditions, licensing/confidentiality boundary and whether the work
is voluntary or covered by a separate commercial agreement.

## Polski

### Projekt i jego granice

`broker-intent-mcp-polish` jest nieoficjalnym, broker-neutralnym projektem MCP
rozwijanym według zasady compliance-first. Obejmuje analizę portfela, kontrolę
ryzyka przedtransakcyjnego i niezmienne intencje zleceń przekazywane do ręcznego
wykonania w autoryzowanym kanale brokera.

Projekt jest w fazie **RFC / publicznego przeglądu**. Nie jest produkcyjnym
systemem transakcyjnym i nie zezwala na automatyczne logowanie, reverse
engineering prywatnego API, automatyzację przeglądarki ani egzekucję przez
nieudokumentowany interfejs.

### Dlaczego potrzebny jest niezależny przegląd

Obowiązuje zasada **No Self-Approval**: autor lub tymczasowy właściciel może
przygotować dowody i koordynować pracę, ale nie może niezależnie zatwierdzić
własnego artefaktu. Wynik powinien mieć postać `APPROVE`, `REQUEST_CHANGES` albo
`BLOCK`, wraz z uzasadnieniem i zakresem.

Zapraszamy do wkładu w trzech ścieżkach:

1. **Compliance / Legal** — mandat Compliance Officer, RACI, bramki Etapu 0,
   dowody dotyczące prywatności/przepływów danych i regulatory applicability.
   Punkt koordynacji: [Issue #11](https://github.com/KrzysiekSko/broker-intent-mcp-polish/issues/11),
   materiał: [PR #12](https://github.com/KrzysiekSko/broker-intent-mcp-polish/pull/12).
2. **Security / Trust Architecture** — threat model, granice capabilities,
   audytowalność, sekrety/PII, rozdział akceptacji i zachowanie fail-closed.
   Materiał: [PR #9](https://github.com/KrzysiekSko/broker-intent-mcp-polish/pull/9).
3. **Technical Governance** — przełożenie wymagań na testowalne kontrole,
   dowody i bramki wydań; granice MCP, walidacja schematów, idempotencja i
   ręczne przekazanie intencji. Materiały: [RFC-0001](docs/rfcs/0001-initial-scope.md),
   [model zagrożeń](docs/threat-model.md), [Etap 0](docs/STAGE0_STATUS.md).

Otwarte PR-y są propozycjami do przeglądu, nie zatwierdzoną polityką.

### Jak dołączyć

Wartościowy pierwszy wkład może wskazywać jedno niepoparte założenie, brakujące
źródło, niespójną odpowiedzialność, konkretny edge case lub testowalną kontrolę.

1. Przeczytaj właściwy issue i materiały.
2. Dla Compliance skomentuj Issue #11; dla ustalenia Security/Technical otwórz
   precyzyjne issue zgodnie z `CONTRIBUTING.md`.
3. Podaj ograniczony zakres przeglądu, konflikt wpływający na niezależność,
   możliwość publicznego zapisania ustaleń i jedną konkretną obserwację.
4. Nie publikuj prywatnych danych kontaktowych, danych klientów, rachunków,
   sekretów, poufnych porad prawnych ani niepublicznej dokumentacji brokera.

Zgłoszenie uwagi nie tworzy stosunku pracy, doradztwa, usług prawnych ani
odpłatnej współpracy. Większy zakres wymaga osobnego uzgodnienia rezultatu,
niezależności, licencji, poufności i warunków komercyjnych lub dobrowolności.
