# Minimalny model zagrożeń

## Chronione aktywa

- dane rachunku i historia transakcji;
- tożsamość użytkownika;
- parametry intencji zlecenia;
- limity i polityki ryzyka;
- spójność audit trail;
- przyszłe poświadczenia oficjalnych adapterów.

## Główne zagrożenia

| Zagrożenie | Skutek | Kontrola |
|---|---|---|
| Prompt injection w imporcie | manipulacja wynikiem/narzędziem | dane traktowane jako dane, schematy i allowlista operacji |
| Zamiana BUY/SELL lub rachunku | błędna dyspozycja | niezmienny hash i niezależny ekran |
| Replay po timeout | duplikat | idempotency key i stan intencji |
| Stary snapshot | decyzja na nieaktualnych danych | freshness gate i jawny timestamp |
| Błędny tick/lot/waluta | zła ilość lub koszt | instrument contract i fail-closed |
| Modyfikacja pliku | niespójny audyt | checksum pliku i provenance |
| Wyciek PII/sekretu | przejęcie rachunku | redakcja, lokalne storage i zakaz logowania |
| Zbyt szeroki scope MCP | eskalacja uprawnień | capability registry i least privilege |
| Równoległe wywołania | race condition | transakcje DB i optimistic locking |
| Kompromitacja klienta AI | nadużycie narzędzi | policy engine niezależny od modelu |
| Administrator zmienia audit trail | utrata dowodowości | łańcuch hashy, podpis poza storage i niezależna weryfikacja eksportu |
| Fałszywe ręczne wykonanie | błędny stan i ślad decyzji | potwierdzenie brokera, porównanie pól i status `MATCH`/`CONFLICT`/`UNVERIFIED` |
| Łączenie ról | obejście kontroli | separacja użytkownika, administratora polityki i audytora |

## Niezmienniki

1. Model AI nigdy nie jest granicą bezpieczeństwa.
2. Brak capability oznacza brak narzędzia.
3. Snapshot nie jest danymi live.
4. Jedna intencja ma jeden hash i skończony TTL.
5. W profilu eMakler wykonanie zawsze pozostaje ręczne.
6. Żaden import nie może zawierać instrukcji zmieniającej politykę serwera.
7. Zmiana albo usunięcie audit event musi być wykrywalne przy weryfikacji
   łańcucha i podpisu.
8. Brak potwierdzenia brokera oznacza `UNVERIFIED`, a nie potwierdzone
   wykonanie.

## Testy przed v1.0

- property/fuzz tests parserów i liczb granicznych;
- prompt-injection corpus w CSV/PDF;
- retry, duplikaty i równoległość;
- crash pomiędzy każdym etapem zapisu;
- waluty, locale, DST i strefy czasowe;
- błędne aliasy instrumentów i nieczynny rynek;
- kontrola logów pod kątem PII i sekretów;
- ręczny test rozpoznawania parametrów przez użytkownika.
