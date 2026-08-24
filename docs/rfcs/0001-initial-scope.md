# RFC-0001: Początkowy zakres Broker Intent MCP

- Status: **Draft**
- Data: **2026-08-07**
- Konsultacja: proponowane 30 dni
- Zakres v1.0: **read-only + risk checks + manual order intent**
- Automatyczna egzekucja eMakler: **poza zakresem**

## 1. Problem

Klienci chcą wykorzystywać aplikacje AI zgodne z Model Context Protocol do
analizy rachunku, kontroli ryzyka i przygotowania zleceń. Nie każdy broker ma
jednak publiczne API. Prywatny ruch aplikacji albo automatyzacja przeglądarki
nie są bezpiecznym ani uprawnionym substytutem kontraktu API.

Pierwszy profil dotyczy detalicznego eMaklera/mInwestora. Na podstawie
publicznych materiałów przyjmujemy, że profil ten nie ma oficjalnego API
zleceń dla własnej aplikacji klienta i nie może używać nieautoryzowanych
aplikacji automatyzujących.

## 2. Proponowana decyzja

Budujemy broker-neutralny rdzeń oraz adaptery o jawnych możliwościach:

1. **eMakler Retail Profile** — import danych, analiza, ryzyko, intencja i
   manual handoff.
2. **Official API Profiles** — przyszłe adaptery tylko do publicznego albo
   umownego interfejsu, po osobnym RFC.
3. **mForex/MQL4** i **mBm FIX/DMA** — osobne tory, ponieważ dotyczą innych
   produktów, uprawnień i modeli ryzyka.

## 3. Cele

- Lokalny MCP do analizy portfela i przygotowywania dyspozycji.
- Capability-first: serwer rejestruje tylko faktycznie dozwolone narzędzia.
- Fail-closed przy braku danych, uprawnienia lub kompletnego kontraktu.
- Niezmienna intencja zlecenia z hash, TTL i idempotency key.
- Pełny audyt decyzji oraz ręcznego potwierdzenia.
- Możliwość dodania legalnego adaptera bez przebudowy domeny.

## 4. Cele negatywne

Projekt nie jest:

- robotem klikającym eMaklera;
- wrapperem prywatnego API;
- narzędziem do przechwytywania sesji lub MFA;
- usługą HFT;
- doradcą inwestycyjnym;
- oficjalnym produktem któregokolwiek brokera.

## 5. Capability matrix

| Profil | Snapshot portfela | Dane rynku | Draft | Egzekucja | Modify/cancel |
|---|---:|---:|---:|---:|---:|
| eMakler — import pliku | tak | z legalnego źródła | tak | **nie** | **nie** |
| mStatica — dane | zależnie od formatu | wg licencji | tak | **nie** | **nie** |
| Broker z publicznym API | wg API | wg API/licencji | tak | po osobnym RFC | po osobnym RFC |
| mForex/MQL4 | wg oficjalnego kanału | tak | tak | po osobnym RFC | po osobnym RFC |
| mBm FIX/DMA | wg umowy | wg umowy | tak | po certyfikacji | po certyfikacji |

Brak możliwości oznacza brak narzędzia w schemacie MCP, a nie flagę
`experimental` ani próbę użycia obejścia.

## 6. Architektura

```text
MCP Client
    |
    v
MCP transport + authentication
    |
    v
Capability / Policy Gateway
    |-----------|-------------|
    v           v             v
Importer    Risk Engine   Intent/Audit Store
    |           |             |
    +-----------+-------------+
                |
                v
        Manual Order Ticket
```

### Moduły

- `mcp-core` — transport, kontrakty i scopes;
- `domain` — instrumenty, pozycje, waluty, koszty i zlecenia;
- `policy-engine` — możliwości, limity i kill switch;
- `risk-engine` — sizing, koncentracja i ekspozycja;
- `intent-store` — hash, TTL i idempotencja;
- `audit-store` — append-only event log;
- `adapter-emakler-import` — oficjalne eksporty użytkownika;
- `adapter-manual-handoff` — bilet do ręcznego wykonania;
- `adapter-market-data` — legalne źródło z jawną licencją;
- `approval-ui` — niezależny podgląd dokładnych parametrów.

## 7. Narzędzia MCP v1

### Import i odczyt

- `import_portfolio_snapshot`
- `import_transaction_history`
- `get_import_status`
- `get_portfolio_snapshot`
- `get_positions`
- `get_cash_balances`
- `get_transaction_history`
- `get_portfolio_pnl`
- `get_data_freshness`

Odpowiedź zawsze wskazuje źródło, timestamp oraz stopień kompletności. Snapshot
nie może być przedstawiany jako stan live.

### Przygotowanie dyspozycji

