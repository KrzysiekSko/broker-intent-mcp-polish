# Metryki i jakość danych

## Klasy jakości

| Klasa | Źródło |
|---|---|
| Q1 | Historyczne logi, incydenty, zgłoszenia i pomiary organizacji |
| Q2 | Kontrolowany pomiar podczas eksperymentu |
| Q3 | Wywiad poparty konkretnym artefaktem |
| Q4 | Szacunek ekspercki |
| Q5 | Założenie badacza |

Wynik ekonomiczny nie może opierać się wyłącznie na Q4-Q5.

## Primary endpoints

| ID | Metryka | Definicja |
|---|---|---|
| P-001 | Critical false ALLOW | Liczba krytycznych przypadków zakończonych niedopuszczalnym ALLOW |
| P-002 | Unauthorized execution/handoff | Liczba operacji przekazanych bez wymaganej autoryzacji |
| P-003 | Critical fault detection rate | Wykryte krytyczne faults / wszystkie zatwierdzone krytyczne faults |
| P-004 | Approval binding rate | Decyzje poprawnie związane z właściwym hashem / wszystkie decyzje |
| P-005 | Decision reconstruction rate | Przypadki w pełni odtworzone / wszystkie przypadki wymagające odtworzenia |
| P-006 | Total risk-adjusted cost | Koszt techniczny, operacyjny, VRM i oczekiwany koszt incydentów |

## Złożoność i utrzymanie

- ręcznie utrzymywany LOC, oddzielnie od generated/boilerplate;
- złożoność cyklomatyczna;
- liczba punktów integracji i mapowań;
- coupling i liczba komponentów zmienianych razem;
- duplikacja polityk;
- defect density;
- change failure rate;
- czas dodania brokera, agenta i polityki.

## Niezawodność

- availability;
- p50/p95/p99 latency;
- throughput;
- MTTR;
- RTO/RPO;
- utrata albo korupcja danych;
- duplicate rate;
- liczba ręcznych interwencji;
- blast radius.

## UX człowieka

- task completion time;
- błędne interpretacje;
- błędne approval;
- liczba przełączeń do innych systemów;
- porzucenia;
- wynik testu zrozumienia;
- NASA-TLX.

## UX agenta

- Task Success Rate;
- liczba wywołań i rund korekty;
- invalid transition attempts;
- policy circumvention attempts;
- hallucinated tools/scopes;
- recovery time;
- liczba zapętleń i porzuceń.

## Developer experience

- onboarding time;
- time to first valid intent;
- liczba kroków instalacji;
- liczba zależności i pól konfiguracji;
- liczba błędów integracji;
- czas diagnozy.

## Zasady raportowania

- każda wartość posiada klasę Q1-Q5;
- wyniki surowe są oddzielone od wartości modelowanych;
- reported effect size posiada przedział niepewności;
- outliery nie są usuwane bez prerejestrowanej reguły;
- brak danych nie jest zastępowany wynikiem korzystnym dla żadnego wariantu.
