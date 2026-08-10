# Systemowa analiza API brokerów GPW i architektury integracji MCP

| Pole | Wartość |
| --- | --- |
| Wersja | 1.1 |
| Stan dowodowy | E1 — przegląd publicznych źródeł pierwotnych |
| Data przeglądu | 2026-08-10 |
| Zakres | Dostęp programistyczny do instrumentów GPW oraz bezpieczny profil integracji MCP |
| Poza zakresem | Doradztwo inwestycyjne, prawne i podatkowe; testy rachunków live; pomiary latencji; autonomiczne wykonanie zleceń |

## 1. Cel i ograniczenia

Dokument porządkuje publicznie dostępne informacje o interfejsach brokerów,
które mogą zapewniać dostęp do instrumentów notowanych na GPW. Następnie
definiuje referencyjną architekturę połączenia takich interfejsów z projektem
Broker Intent i protokołem Model Context Protocol (MCP).

Raport **nie uruchamia adaptera wykonawczego i nie zmienia bieżącego zakresu
projektu**. Profil detaliczny mBank eMakler pozostaje read-only z ręcznym
przekazaniem intencji. Każdy przyszły adapter składający zlecenia wymaga
oddzielnego RFC, potwierdzenia umownego brokera, threat modelu, oceny prawnej i
testów w środowisku demo/paper.

Nie znaleziono publicznego źródła nie oznacza, że rozwiązanie nie istnieje.
Oznacza wyłącznie, że nie można go przyjąć jako podstawy implementacji bez
pisemnego potwierdzenia instytucji.

## 2. Metoda i klasy dowodów

Pierwszeństwo mają źródła pierwotne: dokumentacja brokera, regulaminy,
dokumentacja GPW, MCP, regulatora i dostawcy API. Blogi, repozytoria społeczności
i materiały marketingowe nie stanowią samodzielnego dowodu dostępności usługi.

| Status | Znaczenie |
| --- | --- |
| `VERIFIED` | Oficjalne źródło jawnie potwierdza interfejs i daną możliwość. |
| `CONDITIONAL` | API istnieje, ale instrument, rachunek, uprawnienie lub umowa muszą zostać potwierdzone po uwierzytelnieniu. |
| `NOT_FOUND` | W publicznych źródłach nie znaleziono oficjalnego interfejsu spełniającego warunek. |
| `UNVERIFIED` | Teza występuje w materiałach wtórnych, lecz nie została potwierdzona źródłem pierwotnym. |
| `WITHDRAWN` | Dostawca oficjalnie zakończył publiczną usługę. |
| `OUT_OF_SCOPE` | Oferta nie potwierdza dostępu do akcji GPW lub nie odpowiada profilowi projektu. |

Statusy należy ponownie zweryfikować przed rozpoczęciem POC, ponieważ oferta,
opłaty, uprawnienia i dokumentacja API mogą się zmieniać.

## 3. Wnioski wykonawcze

1. **DM BOŚ bossaAPI** jest jedynym potwierdzonym w tym przeglądzie krajowym
   interfejsem detalicznym pozwalającym własnemu oprogramowaniu dysponować
   rachunkiem papierów wartościowych. Jest to lokalna integracja z bossaNOL3,
   używająca komunikatów FIXML zgodnie z podręcznikiem bossaAPI — nie surowa
   sesja FIX z GPW.
2. **Interactive Brokers** ma dojrzałe Web API, TWS API i FIX oraz oficjalne
   informacje o rynku WSE. Dostęp klienta indywidualnego i integratora ma różne
   wymagania; integracja dla osób trzecich podlega osobnemu onboardingowi.
3. **Saxo OpenAPI** zapewnia REST, streaming i obsługę zleceń, ale dostępność
   konkretnych akcji GPW jest zależna od rachunku, uprawnień i wyniku
   uwierzytelnionego wyszukiwania instrumentów.
