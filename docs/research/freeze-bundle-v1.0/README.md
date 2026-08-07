# Broker Intent Freeze Bundle v1.0

## Status

```text
Bundle: CANDIDATE
Freeze state: NOT YET FROZEN
Evidence level: E0
Implementation authorization: BLOCKED
Live broker connectivity: OUT OF SCOPE
```

Ten katalog jest publicznym kandydatem pakietu prerejestracyjnego dla
porównania trzech sposobów kontrolowania przejścia od propozycji agenta AI do
systemu OMS:

- **A** — certyfikowany stos kompozycyjny bez Broker Intent;
- **B** — Broker Intent;
- **C** — istniejący middleware lub orchestrator;
- **D** — pomocniczy test absorpcji funkcji przez rozszerzalny lub AI-native OMS.

Pakiet nie jest dowodem wartości Broker Intent. Nie wolno go oznaczyć jako
`FROZEN`, dopóki niezależny panel nie uzupełni brakujących decyzji, nie
zatwierdzi baseline'u i oracle oraz nie podpisze manifestu.

## Hipotezy

**H1:** w zdefiniowanym zakresie Wariant B zapewnia mierzalną przewagę nad
certyfikowanymi Wariantami A i C w co najmniej jednym z obszarów bezpieczeństwa,
kontroli, kosztu integracji albo odtwarzalności decyzji, bez niedopuszczalnego
wzrostu ryzyka i kosztu operacyjnego.

**H0:** istniejący stos kompozycyjny lub middleware realizuje wspólny kontrakt
równie dobrze albo lepiej, a Broker Intent nie uzasadnia dodatkowej warstwy.

## Artefakty

| Plik | Cel |
|---|---|
| `experiment-manifest.yaml` | Tożsamość eksperymentu, zakres i status bramek |
| `requirements.md` | Wspólny kontrakt funkcjonalny i niefunkcjonalny |
| `baseline-a.md` | Specyfikacja i niezależna certyfikacja Wariantu A |
| `baseline-c.md` | Kryteria wyboru istniejącego middleware |
| `variant-d.md` | Empiryczny test absorpcji przez OMS |
| `order-intent.schema.json` | Kandydat transportowo neutralnego modelu intencji |
| `state-machine.md` | Cykl życia intencji i approval |
| `fault-catalog.yaml` | Prerejestrowana macierz fault injection |
| `oracle-decisions.yaml` | Niezależne rozstrzygnięcia oczekiwanych wyników |
| `metrics.md` | Definicje metryk i jakość danych Q1-Q5 |
| `thresholds.md` | Hierarchia L0-L3 i progi decyzyjne |
| `analysis-plan.md` | Primary endpoints, statystyka i kontrola biasu |
| `regulatory-scope.md` | Granice jurysdykcji i wymagane review |
| `vrm-cost-model.md` | Vendor risk management i opportunity cost |
| `concurrency-profile.md` | Profile obciążenia i scenariusze współbieżności |
| `conflicts-of-interest.md` | Ujawnienia panelu, oracle i implementatorów |
| `SHA256SUMS.txt` | Sumy kontrolne artefaktów kandydata |

## Bramka zamrożenia

- [ ] Wariant A otrzymał niezależne `CERTIFIED` lub jawne
  `CERTIFIED_WITH_LIMITATIONS`.
- [ ] Wariant C został wskazany i oceniony albo formalnie wykluczony.
- [ ] Wariant D opiera się na konkretnym OMS i prototypie mapowania.
- [ ] `OrderIntent` i state machine przeszły fazę eksploracyjną.
- [ ] Katalog błędów został zatwierdzony przez independent oracle.
- [ ] Progi mają udokumentowane źródła i nie zostały dobrane po wynikach.
- [ ] Jurysdykcja oraz moment powstania zlecenia otrzymały niezależne review.
- [ ] Model VRM i opportunity cost został uzupełniony danymi organizacji.
- [ ] Profil concurrency ma źródło w wymaganiach badanego workflow.
- [ ] Ujawniono konflikty interesów.
- [ ] Manifest i sumy kontrolne zostały podpisane przez wymagane role.

## Zasady zmiany

Przed zamrożeniem każda zmiana jest dozwolona, ale musi być widoczna w historii
Git. Po nadaniu statusu `FROZEN` zmiana dowolnego artefaktu powoduje utworzenie
nowego bundle'a, nowej wersji oraz nowych sum kontrolnych. Wyników dwóch wersji
nie wolno łączyć jako jednego badania potwierdzającego.

## Granica bezpieczeństwa

Pakiet zawiera wyłącznie dokumentację, modele i dane testowe. Nie zawiera kodu
logowania do brokera, poświadczeń, prywatnych endpointów, automatyzacji UI ani
narzędzi wykonujących zlecenia.
