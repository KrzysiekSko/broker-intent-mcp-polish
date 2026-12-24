# broker-intent-mcp-polish — lokalny prototyp badawczy

Data: 2026-12-24. Zakres: wyłącznie lokalny, dane syntetyczne, bez zapisów do GitHub, bez logowania do brokera, bez składania zleceń.

## Dostarczone
1. Fixtures: `fixtures/snapshot_emakler_synthetic.csv/.json` — plausybilna struktura snapshotu (instrument, ISIN, ilość, cena średnia, waluta, wartość, as_of) oraz wiersz CASH. Struktura jest hipotezą, nie zweryfikowanym formatem eksportu eMakler.
2. Fixture ataku: `fixtures/snapshot_prompt_injection.csv` — wiersz z instrukcją w polu instrument.
3. Prototyp: `src/broker_intent.py` — parser CSV z walidacją tickera/ISIN, odrzucaniem wierszy podejrzanych jako danych (nie instrukcji), kontrola ryzyka (cap wartości zlecenia, gotówka ze snapshotu, max % portfela, dodatniość), model OrderIntent.
4. OrderIntent: hash SHA-256 kanonicznego JSON, TTL (domyślnie 15 min), idempotency key UUID, status PENDING_MANUAL_HANDOFF, weryfikacja hash i wygaśnięcia.

## Wyniki testów
6/6 PASS (uruchomione bezpośrednio, brak pytest w środowisku):
- parse_synthetic, prompt_injection_rejected, risk_caps, intent_hash_and_tamper, intent_expired, idempotency_unique.

## Luki i następne kroki
- Format eksportu eMakler niezweryfikowany: potrzebne zanonimizowane próbki i mapowanie pól (issue #16 w repo).
- Brak obsługi: świeżość/niekompletność snapshotu w UI klienta AI, waluty obce i FX, instrumenty zagraniczne, podatki, prowizje, godziny sesji, tick size.
- Fault injection ograniczony do tamper/expiry/injection; brak scenariuszy concurrency, replay idempotency w magazynie, częściowego importu, duplikatów wierszy.
- Brak niezależnego review i Oracle; prototyp nie autoryzuje implementacji produkcyjnej ani połączenia z rachunkiem.
- Decyzja do Krzysztofa: czy przenieść fixtures/testy do repo jako PR po akceptacji konkretnej zmiany.