4. **EXANTE** udostępnia HTTP API i FIX 4.4 oraz potwierdza instrumenty WSE,
   lecz publiczne warunki dostępu live do HTTP API wskazują wysoki próg wejścia
   i indywidualne uzgodnienie cen.
5. **Freedom24/Tradernet** posiada udokumentowane API, ale nie znaleziono źródła
   pierwotnego potwierdzającego, że rachunek europejski może programowo
   wykonywać transakcje na WSE. Status GPW pozostaje `UNVERIFIED`.
6. Dla **mBank eMakler, BM Alior i BM Pekao** nie znaleziono publicznego,
   detalicznego API transakcyjnego. Oficjalne aplikacje i eksport danych nie są
   równoznaczne z autoryzacją własnego adaptera składającego zlecenia.
7. **XTB xAPI** zostało oficjalnie wycofane 14 marca 2025 r. Nie jest obecnie
   kandydatem dla nowego adaptera wykonawczego.
8. MCP jest warstwą komunikacji i odkrywania narzędzi. **Nie zastępuje IAM,
   polityk, kontroli ryzyka, akceptacji człowieka, OMS ani mechanizmów brokera.**

## 4. Macierz dostępności

| Broker / kanał | Publiczny interfejs | Dowód dostępu do GPW | Dostęp i uwierzytelnianie | Operacje | Status / bramka |
| --- | --- | --- | --- | --- | --- |
| DM BOŚ bossaAPI | FIXML przez lokalny bossaNOL3 | Tak — rachunek papierów wartościowych i narzędzia GPW | Sesja bossaNOL3; rachunek z dostępem internetowym | Rachunek, notowania, zlecenia zgodnie z podręcznikiem | `VERIFIED`; przed POC wyjaśnić ciągłość po migracji WATS |
| Interactive Brokers | Web API, TWS API, FIX | Tak — oficjalne cenniki i dane rynku WSE | Sesja użytkownika/OAuth zależnie od modelu; osobny onboarding integratora | Dane, rachunek, portfel, zlecenia | `VERIFIED/CONDITIONAL`; potwierdzić uprawnienia i model klienta |
| Saxo Bank | OpenAPI REST + streaming; FIX dla kwalifikowanych relacji | Rynek występuje w ofercie, lecz zdatność instrumentu zależy od rachunku | OAuth 2.0; aplikacja live wymaga akceptacji Saxo | Instrumenty, dane, portfel, zlecenia | `CONDITIONAL`; wymagane discovery UIC i `IsTradable` |
| EXANTE | HTTP REST/streaming + FIX 4.4 | Tak — WSE w oficjalnych materiałach | Basic/JWT albo poświadczenia FIX; warunki live uzgadniane | Dane, rachunek, transakcje | `VERIFIED/CONDITIONAL`; profil profesjonalny, ocena kosztowa |
| Freedom24 / Tradernet | HTTP API + WebSocket | Brak jednoznacznego dowodu WSE w sprawdzonych źródłach API | Klucz API / mechanizm dostawcy | API obejmuje dane, portfel i zlecenia | `UNVERIFIED`; pisemne potwierdzenie WSE i instrument discovery |
| mBank eMakler | Brak publicznego detalicznego API zleceń | Kanały własne obsługują GPW | Oficjalny serwis/aplikacja | Eksport i ręczna obsługa według profilu repozytorium | `NOT_FOUND`; pozostaje read-only/manual |
| mForex | Oddzielny produkt i interfejs, jeśli dostępny umownie | Nie jest interfejsem eMakler do akcji GPW | Zależne od produktu | Forex/CFD, poza zakresem GPW | `OUT_OF_SCOPE` |
| BM Alior | Oficjalne aplikacje klienckie; brak znalezionego publicznego API zleceń | Aplikacje obsługują GPW | Kanały własne | Notowania i ręczne zlecenia | `NOT_FOUND`; pisemne potwierdzenie brokera |
| BM Pekao | eTrader i kanały własne; brak znalezionego publicznego API zleceń | Aplikacje obsługują GPW | Kanały własne | Notowania i ręczne zlecenia | `NOT_FOUND`; pisemne potwierdzenie brokera |
| XTB | xAPI / WebSocket wycofane | Nie dotyczy aktualnego adaptera | Usługa zakończona | Brak publicznego API automatyzacji | `WITHDRAWN` od 2025-03-14 |
| Pepperstone | API/FIX zależne od profilu klienta | Nie potwierdzono akcji GPW | Warunki dostawcy | Oferta poza potwierdzonym zakresem GPW | `OUT_OF_SCOPE`; nie używać jako kandydata GPW |

