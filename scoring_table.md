Scoring table (MVP)

Cel: przypisanie punktów za wkład, które zasilają reputację i snapshot do ewentualnej tokenizacji.

Priorytety (waga bazowa):
- P0 = 100 pkt
- P1 = 40 pkt
- P2 = 15 pkt
- P3 = 5 pkt

Akcje (przykład mapowania):
- Zamknięcie issue przypisanego do autora (fix): bazowa waga priority * 1.0
- Merge PR (feature/bugfix): bazowa waga * 1.2
- Code review aproved: +5 pkt
- Triage (oznaczenie priorytetu/owner): +3 pkt
- Dokumentacja / zmiana README merged: P2 base * 0.5
- Security audit / vulnerability fix: P0 base * 1.5

Bonuses i korekty:
- Peer validation: +10% jeśli >=2 approvals
- Penalizacja spam/invalid: -100% (manual override)

Progi badge (reputacja soulbound):
- Contributor Bronze: 100 pkt
- Contributor Silver: 500 pkt
- Contributor Gold: 1500 pkt

Uwagi:
- Punkty są agregowane per GitHub login i zapisywane w snapshot CSV.
- Maintainer/committee może manualnie korygować wartości (audit log).