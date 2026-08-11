# Security Backlog v0.1 — pakiet startowy dla eksperta

- Status: **Candidate backlog — not GitHub Issues**
- Data bazowa: **2026-08-10**
- Otwarte issues w repozytorium podczas audytu: **0**
- Właściciele zadań: **UNASSIGNED**
- Implementacja zabezpieczeń: **wymaga osobnych issues/PR i review**
- Zakres PO Security: wymagania, priorytety i dowody; bez zastępowania
  niezależnego eksperta Security lub Compliance

## 1. Cel i granice dokumentu

Dokument przekształca istniejący threat model, roadmapę, politykę bezpieczeństwa
i wymagania compliance w kandydacki backlog. Ma skrócić onboarding przyszłego
eksperta, ale nie jest raportem z testów penetracyjnych, opinią prawną ani
zatwierdzeniem architektury.

Repozytorium nie ma obecnie 24 otwartych issues. Pozycje poniżej nie są
zgłoszeniami GitHub, nie mają przypisanych osób i nie mogą być raportowane jako
wykonane. Każda pozycja zaakceptowana do realizacji otrzyma osobne issue z
zamrożonym zakresem i dowodami.

## 2. Reguły priorytetów Security

| Priorytet | Znaczenie | Przykładowa bramka |
|---|---|---|
| P0 | aktywny incydent albo bezpośrednia możliwość utraty sekretu, danych lub nieautoryzowanej operacji | natychmiastowe zatrzymanie, rotacja/revocation, containment |
| P1 | kontrola wymagana przed wejściem w etap przetwarzający realne dane lub udostępniający narzędzia MCP | blokuje odpowiednią bramkę roadmapy |
| P2 | ważne utwardzenie zmniejszające ryzyko, ale bez aktywnego exploita i bez naruszenia bramki | planowane w najbliższym etapie |
| P3 | usprawnienie, automatyzacja lub dokumentacja bez istotnego wpływu na bieżące ryzyko | backlog |

### 2.1 Automatyczna eskalacja do P0

Pozycja staje się P0 niezależnie od tabeli, gdy wystąpi co najmniej jedno:

- sekret, token, cookie, MFA albo prawdziwy eksport rachunku trafia do repo,
  logów lub artefaktów;
- pojawia się ścieżka `place/modify/cancel order` dla eMaklera;
- wykryto aktywne obejście capability/policy gate;
- integralność intencji, audytu lub danych rachunku została naruszona;
- publicznie ujawniono PII lub instrukcję obchodzenia zabezpieczeń brokera.

Aktualnie nie ma dowodu na aktywny P0. Istniejący
[`threat-model.md`](../threat-model.md) jest szkieletem wymagającym niezależnego
review przed etapami implementacyjnymi, ale nie blokuje dokumentacyjnego Etapu
0.

## 3. Global Definition of Done

Żadna pozycja Security nie jest `DONE` wyłącznie na podstawie deklaracji lub
podpisu. Minimalny zestaw dowodów obejmuje:

1. zaakceptowane kryteria i jawny zakres;
2. implementację albo decyzję dokumentacyjną powiązaną z PR/ADR;
3. test pozytywny i negatywny na danych syntetycznych;
4. dowód działania kontroli w CI lub kontrolowanym środowisku;
5. brak nierozwiązanych P0/P1 w zakresie zadania;
6. opis ryzyka rezydualnego i rollbacku;
7. review osoby innej niż autor;
8. akceptację Security Expert dla kontroli technicznych oraz Compliance
   Officer dla interpretacji prawnej, gdy zadanie dotyczy danych osobowych lub
   regulacji.

Test jednostkowy może udowodnić działanie redakcji, ale nie udowadnia sam w
sobie zgodności z RODO. Ocena zgodności wymaga określenia celu, podstawy,
zakresu danych, retencji, ról i ryzyka.

## 4. Strumień A — Compliance & Privacy

### SEC-A1 — Inwentaryzacja danych i data-flow map

- Priorytet: **P1 przed importem realnych danych**
- Etap: 0–2
- Owner role: Compliance Officer
- Supporting roles: PO Security, Backend Lead, Security Expert
- Zależności: brak