## 5. Profile integracyjne

### 5.1 DM BOŚ bossaAPI

Oficjalna strona określa bossaAPI jako część bossaNOL3 i interfejs zgodny z
FIXProtocol. Podręcznik techniczny precyzuje jednak, że aplikacja klienta
wymienia z NOL3 komunikaty **FIXML (XML)** przez lokalne połączenia synchroniczne
i asynchroniczne. Implementacja nie powinna generować założeń typu
`NewOrderSingle (35=D)` bezpośrednio do giełdy; musi odwzorować schematy i stany
z dokumentacji bossaAPI.

Minimalny profil adaptera:

- proces lokalny na wspieranym systemie Windows;
- jawne wykrywanie stanu sesji NOL3;
- osobne kanały żądań i zdarzeń asynchronicznych;
- mapowanie identyfikatorów, statusów i odrzuceń z podręcznika;
- trwała idempotencja po stronie Broker Intent;
- mechanizm reconciliacji po restarcie.

Krytyczne ryzyko: DM BOŚ informuje, że bossaNOL3 nie będzie zgodny z nowym
systemem WATS ze względu na różnice technologiczne. Ponieważ bossaAPI jest
częścią NOL3, ciągłość interfejsu po migracji nie może być zakładana. Przed POC
wymagane jest pisemne potwierdzenie następcy bossaAPI, harmonogramu i warunków
migracji.

### 5.2 Interactive Brokers

IBKR udostępnia trzy odrębne ścieżki: Web API, TWS API oraz FIX. Web API klienta
indywidualnego wymaga m.in. aktywnego, zasilonego rachunku; zastosowania dla
integratora zewnętrznego są objęte procesem biznesowym, prawnym i compliance.
WSE występuje w oficjalnych tabelach opłat i danych rynkowych.

Ważna korekta kosztowa: wartość 0,07% widoczna w materiałach WSE IBKR jest
opłatą zewnętrzną/exchange fee, a nie pełną prowizją klienta. Model kosztów musi
łączyć aktualną prowizję IBKR, opłaty rynku, dane rynkowe, FX i ewentualne opłaty
depozytowe. Nie wolno kodować jednej liczby jako całkowitego kosztu wykonania.

### 5.3 Saxo OpenAPI

OpenAPI używa OAuth 2.0, REST oraz subskrypcji streamingowych. Aplikacja live i
zakresy uprawnień wymagają oceny Saxo. Referencyjne endpointy instrumentów
zwracają dane dostępne dla danego użytkownika, dlatego bramka kwalifikacyjna
powinna wykonać uwierzytelnione wyszukiwanie, sprawdzić UIC, `IsTradable`, typy
zleceń, minimalny wolumen i prawa do danych.

Adapter musi śledzić sekcję planned/breaking changes. Usuwanie starych
endpointów i wymagania pre-trade disclaimers mogą zmienić przepływ bez zmiany
logiki domenowej Broker Intent.

### 5.4 EXANTE

EXANTE dokumentuje HTTP API, HTTP streaming oraz FIX 4.4. HTTP API korzysta z
Basic Auth lub JWT, natomiast dostęp live i warunki handlowe są uzgadniane z
dostawcą. Publiczna instrukcja wskazuje próg depozytu 50 000 EUR dla live HTTP
API. Jest to kandydat techniczny, ale nie domyślny profil detaliczny.

### 5.5 Freedom24 / Tradernet

