# RFC-0001: Jak zbudować zgodny i bezpieczny MCP dla polskiego inwestora?

Proponujemy nieoficjalny, broker-neutralny projekt `broker-intent-mcp-polish`.
Pierwszy profil dotyczy pracy z danymi i procesem zleceń eMakler/mInwestor.

Projekt nie loguje się do systemów mBanku, nie automatyzuje ich interfejsu i
nie składa zleceń. Jego celem jest import snapshotów, analiza, kontrola ryzyka,
utworzenie niezmiennej intencji oraz wygenerowanie biletu do ręcznego
wykonania.

Automatyczna egzekucja ma być możliwa wyłącznie w osobnym adapterze do
oficjalnego interfejsu, po oddzielnym RFC i audycie.

## Pytania do społeczności

1. Czy capability-first i brak narzędzi wykonawczych w profilu eMakler jest
   właściwą granicą v1.0?
2. Jakie oficjalne eksporty eMakler są dostępne i które pola są stabilne?
3. Jak najlepiej prezentować świeżość i niekompletność snapshotu klientowi AI?
4. Czy intencja z hash, TTL i idempotency key wystarcza dla manual handoff?
5. Jakie testy prompt injection i błędów operatorskich należy dodać?
6. Który broker z oficjalnym API powinien być pierwszym wykonawczym adapterem?
7. Czy ktoś posiada pisemną i możliwą do zacytowania informację od mBanku o
   API, partnerstwie albo dozwolonych integracjach?

## Zasady dyskusji

- Nie publikuj tokenów, cookie, numerów rachunków ani prawdziwych eksportów.
- Nie publikuj metod obchodzenia MFA lub innych zabezpieczeń.
- Nie proponuj automatyzacji UI jako ścieżki produkcyjnej.
- Twierdzenie o API poprzyj dokumentacją i datą dostępu.
- Podatności zgłaszaj przez prywatny kanał z `SECURITY.md`.

Po 30 dniach opublikujemy podsumowanie oraz decyzję `ACCEPTED`, `REVISED` albo
`REJECTED`.

Projekt jest nieoficjalny i nie jest powiązany ani zatwierdzony przez mBank
S.A. lub Biuro maklerskie mBanku.
