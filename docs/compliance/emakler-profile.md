# Profil zgodności: mBank eMakler/mInwestor

Status: **Draft — do publicznej weryfikacji**
Data przeglądu: **2026-08-07**

## Wniosek operacyjny

Nie znaleziono publicznego, oficjalnego API umożliwiającego klientowi
detalicznemu programowe składanie zleceń na rachunku eMakler/mInwestor.
Aktualne regulaminy definiują i zabraniają używania nieautoryzowanych aplikacji
automatyzujących. W konsekwencji profil MCP musi być ograniczony do importu,
analizy i przygotowania ręcznej dyspozycji.

Nie twierdzimy, że aplikacje mBanku nie mają wewnętrznych endpointów. Twierdzimy,
że transport aplikacji nie jest publicznym kontraktem API ani uprawnieniem do
jego automatyzacji.

## Dozwolony zakres projektu

- lokalny import danych dostarczonych przez użytkownika;
- analiza snapshotu z jawną datą i źródłem;
- walidacja oraz kontrola ryzyka;
- przygotowanie biletu zlecenia;
- ręczne wykonanie w oficjalnym kanale;
- ręczne zapisanie potwierdzenia do audytu.

## Zakres wykluczony

- Selenium, Playwright, Puppeteer, RPA i AutoHotkey;
- odtwarzanie prywatnych endpointów;
- przechwytywanie cookie, tokenów i sesji;
- automatyzacja MFA lub potwierdzenia mobilnego;
- `place_order`, `modify_order` i `cancel_order` dla eMaklera;
- przedstawianie projektu jako oficjalnej integracji.

## Oficjalne wyjątki wymagające osobnego adaptera

1. **mForex/MQL4** — automatyzacja Expert Advisor dotyczy osobnej usługi CFD,
   a nie detalicznego rachunku papierów wartościowych eMakler.
2. **mBm FIX/DMA** — oferta instytucjonalna/profesjonalna, wymagająca umowy,
   specyfikacji, certyfikacji i kontroli pre-trade.

## Źródła pierwotne

- [Regulamin eMakler obowiązujący od 27.06.2026](https://pdf.mbank.pl/mbankpl/of/gielda/emakler/regulamin_emakler_obowiazujacy_od_27.06.2026.pdf)
- [Regulamin usług maklerskich w obrocie zorganizowanym od 13.02.2026](https://www.mdm.pl/bm/g/yFyNEHBsNkuFgAovweTeBA)
- [Tabela funkcjonalności eMakler](https://www.mbank.pl/indywidualny/inwestycje/pytania-i-odpowiedzi/tabela-funkcjonalnosci-emakler/)
- [mStatica — informacje](https://www.mbank.pl/indywidualny/inwestycje-i-oszczednosci/gielda/mstatica/)
- [mStatica — FAQ](https://www.mbank.pl/indywidualny/inwestycje/pytania-i-odpowiedzi/mstatica/)
- [mForex — MQL](https://www.mforex.pl/mql)
- [Oferta mBm dla firm — FIX/DMA](https://www.mdm.pl/bm/dla-firm)
- [Brokerzy zintegrowani z TradingView](https://www.tradingview.com/brokers/)
- [TradingView Brokerage Integration](https://www.tradingview.com/brokerage-integration/)

## Pytania wymagające pisemnej odpowiedzi

1. Jakie eksporty rachunku są oficjalnie wspierane do lokalnej analizy?
2. Czy istnieje autoryzowany read-only interfejs albo program partnerski?
3. Czy planowane jest detaliczne API lub integracja TradingView?
4. Jakie są warunki użycia i redystrybucji danych mStatica/DDE?
5. Jakie są kryteria i proces uzyskania FIX/DMA?

Profil należy aktualizować przy każdej zmianie regulaminu lub otrzymaniu
pisemnej odpowiedzi brokera.