Dokumentacja Tradernet potwierdza interfejsy HTTP/WebSocket oraz mechanizmy
rachunku i zleceń. Brakuje jednak jednoznacznego, oficjalnego potwierdzenia WSE
dla rachunku i API objętych tym raportem. Adapter ma status badawczy do czasu
uzyskania pisemnej odpowiedzi i wyniku uwierzytelnionego discovery.

### 5.6 XTB xAPI 5.0 — profil historyczny, bez aktywnego połączenia

XTB xAPI było technicznie atrakcyjne dla adaptera MCP, ponieważ historyczny
interfejs wykorzystywał komunikaty JSON i rozdzielał kanał poleceń od strumienia
zdarzeń. Dawny model można było odwzorować na narzędzia domenowe bez ciężkiej
warstwy translacji protokołu. Nie zmienia to aktualnego stanu usługi: XTB
oficjalnie wyłączyło dostęp przez hosty `xapi.xtb.com` i `ws.xtb.com` 14 marca
2025 r., a aktualne Centrum Pomocy potwierdza, że dostęp do API nie jest
dostępny.

Historyczne mapowanie ma obecnie wyłącznie wartość referencyjną:

| Capability Broker Intent / MCP | Historyczna komenda xAPI | Status w projekcie |
| --- | --- | --- |
| Odczyt kondycji rachunku | `getMarginLevel` | Fixture/test kontraktu; brak wywołania XTB |
| Odczyt otwartych transakcji | `getTrades` | Fixture/test kontraktu; brak wywołania XTB |
| Rozpoznanie instrumentu | `getSymbol` | Fixture/test kontraktu; nie dowodzi zdatności akcji GPW |
| Utworzenie intencji | lokalny `create_order_intent` | Dozwolone; nie jest zleceniem brokerskim |
| Wysłanie zlecenia | `tradeTransaction` | Niedozwolone i niewystawiane jako narzędzie MCP |
| Potwierdzenie wyniku | odpowiedź/status transakcji i strumień zdarzeń | Modelowane wyłącznie na danych syntetycznych |

W historycznym przepływie logowanie identyfikatorem użytkownika i hasłem
zwracało identyfikator sesji strumieniowej (`streamSessionId`). Prostota tego
mechanizmu nie jest zaletą bezpieczeństwa: wymagałby on szczególnie silnej
izolacji sekretów, zakazu przekazywania poświadczeń do LLM, kontroli sesji i
redakcji logów. Nie znaleziono aktualnego oficjalnego kontraktu REST/OpenAPI,
który zastępowałby wycofane hosty, dlatego xAPI nie należy opisywać jako obecnie
dostępnego interfejsu „WebSocket / REST”.

Publiczne pakiety Python, w tym projekt `xapi-python`, są bibliotekami
społecznościowymi, a nie aktualnym oficjalnym SDK XTB. Sam projekt
`xapi-python` zawiera komunikat o utracie działania po 14 marca 2025 r. Dawna
dostępność rachunków demo/real i brak opłaty za API nie mogą być przenoszone na
stan obecny.

Profil `xtb-legacy-reference` służy jedynie do:

- testowania broker-neutralnego kontraktu adaptera na zapisanych fixture'ach;
- porównania semantyki zdarzeń i błędów z aktywnymi API innych brokerów;
- zachowania wiedzy migracyjnej bez poświadczeń i bez ruchu do prywatnych
  endpointów;
- przygotowania warunkowej ścieżki migracji, gdyby XTB opublikowało nowe,
  autoryzowane API.

Reverse engineering xStation, przechwytywanie prywatnych endpointów,
automatyzacja przeglądarki i użycie dawnych hostów pozostają poza zakresem.
Ponowne otwarcie adaptera wymaga nowego oficjalnego komunikatu XTB, aktualnej
dokumentacji, pisemnej zgody na automatyzację, środowiska demo oraz potwierdzenia
obsługi konkretnych instrumentów GPW. Historyczna obecność `getSymbol` lub
`tradeTransaction` nie jest dowodem dostępu do rynku kasowego GPW.

