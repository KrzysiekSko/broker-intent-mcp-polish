# Compliance Officer — mandat Etapu 0

Status: `P0 — przed decyzją bramki Etapu 0`
Powiązane zadanie: [#11](https://github.com/KrzysiekSko/broker-intent-mcp-polish/issues/11)

## Cel i mandat

Compliance Officer prowadzi rejestr wymagań zgodności dla Etapu 0 i wydaje
rekomendację bramki `Accepted`, `Revised` albo `Rejected`. Rola nie wydaje
opinii prawnej i nie zastępuje niezależnego Legal/Compliance review.

## Odpowiedzialności i RACI

| Decyzja / artefakt | PO | Compliance Officer | Legal Counsel | Security Reviewer | Independent Oracle |
|---|---|---|---|---|---|
| Regulatory Applicability Matrix | A | R | C/A* | C | C |
| DPIA screening, ROPA/data-flow decision | C | R | A* | C | C |
| Evidence register i compliance backlog | A | R | C | C | C |
| Audit checklist i gate recommendation | A | R | C | C | C |
| `Accepted` / `Revised` / `Rejected`, zmiana scope | A | R | A* | C | C |

`A*` oznacza niezależną akceptację wymaganą przed usunięciem statusu `TBD` w
macierzy regulacyjnej. PO nie może samodzielnie zmienić scope ani statusu
`PENDING_PUBLIC_REVIEW`.

## Wejścia i wyniki

Wejścia: RFC-0001, STAGE0_STATUS, threat model, profil eMakler, rejestr
eksportów oraz Freeze Bundle: `regulatory-scope.md` i `requirements.md`.

Wyniki: aktualne applicability matrix, DPIA screening/DPIA decision,
data-flow/ROPA decision, evidence register, compliance requirements backlog,
audit checklist i udokumentowana gate recommendation. Każdy wpis zawiera
właściciela, status, źródło, datę dostępu/przeglądu i ślad akceptacji.

## Granice mandatu

Rola nie autoryzuje realnych danych, rachunków, logowania, automatyzacji UI,
poświadczeń brokera ani wykonania zleceń. Nie interpretuje dokumentu jako
zezwolenia prawnego na produkcyjną integrację.

## STOP/VETO i eskalacja

Compliance Officer zgłasza `STOP` i eskaluje do Legal Counsel oraz PO, gdy:

- źródło pierwotne podważa zakres read-only/import/manual handoff;
- wymaganie regulacyjne pozostaje `TBD` bez niezależnego reviewera i źródła;
- pojawia się realne konto, PII, sekret lub ścieżka wykonawcza;
- dowód audytowy, retencja lub approval nie spełnia wymaganego poziomu.

Weto zatrzymuje publikację lub implementację objętą ryzykiem do czasu pisemnej
decyzji Legal Counsel i odnotowania jej w evidence register.

## Cadence i odbiór

Przegląd odbywa się przy zmianie źródła, scope, modelu zagrożeń lub przed
decyzją bramki — minimum raz w Etapie 0. Odbiór wymaga kompletności wyników,
zgodności warunków STOP z RFC-0001 i niezależnego zapisu `APPROVE`,
`REQUEST_CHANGES` albo `BLOCK` przez osobę inną niż autor.