- `create_order_intent`
- `validate_order_intent`
- `run_pretrade_risk`
- `get_order_cost_estimate`
- `generate_manual_order_ticket`
- `record_manual_execution`
- `cancel_unexecuted_intent`
- `get_audit_events`

### Celowo nieobecne w eMakler Retail Profile

- `place_order`
- `modify_order`
- `cancel_broker_order`
- `login_to_emakler`
- `get_live_broker_session`

## 8. Dwufazowa intencja

### Przygotowanie

`create_order_intent` zapisuje niezmienny dokument zawierający:

- lokalny alias rachunku;
- instrument i rynek;
- stronę, typ, ilość i ceny;
- walutę, szacowane koszty oraz ekspozycję;
- wynik reguł ryzyka;
- `created_at`, `expires_at`, `idempotency_key` i `intent_hash`.

### Manual handoff

`generate_manual_order_ticket` prezentuje dokładnie ten sam hash i wszystkie
parametry. Użytkownik samodzielnie przepisuje je do oficjalnego kanału.
`record_manual_execution` przyjmuje potwierdzenie brokera jako źródło oraz
porównuje jego dostępne pola z intencją. Wynik ma status `MATCH`, `CONFLICT`
albo `UNVERIFIED`; brak potwierdzenia nie może być oznaczony jako wykonanie
zgodne z intencją.

Przyszły oficjalny adapter wykonawczy musi wymagać zatwierdzenia dokładnego
hash, mieć krótki TTL i odrzucać duplikaty.

## 9. Dane i prywatność

- Repozytorium używa wyłącznie syntetycznych lub zanonimizowanych fixtures.
- CSV jest preferowany do obliczeń; PDF pozostaje formatem pomocniczym.
- Nieznana wersja formatu jest odrzucana, nie zgadywana.
- Każda wycena podaje źródło, czas, opóźnienie i licencję.
- Interfejs danych mStatica/DDE nie oznacza prawa do redystrybucji.
- Sekrety i PII nie mogą trafić do promptu, argumentów ani logów.
- Audit event zawiera numer sekwencji, hash poprzedniego zdarzenia i hash
  payloadu; łańcuch jest podpisywany kluczem niedostępnym dla administratora
  storage. Weryfikacja eksportu audytu musi wykrywać brak i zmianę wpisów.
- Role: użytkownik zatwierdza intencję, administrator polityki zmienia reguły,
  a audytor ma dostęp tylko do odczytu. Jedna tożsamość nie może łączyć tych
  ról bez jawnego wyjątku audytowego.
- PII i potwierdzenia brokera są szyfrowane w spoczynku, mają udokumentowany
  okres retencji oraz procedurę eksportu/usunięcia. Klucze są rotowane, a
  kompromitacja klucza lub integralności audytu uruchamia kill switch i
  procedurę incydentową.

## 10. Minimalne kryteria v1.0

- 100% narzędzi ma capability i scope.
- 0 ścieżek logowania lub automatyzacji eMaklera/mInwestora.
- 0 podatności high/critical.
- Każda zmiana stanu ma idempotency key i audit event.
- Test awarii nie tworzy niejednoznacznego stanu.
- Parser odrzuca nieznany format.
- Dokumentacja odróżnia snapshot od danych live.
- Niezależny review bezpieczeństwa i zgodności.

## 11. Warunki STOP

Zatrzymujemy implementację lub wydanie, gdy:

- pojawia się prywatny endpoint albo automatyzacja UI;
- nie można ustalić pochodzenia/licencji danych;
- parser może pomylić rachunek, walutę lub BUY/SELL;
- operacja wykonawcza nie ma idempotencji i niezależnej akceptacji;
- repozytorium zawiera sekrety lub dane realnego rachunku;
- nazwa lub grafika sugeruje oficjalne poparcie brokera;
- regulamin albo pisemna odpowiedź brokera podważa zakres.

## 12. Otwarte pytania

1. Jakie oficjalne formaty eksportu eMakler są dostępne i stabilne?
2. Czy mBank pisemnie dopuszcza lokalny import danych wyeksportowanych przez
   użytkownika do narzędzia analitycznego?
3. Jakie są warunki licencyjne danych mStatica/DDE?
4. Jak prezentować świeżość i niekompletność danych klientowi MCP?
5. Czy adapter mForex powinien być osobnym repozytorium?
6. Jakie oficjalne API polskich brokerów powinno być pierwszym wykonawczym PoC?

## 13. Decyzja proponowana

Przyjąć dokument do 30-dniowej konsultacji. Podczas konsultacji wolno rozwijać
model domenowy, syntetyczne fixtures i prototyp read-only. Narzędzia wykonawcze
pozostają poza kodem do czasu zaakceptowania osobnego RFC i wykazania
oficjalnego uprawnienia.