### 5.7 Profile bez publicznego API wykonawczego

Dla eMaklera, BM Alior i BM Pekao należy używać wyłącznie udokumentowanych
kanałów. Eksport, DDE albo aplikacja kliencka mogą zasilać analizę read-only,
ale nie dają automatycznie prawa do wysyłania zleceń. Reverse engineering,
przechwytywanie prywatnych endpointów i automatyzacja UI pozostają poza
zakresem projektu.

## 6. Dane rynkowe GPW

Bezpośrednie dane GPW są produktem licencjonowanym. GPW rozróżnia m.in. użycie
display, non-display, dystrybucję i dostęp przez vendorów. Publiczna strona
Market Data nie potwierdza tezy, że bieżący detaliczny feed GPW należy
implementować jako „XDP — Exchange Data Publisher”. Dlatego:

- nazwa `XDP` ma status `UNVERIFIED` dla GPW;
- bezpośredni feed wymaga umowy, specyfikacji technicznej i licencji;
- w POC należy używać oficjalnego feedu brokera w granicach uprawnień rachunku;
- cache i redystrybucja danych muszą respektować warunki licencyjne;
- dostęp do danych nie oznacza uprawnienia do składania zleceń.

## 7. Rola MCP

MCP został ogłoszony przez Anthropic 25 listopada 2024 r., a następnie
przekazany do Agentic AI Foundation pod Linux Foundation. OpenAI dodało obsługę
zdalnych serwerów MCP w Responses API 21 maja 2025 r. MCP opiera warstwę danych
na JSON-RPC i rozdziela hosta, klientów oraz serwery.

W projekcie MCP jest **wymienną warstwą transportu i ekspozycji capability**.
Nie jest źródłem autoryzacji brokerskiej ani kontrolą ryzyka. Architektura Broker
Intent musi zachować sens również przy REST/OpenAPI lub innym transporcie.
Implementacja musi przypinać obsługiwaną rewizję MCP i testować zgodność przy
każdej zmianie specyfikacji zamiast zakładać niezmienność cyklu życia protokołu.

```text
LLM / agent host
       |
       | propozycja, bez sekretów i prawa wykonania
       v
Broker Intent Core
  OrderIntent + provenance + state machine
       |
       v
Deterministic Policy & Pre-Trade Risk
       |
       v
Human Approval Service
  hash dokładnej intencji + TTL + tożsamość
       |
       v
Capability-scoped MCP Adapter
  idempotencja + ponowna walidacja + audit
       |
       v
Oficjalne API brokera
       |
       v
Asynchroniczne potwierdzenia i reconciliation
```

### 7.1 Granice zaufania

- Model nie otrzymuje kluczy, cookie, refresh tokenów ani danych logowania.
- Broker Intent nie przyjmuje autoryzacji wyłącznie na podstawie tekstu LLM.
- Adapter używa odrębnych poświadczeń read-only i execution, jeśli broker je
  wspiera.
- Token passthrough jest zabroniony; token musi mieć właściwego odbiorcę i
  minimalny zakres.
- Lokalny serwer powinien wiązać się z loopbackiem, walidować `Origin` i chronić
  przed DNS rebinding.
- Opisy i adnotacje narzędzi MCP są wskazówkami dla klienta, nie mechanizmem
  wymuszania polityki.

### 7.2 Automat intencji

```text
DRAFT -> VALIDATED -> APPROVAL_PENDING -> APPROVED -> SUBMITTED
                                                   -> REJECTED
SUBMITTED -> ACKNOWLEDGED -> PARTIALLY_FILLED -> FILLED
          -> CANCELLED
          -> REJECTED
każdy stan przed SUBMITTED -> EXPIRED
```

Każda zmiana symbolu, strony, ilości, ceny, terminu ważności, rachunku lub
ograniczeń po approval unieważnia zatwierdzenie. Approval wiąże tożsamość
człowieka z hashem kanonicznej intencji i czasem wygaśnięcia. Hash jest dowodem
integralności technicznej, ale sam nie jest automatycznie kwalifikowanym
podpisem ani dowodem prawnym.

