# Etap 0 — status publicznego RFC

## Status

| Pole | Wartość |
|---|---|
| Etap | `0 — publiczne RFC` |
| Start konsultacji | `2026-08-07` |
| Koniec konsultacji | `2026-09-06 23:59 Europe/Warsaw` |
| Status bramki | `PENDING_PUBLIC_REVIEW` |
| Dopuszczalne rozstrzygnięcia | `Accepted`, `Revised`, `Rejected` |
| Kod łączący się z rachunkiem | `NIEDOPUSZCZONY W ETAPIE 0` |
| Tokenizacja / salda wkładu | `NOT_IMPLEMENTED` / brak sald |

Status bramki nie może zostać zmieniony przed zakończeniem konsultacji bez
formalnego skrócenia okresu i publicznego uzasadnienia tej zmiany.

> **Financial/Contribution Status:** Tokenization system: **NOT IMPLEMENTED**.
> No contributor, author or project-manager balances currently exist.
> `snapshot.csv` is used exclusively for workload tracking, not for reputation
> or payment purposes.

## Artefakty publiczne

- [RFC-0001](rfcs/0001-initial-scope.md)
- [Threat model](threat-model.md)
- [Profil zgodności eMakler](compliance/emakler-profile.md)
- [Rejestr oficjalnych eksportów i API](compliance/export-api-register.md)
- [Publiczna dyskusja RFC #2](https://github.com/KrzysiekSko/broker-intent-mcp-polish/discussions/2)
- [Pull Request #1 — rejestr źródeł i Code of Conduct](https://github.com/KrzysiekSko/broker-intent-mcp-polish/pull/1)

## Lista kontrolna dni 1–30

- [x] Opublikowano zakres projektu i granice bezpieczeństwa.
- [x] Opublikowano threat model.
- [x] Opublikowano RFC-0001.
- [x] Włączono GitHub Discussions.
- [x] Utworzono główny wątek konsultacyjny RFC.
- [ ] Przypięto główny wątek RFC w interfejsie GitHub Discussions.
- [x] Zebrano i sklasyfikowano potwierdzone oficjalne eksporty.
- [x] Rozdzielono kanały detaliczne, mForex i instytucjonalne.
- [x] Zapisano brak publicznego dowodu na detaliczne API zleceń eMaklera.
- [x] Potwierdzono brak kodu łączącego się z rachunkiem w zakresie Etapu 0.
- [ ] Zebrano uwagi publiczne do końca okresu konsultacji.
- [ ] Opublikowano rejestr odpowiedzi na uwagi.
- [ ] Nadano bramce jeden z trzech statusów końcowych.

## Kryteria rozstrzygnięcia bramki

### Accepted

RFC może otrzymać status `Accepted`, jeżeli:

1. żadne źródło pierwotne nie podważa przyjętej granicy zgodności;
2. wszystkie uwagi krytyczne otrzymały publiczną odpowiedź;
3. profil eMaklera pozostaje read-only/import/manual handoff;
4. projekt nie zawiera połączenia z rachunkiem ani automatyzacji zleceń;
5. dalsza implementacja ma jasno określone kryteria bezpieczeństwa i testów.

### Revised

RFC otrzymuje status `Revised`, jeżeli nowe źródła lub uwagi wymagają materialnej
zmiany zakresu, modelu zagrożeń albo profilu zgodności. Zmieniona wersja musi
otrzymać nowy numer rewizji i kolejny jawny okres konsultacji.

### Rejected

RFC otrzymuje status `Rejected`, jeżeli dowody wskazują, że nawet projekt
read-only/import/manual handoff jest niezgodny, niebezpieczny albo niemożliwy do
zweryfikowania w ramach przyjętego modelu.

## Zakaz implementacyjny Etapu 0

W Etapie 0 nie wolno dodawać:

- logowania do mBanku lub eMaklera;
- przechowywania haseł, tokenów, cookies ani kodów MFA;
- wywołań prywatnych lub nieudokumentowanych endpointów;
- automatyzacji Selenium, Playwright, Puppeteer, RPA lub AutoHotkey;
- narzędzi MCP składających, modyfikujących lub anulujących zlecenia;
- kodu odczytującego rachunek bez udokumentowanego, oficjalnego interfejsu.

Każda propozycja wykraczająca poza tę granicę wymaga odrębnego RFC i niezależnej
oceny prawnej, regulaminowej oraz bezpieczeństwa.
