# Security Policy

## Status

Repozytorium jest obecnie projektem RFC. Nie należy używać go do obsługi
realnych zleceń ani przekazywać mu poświadczeń brokerskich.

## Zgłaszanie podatności

Nie publikuj podatności zawierającej sekret, dane rachunku lub instrukcję
obchodzenia zabezpieczeń w publicznym issue. Użyj GitHub Private Vulnerability
Reporting dostępnego w zakładce Security repozytorium.

GitHub Private Vulnerability Reporting jest obecnie włączony dla tego
repozytorium.

Problemy projektowe pozbawione danych wrażliwych można zgłaszać publicznie,
oznaczając je etykietą `security-design`.

## Early independent review (pre-implementation)

Independent security and compliance practitioners are welcome to review the
threat model, capability boundaries and audit-trail design **before any
executable code exists**. This is separate from vulnerability reporting.

- Public review of the architecture, threat model or capability matrix may be
  submitted through a GitHub Discussion or an issue labelled `needs-audit`.
  Findings must not contain secrets, account data or step-by-step bypass
  instructions.
- Concrete, exploitable vulnerabilities must not be reported in a public
  issue. Use Private Vulnerability Reporting from the repository's Security
  tab.

No review, comment or participation constitutes a certification, audit opinion
or formal compliance sign-off.

## Informacje, których nie wolno publikować

- hasła, tokeny, cookie i kody MFA;
- numery rachunków i identyfikatory klienta;
- prawdziwe eksporty portfela i historii;
- prywatne endpointy oraz instrukcje odtwarzania sesji;
- dane osobowe i zrzuty ekranu rachunku;
- szczegóły pozwalające ominąć kontrolę brokera.

## Wymagania dla przyszłej implementacji

- lokalny transport stdio jako ustawienie domyślne;
- sekrety poza promptem, argumentami narzędzi i logami;
- capability registry i minimalne scopes;
- fail-closed przy braku uprawnienia lub danych;
- idempotencja operacji zmieniających stan;
- niezmienna intencja z hash i TTL;
- whitelist rachunków, instrumentów i typów operacji;
- limity ekspozycji oraz niezależny kill switch;
- audit append-only;
- syntetyczne fixtures i testy prompt injection;
- 0 podatności high/critical przed stabilnym wydaniem.

## Operacje zabronione w profilu eMakler

Kod automatyzujący logowanie, MFA, UI albo prywatny transport eMaklera nie
będzie przyjmowany. Dotyczy to między innymi Selenium, Playwright, Puppeteer,
RPA, AutoHotkey i nieoficjalnych wrapperów endpointów.