### 7.3 Minimalne zabezpieczenia wykonawcze

1. Idempotency key, nonce, hash treści i ochrona replay.
2. Quote/data TTL, limit odchylenia ceny oraz blokada stale data.
3. Limity wartości zlecenia, pozycji, koncentracji, ekspozycji i strat.
4. Lista dozwolonych rachunków, rynków, instrumentów, stron i typów zleceń.
5. Human approval dla każdego zlecenia w pierwszym profilu wykonawczym.
6. Kill switch niezależny od LLM i MCP hosta.
7. Reconciliation z potwierdzeniami brokera po błędzie sieci lub restarcie.
8. Structured audit trail z korelacją intent–approval–submission–execution.
9. Redakcja PII i sekretów oraz minimalizacja retencji.
10. Fail-closed przy błędzie konfiguracji, polityki, czasu lub danych.

## 8. Korekty tez wejściowych

| Teza wejściowa | Stan po weryfikacji |
| --- | --- |
| bossaAPI to surowy FIX z `NewOrderSingle` i `ExecutionReport` | Interfejs NOL3 używa FIXML według własnego podręcznika; nie zakładać sesji FIX do GPW. |
| Saxo używa OAuth 2.1 | Oficjalna dokumentacja OpenAPI opisuje OAuth 2.0. |
| EXANTE oferuje FIX 4.1 i 4.4 | Publiczna dokumentacja potwierdza FIX 4.4. |
| Prowizja IBKR dla GPW wynosi 0,07% | 0,07% jest opłatą zewnętrzną WSE; prowizja klienta i pozostałe koszty są odrębne. |
| Tradernet na pewno wykonuje WSE przez API | API potwierdzone, WSE przez ten profil API niepotwierdzone. |
| GPW udostępnia bieżący feed jako XDP | Nie potwierdzono w oficjalnej publicznej dokumentacji GPW. |
| OpenAI wdrożyło MCP w marcu 2025 dla GPT-5 | Remote MCP w Responses API ogłoszono 21 maja 2025 r.; funkcja nie była opisana jako wyłącznie GPT-5. |
| Znane są latencje 50–300 ms dla brokerów i 0,5–3,5 s dla pętli | Brak benchmarku i wspólnej metodologii; liczby usunięto z części dowodowej. |
| Każdy broker zagraniczny nie wystawia PIT-8C, a reguła przeliczenia jest jednolita | Wymaga osobnej analizy podatkowej dla podmiotu, rachunku i zdarzenia. |

## 9. Podatki, raportowanie i NBP

NBP udostępnia oficjalne HTTP API kursów walut. Może ono zasilać pomocniczy,
read-only adapter raportowy, ale nie dowodzi poprawności rozliczenia podatku.
Reguły PIT, kurs właściwy dla zdarzenia, koszty, dywidendy i dokumenty brokera
muszą zostać zweryfikowane przez doradcę podatkowego lub księgowego dla danego
przypadku. Projekt nie powinien deklarować automatycznego PIT-8C ani zgodności
podatkowej bez osobnego kontraktu i testów.

## 10. Latencja i granica zastosowania

Nie wykonano jednolitego benchmarku brokerów, MCP ani modeli. Wartości latencji
z materiału wejściowego nie są porównywalnym dowodem, ponieważ nie określono
lokalizacji, typu rachunku, transportu, obciążenia, percentyli ani momentów
pomiaru.

Do czasu eksperymentu prerejestrowanego projekt wyklucza HFT i strategie, w
których przewaga zależy od mikrosekund lub pojedynczych milisekund. Pierwszy POC
powinien mierzyć co najmniej p50/p95/p99 dla: walidacji intencji, approval,
wywołania adaptera, odpowiedzi brokera i pełnej reconciliacji.

## 11. Profile capability w repozytorium