Zakres:

- źródła, formaty i klasy danych;
- aktywa, procesy, magazyny, logi, artefakty CI i miejsca eksportu;
- role administratora/procesora i cel przetwarzania do potwierdzenia przez
  Compliance;
- retencja, usuwanie, backup i dostęp;
- granice danych syntetycznych, zanonimizowanych i realnych.

DoD:

- wersjonowany diagram przepływu i rejestr pól danych;
- każde pole ma klasyfikację, cel, odbiorcę i okres retencji;
- nieznane pole realnego importu powoduje fail-closed;
- Compliance zatwierdza zakres albo rejestruje otwarte ryzyko;
- do zamknięcia SEC-A1 repo używa wyłącznie danych syntetycznych.

### SEC-A2 — PII redaction i minimalizacja danych

- Priorytet: **P1 przed użyciem realnego eksportu**
- Etap: 2
- Owner role: Backend Lead
- Approvers: Security Expert + Compliance Officer
- Zależności: SEC-A1

Zakres:

- allowlista pól wejściowych zamiast polegania wyłącznie na regexach;
- deterministyczna redakcja PII i sekretów przed logowaniem/artefaktami;
- fail-closed dla nieznanego formatu;
- osobne zasady dla numerów rachunków, identyfikatorów klienta, adresów,
  nazwisk, tokenów, cookies i danych transakcyjnych.

DoD:

- testy jednostkowe, property/fuzz i corpus negatywny na syntetycznych danych;
- test wykazuje brak surowych wartości we wszystkich logach i artefaktach;
- opublikowane metryki false negative/false positive dla zamrożonego corpus;
- nieznane pole lub błąd redaktora zatrzymuje import;
- logi przechowują jedynie minimalne, pseudonimizowane identyfikatory;
- Security potwierdza kontrolę techniczną, Compliance potwierdza interpretację
  celu, minimalizacji i retencji;
- nie użyto prawdziwych danych jako fixture.

### SEC-A3 — Privacy logging, retencja i kontrola dostępu

- Priorytet: **P1 przed Etapem 3**
- Etap: 2–3
- Owner role: Backend Lead
- Approvers: Security Expert + Compliance Officer
- Zależności: SEC-A1, SEC-A2

DoD:

- schemat logu zawiera dozwolone pola i jawnie zabrania payloadów importu;
- test CI skanuje logi i artefakty pod kątem syntetycznych canary secrets/PII;
- role i minimalne scope są udokumentowane i testowane negatywnie;
- retencja oraz usuwanie mają testowalną procedurę;
- dostęp do danych jest audytowany bez rejestrowania samej treści danych.

### SEC-A4 — DPIA screening i decyzja compliance

- Priorytet: **P1 przed realnymi danymi**
- Etap: 1–2
- Owner role: Compliance Officer
- Supporting role: Security Expert
- Zależności: SEC-A1

DoD:

- zapisano, czy planowane przetwarzanie wymaga DPIA i na jakiej podstawie;
- jeżeli DPIA jest wymagana, została zakończona przed realnym przetwarzaniem;
- kontrolki z DPIA mają identyfikatory powiązane z backlogiem;
- nierozwiązane wysokie ryzyko blokuje przejście bramki.

## 5. Strumień B — Infrastructure & CI/CD Hardening

### SEC-B1 — Baseline ustawień bezpieczeństwa repozytorium

- Priorytet: **P1**
- Etap: 0–1
- Owner role: DevOps Engineer
- Approver: Security Expert
- Zależności: brak

Zakres:

- ruleset `main`, wymagane review i zakaz force-push;
- minimalne Actions permissions;
- CODEOWNERS i odpowiedzialność za security-sensitive paths;
- prywatne zgłaszanie podatności;
- ustawienia dependency graph, Dependabot, secret scanning, push protection i
  code scanning — z uwzględnieniem funkcji dostępnych dla planu repozytorium.

DoD:

