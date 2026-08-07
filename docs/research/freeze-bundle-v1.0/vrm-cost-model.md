# VRM, koszty i opportunity cost

## Status

`CANDIDATE — wymaga danych organizacji Q1-Q3.`

## Total risk-adjusted cost

```text
C_total =
  C_build
+ C_change
+ C_run
+ C_vrm
+ C_compliance
+ C_incident_expected
+ C_delay
+ C_exit
```

## Koszt techniczny

- implementacja i testy;
- integracje i mapowania;
- hosting i monitoring;
- migracje;
- on-call;
- disaster recovery;
- utrzymanie zależności;
- wycofanie rozwiązania.

## Vendor Risk Management

- due diligence;
- third-party risk assessment;
- procurement;
- security questionnaire i audyt;
- compliance review;
- umowy, SLA i DPA;
- testy odporności;
- ciągły monitoring dostawcy;
- ponowne audyty;
- business continuity;
- exit/portability plan;
- obsługa incydentów dostawcy.

Koszty raportujemy oddzielnie dla:

- komponentu open-source utrzymywanego wewnętrznie;
- zarządzanej usługi;
- zewnętrznego dostawcy;
- funkcji wbudowanej w istniejący OMS.

## Opportunity cost

```text
C_delay =
  opóźnienie do pierwszego bezpiecznego workflow
× udokumentowana wartość odłożonego zastosowania
+ koszt oddelegowanego zespołu
+ koszt opóźnionych inicjatyw
```

### Zasady

- Q1-Q2 może wpływać na decyzję;
- Q3 wymaga przedziału niepewności;
- Q4-Q5 jest wyłącznie scenariuszem;
- C_delay nie kompensuje bramki L0;
- brak wiarygodnej wartości oznacza raport w jednostkach czasu i zasobów, nie
  sztuczną kwotę pieniężną.

## Scenariusze

| Scenariusz | Założenia | Jakość danych | Wynik |
|---|---|---|---|
| Conservative | TBD | TBD | TBD |
| Base | TBD | TBD | TBD |
| Adverse | TBD | TBD | TBD |

## Incident expected cost

```text
C_incident_expected = Σ(probability_i × impact_i)
```

Prawdopodobieństwa bez danych historycznych są oznaczone Q4-Q5 i podlegają
analizie wrażliwości.