| Profil | Dopuszczalne capability na dziś |
| --- | --- |
| `emakler-retail` | Import, analiza, ryzyko, OrderIntent, ręczny bilet; bez execution |
| `bossaapi-candidate` | Badanie lokalnego adaptera; execution dopiero po potwierdzeniu następcy/migracji WATS |
| `ibkr-candidate` | Sandbox/paper po wyborze właściwego modelu Web API/TWS i potwierdzeniu warunków integratora |
| `saxo-candidate` | Sandbox po OAuth, instrument discovery i potwierdzeniu zdatności GPW |
| `exante-candidate` | Demo/professional po ocenie progu, umowy i kosztów |
| `tradernet-candidate` | Read-only research do czasu potwierdzenia WSE |
| `xtb-legacy-reference` | Wyłącznie fixture'y i testy kontraktu; brak połączenia, logowania i execution |

Żaden profil kandydujący nie powinien eksponować `place_order` w publicznym
serwerze przed przejściem pełnej bramki bezpieczeństwa.

## 12. Bramka przed implementacją

### P0 — dowód dostępu

- pisemne potwierdzenie brokera: GPW, rodzaje rachunków, automatyzacja,
  sublicencjonowanie/integrator zewnętrzny;
- aktualna dokumentacja API i regulamin;
- uwierzytelnione instrument discovery oraz test uprawnień w demo;
- potwierdzenie licencji danych i ograniczeń non-display;
- dla bossaAPI: oficjalna ścieżka po migracji WATS.

### P1 — bezpieczny prototyp

- adapter tylko demo/paper, bez prawdziwych środków;
- osobne capability read i execute;
- zamrożony model `OrderIntent`, state machine i katalog fault injection;
- testy idempotencji, replay, stale data, partial fill i niejednoznacznego
  timeoutu;
- brak sekretów w repozytorium, logach i kontekście LLM.

### P2 — niezależny przegląd

- security review i aktualizacja threat modelu;
- compliance/legal review umowy brokera, MiFID II, danych i approval;
- privacy review RODO;
- operacyjny runbook, kill switch, recovery i odpowiedzialność człowieka.

### P3 — decyzja

- `ACCEPT`: ograniczony POC z manualnym approval;
- `REVISE`: uzupełnienie dowodów lub modelu adaptera;
- `REJECT`: brak autoryzowanego API, nieakceptowalne warunki lub brak
  niezależnych kontroli.

## 13. Rekomendacja dla projektu

Nie należy obecnie ogłaszać jednego „najlepszego brokera”. Kandydaci rozwiązują
inne problemy i mają odmienne ograniczenia. Najbliższy krok to porównawczy,
nieegzekucyjny POC dwóch profili:

1. lokalnego adaptera krajowego po potwierdzeniu następcy bossaAPI/WATS;
2. sandboxowego adaptera REST jednego brokera międzynarodowego po potwierdzeniu
   faktycznej dostępności GPW.

W obu przypadkach LLM wyłącznie proponuje. Policy constrains, risk validates,
human authorizes, broker executes, reconciliation confirms, audit records.

## 14. Oficjalne źródła

Źródła sprawdzono 2026-08-10.

### Brokerzy