- wyeksportowana, datowana macierz ustawień i dostępności funkcji;
- `main` wymaga review i zielonych kontroli dla zmian kodowych;
- administratorzy i wyjątki są jawne;
- brak stwierdzenia „włączone” bez dowodu z ustawień/API;
- plan kompensacyjny istnieje dla funkcji niedostępnej na aktualnym planie.

### SEC-B2 — Secret scanning i procedura wycieku

- Priorytet: **P1**
- Etap: 0–1
- Owner role: DevOps Engineer
- Approver: Security Expert
- Zależności: SEC-B1

DoD:

- skan obejmuje repo, PR-y oraz historię zgodnie z wybraną kontrolą;
- syntetyczny, nieważny canary secret wywołuje oczekiwany alert/blokadę;
- brak użycia aktywnego sekretu do testu;
- istnieje playbook revoke/rotate/contain/notify z ownerem i SLA;
- bypass push protection, jeżeli możliwy, wymaga jawnego uzasadnienia i review;
- wyniki skanów nie ujawniają pełnej wartości sekretu.

### SEC-B3 — SCA, dependency policy i SBOM

- Priorytet: **P1 przed pierwszą zależnością produkcyjną**
- Etap: 1–5
- Owner role: DevOps Engineer
- Approver: Security Expert
- Zależności: SEC-B1

DoD:

- istnieje deterministyczny manifest/lockfile dla każdej zależności;
- dependency graph i alerting mają potwierdzony stan;
- PR dodający zależność podlega dependency review lub kontroli kompensacyjnej;
- polityka blokuje nierozwiązane znane high/critical przed wydaniem;
- wyjątek ma ownera, termin, uzasadnienie i kontrolę kompensacyjną;
- generowany jest wersjonowany SBOM SPDX lub równoważny;
- obecny brak zależności zewnętrznych jest udokumentowany, a nie traktowany jako
  stałe zwolnienie z kontroli.

### SEC-B4 — Code scanning i bezpieczny workflow GitHub Actions

- Priorytet: **P1 przed kodem produkcyjnym**
- Etap: 1–5
- Owner role: DevOps Engineer
- Approver: Security Expert
- Zależności: SEC-B1

DoD:

- code scanning jest uruchamiany dla wspieranych języków albo istnieje
  udokumentowana kontrola zastępcza;
- Actions są pinowane do pełnych SHA;
- każdy job deklaruje minimalne permissions i timeout;
- niesprawdzone dane PR nie są wykonywane z dostępem do sekretów;
- kontrola wykrywa zamrożony przykład podatności testowej;
- false positives mają jawny proces triage, bez globalnego wyłączania reguł.

### SEC-B5 — Provenance, artefakty i wydania

- Priorytet: **P2 przed v1.0**
- Etap: 5–6
- Owner role: DevOps Engineer
- Approver: Security Expert
- Zależności: SEC-B3, SEC-B4

DoD:

- artefakty mają checksum i wskazują commit/workflow źródłowy;
- SBOM jest powiązany z wydaniem;
- podpis/attestation jest weryfikowany w procedurze wydania, jeśli funkcja jest
  dostępna;
- rollback i odtworzenie poprzedniego wydania zostały przetestowane.

### SEC-B6 — Incident response, backup i restore

- Priorytet: **P1 przed realnymi danymi**
- Etap: 2–5
- Owner role: Security Expert
- Supporting roles: DevOps Engineer, Compliance Officer
- Zależności: SEC-A1, SEC-B1

DoD:

- playbook obejmuje sekret, PII, supply chain, integralność intencji i utratę
  danych;
- role, kanał eskalacji, severity oraz decyzja prawna są rozdzielone;
- RTO/RPO są zapisane i potwierdzone restore drill;
- ćwiczenie tabletop ma protokół, wnioski i ownerów działań;
- publiczne issue nie jest kanałem dla wrażliwej podatności.

## 6. Strumień C — Threat Modeling & Verification

### SEC-C1 — Niezależny review threat modelu

- Priorytet: **P1 przed Etapem 1**
- Etap: 0–1
- Owner role: Security Expert
- Supporting roles: PO Security, Backend Lead, Compliance Officer
- Zależności: SEC-A1

