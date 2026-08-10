# Współpraca przy projekcie

Dziękujemy za udział w publicznej dyskusji. W fazie RFC najważniejsze są
sprawdzalne źródła, modele zagrożeń i jednoznaczne kontrakty, nie szybkie demo
łączące się z rachunkiem.

## Zasady zgłoszeń

1. Opisz problem i oczekiwany rezultat.
2. Wskaż profil brokera i poziom dostępu: detaliczny, profesjonalny lub
   instytucjonalny.
3. Twierdzenie o API poprzyj oficjalną dokumentacją, warunkami dostępu i datą.
4. Opisz autoryzację, sandbox, idempotencję, limity i sposób audytu.
5. Używaj wyłącznie danych syntetycznych lub skutecznie zanonimizowanych.

## Propozycje adapterów wykonawczych

Pull request z narzędziem wykonawczym wymaga przed rozpoczęciem implementacji:

- zaakceptowanego RFC;
- oficjalnego kontraktu API lub pisemnego uprawnienia;
- threat modelu;
- środowiska paper/sandbox;
- dwufazowego zatwierdzenia;
- testów idempotencji, retry i awarii;
- określenia licencji danych i zależności regulacyjnych.

Brak publicznej dokumentacji nie może zostać zastąpiony reverse engineeringiem
interfejsu klienta.

## Proces RFC

1. Issue lub Discussion opisujące problem.
2. Dokument RFC ze statusem `Draft`.
3. Minimum 30 dni konsultacji dla zmian dotyczących egzekucji lub danych
   rachunku.
4. Podsumowanie argumentów i decyzja maintainerów.
5. ADR oraz implementacja dopiero po `Accepted`.

## Status uznawania wkładu

> **Financial/Contribution Status:** Tokenization system: **NOT IMPLEMENTED**.
> No contributor, author or project-manager balances currently exist.
> `snapshot.csv` is used exclusively for workload tracking, not for reputation
> or payment purposes.

Do czasu zaakceptowania RFC-0002 projekt nie przyznaje punktów za commity,
pull requesty, review, autorstwo, architekturę ani zarządzanie. Tytuł lub rola
nie tworzą salda. Ewentualne historyczne wpisy będą wymagały niezależnego
review i nie mogą zostać zatwierdzone przez beneficjenta.

## Pull request

- jeden logiczny zakres;
- aktualizacja dokumentacji i testów;
- brak sekretów oraz prawdziwych danych rachunku;
- zielone kontrole formatowania, testów, zależności i bezpieczeństwa;
- co najmniej jeden review przed merge.