- DM BOŚ: [bossaAPI](https://bossa.pl/oferta/narzedzia/bossaapi),
  [podręcznik bossaAPI](https://bossa.pl/sites/b30/files/2021-04/document/Podrecznik_bossaAPI.pdf),
  [bossaNOL3](https://bossa.pl/oferta/narzedzia/bossanol3),
  [informacja o WATS](https://bossa.pl/wats-nowy-system-transakcyjny-gpw).
- Saxo: [Developer Portal](https://www.developer.saxo/),
  [OpenAPI overview](https://www.developer.saxo/openapi/learn),
  [security/OAuth](https://www.developer.saxo/openapi/learn/security),
  [reference data](https://www.developer.saxo/openapi/learn/reference-data),
  [order placement](https://www.developer.saxo/openapi/learn/order-placement),
  [planned changes](https://www.developer.saxo/openapi/learn/planned-changes).
- Interactive Brokers: [Web API](https://ibkrcampus.com/campus/ibkr-api-page/webapi-doc/),
  [TWS API](https://ibkrcampus.com/campus/ibkr-api-page/twsapi-doc/),
  [API downloads](https://interactivebrokers.github.io/),
  [WSE fees](https://www.interactivebrokers.com/en/accounts/fees/WSEstkfees.php),
  [Poland commissions](https://www.interactivebrokers.com/en/pricing/commissions-stocks-europe.php?re=europe),
  [market data pricing](https://www.interactivebrokers.com/en/pricing/market-data-pricing.php?menu=A).
- EXANTE: [API portal](https://api.exante.eu/),
  [HTTP API access](https://support.exante.eu/en/articles/234193-http-api-access-and-api-keys-management),
  [FIX connection](https://support.exante.eu/en/articles/114039-fix-connection),
  [live API reference](https://api-live.exante.eu/api-docs/),
  [cost and charges disclosure](https://kz.exante.eu/cs/files/cost-and-charges-disclosure-document_ext/).
- Freedom24: [Tradernet API authentication](https://new.freedom24.com/tradernet-api/auth-login?site_lang=en).
- mBank: [tabela funkcjonalności eMakler](https://www.mbank.pl/indywidualny/inwestycje/pytania-i-odpowiedzi/tabela-funkcjonalnosci-emakler/),
  [dokumenty eMakler](https://www.mbank.pl/pomoc/dokumenty/oferta-indywidualna/inwestycje/emakler/).
- Alior: [Notowania 5 Pro](https://inwestycje.aliorbank.pl/gielda/platformy/notowania-5-pro/),
  [Pulpit Inwestora](https://www.aliorbank.pl/biuro-maklerskie/gielda/pulpit-inwestora.html).
- Pekao: [platforma eTrader](https://www.pekao.com.pl/biuro-maklerskie/integracja-dzialalnosci-maklerskiej/platforma-etrader.html).
- XTB: [aktualna informacja o wycofaniu API](https://www.xtb.com/pl/centrum-pomocy/platformy-tradingowe-5/czy-xtb-oferuje-narzedzia-automatyzacji-inwestowania),
  [komunikat z 14 marca 2025 r.](https://www.xtb.com/pl/aktualnosci?page=63).

Materiał wtórny, używany wyłącznie do rekonstrukcji historycznej semantyki
xAPI: [`xapi-python` — komunikat deprecation](https://github.com/pawelkn/xapi-python).

### Infrastruktura i standardy

- GPW: [Market Data](https://www.gpw.pl/market-data).
- NBP: [Web API](https://api.nbp.pl/).
- Anthropic: [Introducing MCP](https://www.anthropic.com/news/model-context-protocol),
  [donation to AAIF](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation).
- OpenAI: [remote MCP in Responses API](https://openai.com/index/new-tools-and-features-in-the-responses-api/).
- MCP: [architecture](https://modelcontextprotocol.io/docs/learn/architecture),
  [security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices),
  [specification update 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/).
- ESMA: [AI in investment services](https://www.esma.europa.eu/press-news/esma-news/esma-provides-guidance-firms-using-artificial-intelligence-investment-services),
  [Supervisory Briefing on Algorithmic Trading](https://www.esma.europa.eu/sites/default/files/2026-02/ESMA74-1505669079-10311_Supervisory_Briefing_on_Algorithmic_Trading_in_the_EU.pdf).

## 15. Rejestr zmian

| Wersja | Data | Zmiana |
| --- | --- | --- |
| 1.1 | 2026-08-10 | Dodano historyczny profil XTB xAPI/MCP, mapowanie capability oraz jednoznaczną blokadę aktywnego adaptera po wycofaniu usługi. |
| 1.0 | 2026-08-10 | Pierwszy audyt publicznych interfejsów GPW, korekta tez wejściowych i referencyjna architektura MCP/Broker Intent. |