Zakres review:

- aktywa, aktorzy, granice zaufania i data flows;
- prompt injection i traktowanie importu jako danych;
- capability isolation, scope minimization i fail-closed;
- local MCP compromise oraz bezpieczeństwo stdio/proxy;
- confused deputy, token passthrough, SSRF i audience validation dla przyszłego
  transportu HTTP;
- integralność intencji, approval, replay, idempotencja i audit trail;
- race conditions i kompromitacja klienta AI.

DoD:

- wersjonowany diagram granic zaufania;
- każde zagrożenie ma ownera, kontrolę, test i ryzyko rezydualne;
- Security Expert akceptuje model albo publikuje blokujące findings;
- Compliance zatwierdza tylko mapowanie wymogów prawnych, nie techniczną
  skuteczność kontroli;
- nierozwiązane P0/P1 blokują wejście do implementacji.

### SEC-C2 — Fault/abuse catalog i Independent Oracle

- Priorytet: **P1 przed Etapem 3**
- Etap: 1–4
- Owner role: Security Expert
- Supporting role: Backend Lead
- Zależności: SEC-C1

DoD:

- zamrożony katalog obejmuje prompt injection, stale/wrong-account snapshot,
  BUY/SELL swap, błędny lot/tick/walutę, replay, duplicate, partial write,
  concurrency i policy bypass;
- oczekiwany wynik `ALLOW/VETO/CONFIG_ERROR` jest określony przed testem;
- Independent Oracle nie jest autorem testowanej kontroli;
- wynik zawiera wykrywalność, false negatives, czas reakcji i ślad audytowy.

### SEC-C3 — Capability i policy invariants

- Priorytet: **P1 przed Etapem 3**
- Etap: 1–3
- Owner role: Backend Lead
- Approver: Security Expert
- Zależności: SEC-C1

DoD:

- nieobecna capability oznacza brak narzędzia, nie ukrytą flagę;
- negatywne testy potwierdzają odmowę dla brakującego scope;
- profil eMakler nie rejestruje `place_order`, `modify_order` ani
  `cancel_broker_order`;
- model AI nie może zmienić polityki przez import, prompt lub argument narzędzia;
- policy decision i źródło konfiguracji są audytowalne bez ujawnienia sekretów.

### SEC-C4 — Integralność intencji i współbieżność

- Priorytet: **P1 przed Etapem 4**
- Etap: 4
- Owner role: Backend Lead
- Approver: Security Expert
- Zależności: SEC-C2, SEC-C3

DoD:

- zmiana każdego pola krytycznego zmienia hash i unieważnia approval;
- TTL, idempotency key i optimistic locking mają testy graniczne;
- retry/duplicate/crash nie tworzą dwóch ważnych intencji;
- approval wskazuje dokładny hash i wygasa razem z intencją;
- audit zapisuje wynik bez możliwości cichej korekty starego rekordu.

### SEC-C5 — Human approval i rozpoznawalność parametrów

- Priorytet: **P2 przed Etapem 4**
- Etap: 4
- Owner role: Product Owner
- Approvers: Security Expert + Compliance Officer
- Zależności: SEC-C4

DoD:

- ekran pokazuje rachunek, instrument, stronę, ilość, cenę, koszty, TTL i hash;
- test użytkownika wykrywa zamianę BUY/SELL, rachunku lub ceny;
- approval nie może objąć niewidocznych ani później zmienionych pól;
- system jasno komunikuje manualne wykonanie i brak integracji eMakler;
- wynik testu UX ma mierzalny czas, błędy i liczbę niepoprawnych akceptacji.

## 7. Zależności Security ↔ Compliance

| Obszar | Security Expert | Compliance Officer | Wspólna bramka |
|---|---|---|---|
| PII redaction | skuteczność techniczna, bypass, testy | cel, minimalizacja, retencja, podstawa | SEC-A2 |
| Logging | integralność, dostęp, wyciek | zakres danych i retencja | SEC-A3 |
| DPIA | zagrożenia i kontrole | decyzja prawna i dokument DPIA | SEC-A4 |
| Incident response | containment, forensics, recovery | ocena naruszenia i obowiązki notification | SEC-B6 |
| Threat model | granice zaufania i skuteczność kontroli | mapowanie wymogów i ryzyka regulacyjnego | SEC-C1 |
| Human approval | integralność i odporność na zmianę | treść ujawnień i odpowiedzialność | SEC-C5 |

