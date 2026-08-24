# Rejestr oficjalnych eksportów i interfejsów

Status: **zweryfikowano w źródłach publicznych**
Data przeglądu: **2026-08-07**

## 1. Oficjalne eksporty eMakler

Aktualny przewodnik eMakler 3.0 potwierdza następujące możliwości ręcznego
pobierania danych:

| Zbiór | Format | Świeżość / ograniczenie | Znaczenie dla MCP |
|---|---|---|---|
| historyczne stany rachunku i lista stanów | CSV, PDF | stan na koniec wskazanego dnia; bez szczegółów walorów w widoku historycznym | źródło snapshotów i kontroli sald, po zbadaniu schematu CSV |
| zlecenia bieżące i historyczne | CSV, PDF | listy zależne od filtrów użytkownika | audyt intencji i statusów; nie jest kanałem wykonawczym |
| transakcje bieżące i historyczne | CSV, PDF | listy zależne od filtrów użytkownika | preferowane źródło filli i historii wykonania |
| zapisy bieżące i historyczne | CSV, PDF | obejmuje m.in. ISIN, numer dyspozycji i numer zapisu w szczegółach | dane ofert publicznych, po sprawdzeniu kolumn eksportu |
| historia finansowa | CSV, PDF | wyłącznie operacje do końca poprzedniego dnia; szczegóły zdarzenia z dnia D są widoczne w D+1 | przepływy gotówki, dywidendy, podatki, odsetki i wykupy |
| wyniki na kontraktach terminowych | CSV, PDF | dzienny wynik rozliczenia; domyślny zakres historii to rok | historia rozliczeń derywatów |

### Wniosek implementacyjny

CSV powinien być formatem kanonicznym v1. PDF może pełnić funkcję dowodową lub
pomocniczą, lecz parser PDF nie powinien być źródłem prawdy, gdy dostępny jest
CSV. Każdy import musi zapisywać:

- checksum pliku;
- czas eksportu i importu;
- wybrane filtry i zakres dat, jeśli użytkownik je poda;
- wykrytą wersję schematu;
- informację, że dane są snapshotem, a nie stanem live.

Przed implementacją parsera potrzebne są syntetyczne albo zanonimizowane próbki
każdego CSV. Należy ustalić delimiter, kodowanie, format liczb, strefę czasową,
nazwy kolumn oraz zachowanie przy wielu walutach.

## 2. Dane mStatica

Oficjalna strona mBanku potwierdza eksport notowań w czasie rzeczywistym do
bazy plików tekstowych. mStatica jest dodatkiem dla klientów eMaklera na
Windows i pozwala również ręcznie składać zlecenia z poziomu aplikacji.

Nie znaleziono publicznej specyfikacji programowego order entry z mStatica.
Interfejs danych nie może więc zostać potraktowany jako API zleceń. Użycie
plików tekstowych wymaga dodatkowego sprawdzenia licencji, zakresu danych i
zakazu redystrybucji.

## 3. Rejestr API i kanałów automatyzacji

| Interfejs | Segment | Status | Zakres dla projektu |
|---|---|---|---|
| publiczne API eMakler/mInwestor | detaliczny | nie znaleziono | brak adaptera wykonawczego |
| prywatny transport aplikacji | detaliczny | nie jest publicznym API; automatyzacja zabroniona | wykluczony |
| mBank API / PolishAPI PSD2 | płatniczy | oficjalne, ale nie maklerskie | poza zakresem zleceń i portfela papierów |
| mStatica eksport tekstowy | dane rynkowe | oficjalnie opisany eksport | możliwy lokalny adapter danych po audycie licencji |
| mForex/MQL4/Expert Advisor | detaliczny CFD | oficjalnie wspierane | osobny RFC, produkt i profil ryzyka |
| mBm FIX/DMA | profesjonalny/instytucjonalny | oficjalna oferta umowna | osobny adapter po onboardingu i certyfikacji |
| TradingView webhook | sygnały | oficjalny transport po stronie TradingView | może tworzyć intencję; brak oficjalnego ostatniego kilometra do eMaklera |

## 4. Priorytet importerów v1

1. Transakcje CSV — wykonania i historia handlu.
2. Historia finansowa CSV — gotówka, dywidendy, podatki i opłaty.
3. Zlecenia CSV — statusy i porównanie intencji z działaniem ręcznym.
4. Historyczny stan rachunku CSV — kontrola snapshotu po poznaniu schematu.
5. Wyniki kontraktów CSV — osobny moduł derywatów.
6. PDF — wyłącznie warstwa pomocnicza po importerach CSV.
7. mStatica text — oddzielny eksperyment danych rynkowych po analizie licencji.

## 5. Otwarte braki

### Weryfikacja semantyki CSV — 2026-08-24

Publiczny przewodnik potwierdza eksport CSV/PDF dla wymienionych list, lecz
nie publikuje kontraktu pliku CSV. Poniższe pola są widoczne w interfejsie
zleceń, transakcji lub portfela, ale **nie są potwierdzonymi nazwami kolumn
CSV** i nie mogą stanowić podstawy parsera.

| Pole / cecha | Typ / format | Puste? | Status | Źródło |
|---|---|---|---|---|
| strona kupno/sprzedaż, walor, giełda, liczba, limit/kurs | nieustalony | nieustalone | `UNCONFIRMED_CSV_SCHEMA` | Przewodnik eMakler 3.0, dostęp 2026-08-24 |
| data/czas, waluta, identyfikator zlecenia lub transakcji | nieustalony | nieustalone | `UNCONFIRMED_CSV_SCHEMA` | brak publicznej specyfikacji |
| delimiter, kodowanie, locale liczb, strefa czasowa, kolejność kolumn | nieustalony | n/d | `UNCONFIRMED_CSV_SCHEMA` | brak publicznej specyfikacji |

Wniosek: parser produkcyjny pozostaje zablokowany; dopuszczalne są wyłącznie
fixtures syntetyczne z jawną, repozytoryjną wersją schematu.

- brak opublikowanej specyfikacji schematów CSV;
- brak gwarancji stabilności nazw i kolejności kolumn;
- brak potwierdzonego, kompletnego eksportu aktualnego portfela z detalami
  wszystkich walorów;
- brak oficjalnego API read-only dla portfela detalicznego;
- brak publicznej dokumentacji API zleceń;
- nieustalone warunki automatycznego odczytu plików mStatica i redystrybucji
  notowań.

Braki te blokują implementację produkcyjnych parserów, ale nie blokują modelu
domenowego ani pracy na fixtures syntetycznych.

## 6. Źródła pierwotne

- [Przewodnik eMakler 3.0](https://www.mbank.pl/pdf/promocje/inwestycje/przewodnik_eMakler_3_0.pdf)
- [Tabela funkcjonalności eMakler](https://www.mbank.pl/indywidualny/inwestycje/pytania-i-odpowiedzi/tabela-funkcjonalnosci-emakler/)
- [mStatica](https://www.mbank.pl/indywidualny/inwestycje-i-oszczednosci/gielda/mstatica/)
- [Regulamin eMakler od 27.06.2026](https://pdf.mbank.pl/mbankpl/of/gielda/emakler/regulamin_emakler_obowiazujacy_od_27.06.2026.pdf)
- [Regulamin usług maklerskich od 13.02.2026](https://www.mdm.pl/bm/g/yFyNEHBsNkuFgAovweTeBA)
- [mForex — MQL](https://www.mforex.pl/mql)
- [Oferta instytucjonalna mBm](https://www.mdm.pl/bm/dla-firm)