Żadna z ról nie podpisuje obszaru kompetencyjnego drugiej. Wspólna akceptacja
oznacza dwa niezależne zakresy oceny, nie zamienne podpisy.

## 8. Proponowana kolejność pierwszych issues

Po akceptacji tego backlogu należy utworzyć issues w kolejności:

1. `security-baseline-repository-settings` — SEC-B1;
2. `docs-data-flow-and-data-inventory` — SEC-A1;
3. `docs-independent-threat-model-review` — SEC-C1;
4. `security-secret-scanning-and-response` — SEC-B2;
5. `compliance-dpia-screening` — SEC-A4;
6. `security-capability-policy-invariants` — SEC-C3.

Pozostałe pozycje są tworzone dopiero przed etapem, który blokują. Sam dokument
nie tworzy issues ani nie przypisuje właścicieli.

## 9. Dashboard onboardingowy eksperta

Przyszły ekspert powinien w pierwszym dniu otrzymać:

- [`SECURITY.md`](../../SECURITY.md);
- [`threat-model.md`](../threat-model.md);
- [`ROADMAP.md`](../ROADMAP.md);
- [profil eMakler](../compliance/emakler-profile.md);
- Freeze Bundle v1.0, w szczególności fault catalog, conflicts of interest i
  concurrency profile;
- ten kandydacki backlog;
- aktualny eksport ustawień GitHub Security i listę otwartych findings;
- syntetyczne fixtures oraz ostatnie wyniki testów, gdy powstaną.

Minimalne pytania wejściowe:

1. Które założenie o granicy zaufania jest najsłabsze?
2. Które P1 powinno zostać obniżone lub podniesione i na podstawie jakiego
   scenariusza ataku?
3. Jakie kontrole są niemożliwe do zweryfikowania w obecnym Etapie 0?
4. Które wymagania należy przenieść do Compliance zamiast Security?
5. Jaki zakres niezależnego review i testów jest potrzebny przed Etapem 1?

## 10. Metryki i raportowanie

Raport Security powinien pokazywać:

- liczbę otwartych P0/P1 i ich wiek;
- procent backlogu z ownerem, DoD i dowodem;
- czas od wykrycia sekretu do revoke/containment w ćwiczeniu;
- liczbę high/critical SCA i code scanning wraz z wyjątkami;
- pokrycie fault catalog i liczbę false negatives;
- datę ostatniego threat-model review;
- wynik ostatniego restore drill;
- liczbę realnych danych/sekretów w fixtures, logach i artefaktach — oczekiwane
  `0`.

Metryki Security nie są reputacją, Proof of Work ani podstawą wynagrodzenia.

## 11. Źródła normatywne i techniczne

- [RODO — Rozporządzenie (UE) 2016/679, w szczególności art. 5, 25, 32 i 35](https://eur-lex.europa.eu/legal-content/PL/TXT/?uri=CELEX%3A32016R0679)
- [MCP Security Best Practices — wersja dokumentacji 2026-07-28](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [GitHub security features](https://docs.github.com/en/code-security/getting-started/github-security-features?apiVersion=2022-11-28)
- [NIST SP 800-218 — Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)
- [Profil zgodności eMakler i źródła pierwotne](../compliance/emakler-profile.md)

Źródła określają wymagania i dobre praktyki, ale nie zastępują oceny prawnej,
testów implementacji ani niezależnego audytu.

## 12. Decyzja proponowana

Przyjąć dokument jako kandydacki pakiet onboardingowy PO Security. Nie oznaczać
zadań jako wykonanych, nie tworzyć automatycznie 24 issues i nie przypisywać ich
osobom. Po review Security/Compliance utworzyć wyłącznie pierwsze issues
potrzebne do następnej bramki roadmapy.
