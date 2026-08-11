# Compliance Officer (RODO / Regulatory / Risk Governance) — Kontrakt Roli i Mandat Operacyjny

> **Status dokumentu**: Formalny Kontrakt Roli & Wymagania Operacyjne (Issue #11)  
> **Powiązane milestone'y**: Etap 0, Freeze Bundle v1.0, RFC-0001  
> **Data przeglądu**: 2026-08-11  

---

## 1. Cel Roli

Zapewnienie formalnej, weryfikowalnej i audytowalnej zgodności produktu `broker-intent-mcp-polish` z polskim i unijnym porządkiem prawnym oraz regulacjami rynku finansowego (w tym RODO, MAR, MiFID II/MiFIR, regulaminami eMakler/mBanku oraz wytycznymi KNF). 

Compliance Officer odpowiada za zdefiniowanie granic prawnych i regulacyjnych projektu, nadzór nad oceną skutków dla ochrony danych (DPIA), prowadzenie Rejestru Dowodów Zgodności (Evidence Register) oraz formalny odbiór bramek etapowych (Stage Gates).

---

## 2. Mandat i Uprawnienia Operacyjne

Compliance Officer posiada wiążący mandat operacyjny obejmujący:
- **Prawo Weta (VETO Power)**: Prawo do natychmiastowego wstrzymania (STOP) prac deweloperskich, publikacji lub wydań rynkowych w przypadku wykrycia naruszenia regulaminu brokera, przepisów RODO lub przekroczenia dopuszczalnego zakresu Etapu 0.
- **Nadzór nad Odbiorem Bramek (Stage Gate Sign-off)**: Wymagana akceptacja roli przy przechodzeniu między etapami (np. odbiór Etapu 0 przed wejściem w Etap 1).
- **Zarządzanie Macierzą Applicability Matrix**: Jednoosobowe prawo do zmiany statusów w macierzy stosowalności regulacji z `TBD` na `APPLICABLE` / `NOT_APPLICABLE` wyłącznie na podstawie zweryfikowanego źródła i opinii prawnej.
- **Weryfikacja Kontraktów Integracyjnych**: Nadzór nad zgodnością adapterów brokerów z oficjalnie udostępnionymi eksportami/API.

---

## 3. Poza Mandatem (Granice Roli i Wykluczenia)

Dla zachowania przejrzystości i uniknięcia ryzyka prawnego określa się następujące granice:
1. **Brak Opinii Prawnej**: Rola Compliance Officer ani niniejszy dokument **nie stanowią opinii prawnej (Legal Opinion)** w rozumieniu przepisów prawa. Rozstrzygnięcia wymagające wiążącej wykładni prawa muszą być delegowane do niezależnego Radcy Prawnego / Kancelarii (Legal Counsel).
2. **Zakaz Autoryzacji Działań Zabronionych**: Compliance Officer **nie ma uprawnień do autoryzacji**:
   - użycia realnych danych osobowych lub rachunków maklerskich w fazie testowej/POC;
   - automatyzacji sesji, web scrapingu (Selenium, Playwright, RPA) lub obchodzenia mechanizmów 2FA/MFA;
   - bezpośredniego składania zleceń (`order execution`) w kanałach bez oficjalnego API (np. eMakler detaliczny);
   - logowania sekretów lub tokenów sesyjnych.
3. **Brak Wykonywania Testów Technicznych**: Compliance Officer nie zastępuje Security Reviewera w zakresie testów penetracyjnych czy hardeningu kodu.

---

## 4. Główne Odpowiedzialności i Zakres Obowiązków

- **Nadzór nad RODO i Prywatnością**:
  - Przeprowadzenie i aktualizacja oceny wstępnej DPIA (DPIA Screening) oraz pełnego badania DPIA.
  - Opracowanie Rejestru Czynności Przetwarzania (ROPA / Data-Flow Decision).
  - Weryfikacja mechanizmów anonimizacji/pseudonimizacji (PII Redaction Engine).
- **Audit & Evidence Trail**:
  - Prowadzenie Rejestru Dowodów Zgodności (Evidence Register) powiązanego z cyklicznymi eksportami CSV/PDF.
  - Weryfikacja spójności sum kontrolnych (SHA-256) oraz timestampingu eksportowanych danych.
- **Integracja z Dokumentacją Architektoniczną**:
  - Walidacja zgodności zmian architektonicznych z wytycznymi z [`docs/rfcs/0001-initial-scope.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/rfcs/0001-initial-scope.md), [`docs/compliance/emakler-profile.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/compliance/emakler-profile.md) oraz Freeze Bundle v1.0.
- **Nadzór nad Governance & Rozliczeniami**:
  - Ocena zgodności propozycjonalnego Contribution Ledger (RFC-0002) pod kątem wymogów braku wartości finansowej/zastępczej (Legal & Financial Boundary).

---

## 5. Wejścia i Powiązane Dokumenty (Inputs)

Compliance Officer realizuje swoje zadania w oparciu o następujące dokumenty repozytorium jako źródła wejściowe:
1. [`docs/rfcs/0001-initial-scope.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/rfcs/0001-initial-scope.md) — Definicja granic scope v1.0.
2. [`docs/STAGE0_STATUS.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/STAGE0_STATUS.md) — Stan i wymogi odbioru Etapu 0.
3. [`docs/threat-model.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/threat-model.md) — Minimalny model zagrożeń i niezmienniki bezpieczeństwa.
4. [`docs/compliance/emakler-profile.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/compliance/emakler-profile.md) — Profil zgodności i ograniczenia kanału eMakler.
5. [`docs/compliance/export-api-register.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/compliance/export-api-register.md) — Rejestr oficjalnych eksportów i interfejsów brokerów.
6. **Freeze Bundle v1.0** (w szczególności [`docs/research/freeze-bundle-v1.0/regulatory-scope.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/research/freeze-bundle-v1.0/regulatory-scope.md) i `requirements.md`).

---

## 6. Wymagane Wyniki i Artefakty Dowodowe (Deliverables)

Rola dostarcza i utrzymuje w repozytorium następujące formalne artefakty:
1. **Regulatory Applicability Matrix**: Macierz stosowalności przepisów prawnych (z usuniętymi wartościami `TBD`).
2. **DPIA Screening & Decision Document**: Dokument oceny skutków przetwarzania danych osobowych.
3. **Data-Flow & ROPA Decision**: Mapa przepływu danych i Rejestr Czynności Przetwarzania.
4. **Compliance Evidence Register**: Rejestr dowodów zgodności dla każdego wydania (w tym sumy kontrolne SHA-256).
5. **Compliance Requirements Backlog**: Zestaw zweryfikowanych wymogów zgodności w backlogu projektu.
6. **Audit Checklist & Gate Recommendation**: Checklisty audytowe i rekomendacje decyzyjne dla bramek etapowych (`Accepted / Revised / Rejected`).

---

## 7. Macierz Odpowiedzialności RACI

| Obszar / Decyzja | Product Owner (PO) | Compliance Officer (CO) | Legal Counsel (LC) | Security Reviewer (SR) | Independent Oracle (IO) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Definicja Scope Produktu | **A / R** | C | C | C | I |
| Ocena Zgodności z RODO / DPIA | C | **A / R** | C | C | I |
| Wiążąca Wykładnia Prawa / Opinia | I | C | **A / R** | I | I |
| Zatwierdzenie Threat Modelu | I | C | I | **A / R** | I |
| Zmiana statusu w Applicability Matrix | I | **R** | **A** | I | C |
| Decyzja Bramki Etapu 0 (`Accepted/Revised/Rejected`) | **A** | **R** | C | C | **R** |
| Zmiana Zastrzeżonego Scope (VETO) | C | **A / R (VETO)** | **A (VETO)** | C | I |
| Przegląd Contribution Ledger (RFC-0002) | C | **R** | **A** | I | **R** |

*Legenda*: **A** – Accountable (Ostatecznie odpowiedzialny/Decydent), **R** – Responsible (Wykonawca/Nadzorca), **C** – Consulted (Konsultowany), **I** – Informed (Informowany).

---

## 8. Warunki STOP / VETO oraz Ścieżka Eskalacji

### Warunki Bezwzględnego Zatrzymania Prac (STOP / VETO):
Prace deweloperskie lub publikacyjne ulegają **natychmiastowemu zatrzymaniu** w przypadku stwierdzenia któregokolwiek z poniższych zdarzeń:
1. **Automatyzacja UI / Web Scraping**: Próba wdrożenia kodu opartego o automatyzację przeglądarki (Selenium/Playwright) w relacji z eMaklerem lub brokerem zabraniającym takich praktyk.
2. **Wyciek PII / Sekretów**: Wykrycie w logach, artefaktach lub repozytorium nieprzefiltrowanych danych osobowych lub kluczy prywatnych.
3. **Prawdziwe Dane w Fazie POC**: Użycie rzeczywistych danych rachunku maklerskiego zamiast danych syntetycznych w Etapie 0.
4. **Brak Zatwierdzenia Weryfikatora**: Próba przejścia bramki etapowej bez niezależnego review i akceptacji.

### Ścieżka Eskalacji:
1. Wykrycie naruszenia $\rightarrow$ Zgłoszenie statusu `STOP / BLOCK` przez Compliance Officera w Issue/PR.
2. Powiadomienie PO oraz Security Reviewera.
3. Wstrzymanie pipeline'u CI/CD i publikacji.
4. Analiza problemu przez Legal Counsel / Compliance Officer $\rightarrow$ Opracowanie planu naprawczego.
5. Dopiero po uzyskaniu podpisu `APPROVED` w Rejestrze Dowodów następuje ponowne odblokowanie prac.

---

## 9. Cadence i Kryteria Odbioru Roli (Definition of Done)

### Częstotliwość Przeglądów (Cadence):
- **Cyklicznie**: Cotygodniowa weryfikacja logów i artefaktów pod kątem PII.
- **Zdarzeniowo**: Przegląd przy każdej zmianie regulaminu brokera, publikacji nowego RFC lub przed każdym odbiorem bramki etapowej (Stage Gate).

### Kryteria Odbioru Kontraktu Roli (DoD dla Issue #11):
- [x] Dokument zawiera sekcje: cel, mandat, poza mandatem, odpowiedzialności, RACI, wejścia, wyniki, warunki STOP/VETO, eskalacja, cadence i kryteria odbioru.
- [x] Każda decyzja regulacyjna posiada określonego właściciela (RACI) i ślad akceptacji.
- [x] Uniemożliwiono przejście `Regulatory Applicability Matrix` ze stanu `TBD` bez niezależnego review i źródła prawnego.
- [x] Dokument wyraźnie zastrzega, że rola PO oraz niniejszy tekst nie stanowią opinii prawnej.
- [x] Dokument nie autoryzuje operowania na realnych danych, rachunkach ani automatyzacji egzekucji zleceń.
- [x] Warunki STOP są w 100% spójne z RFC-0001 i statusem Etapu 0.
- [x] Artykułowano wymóg uzyskania niezależnego review przez co najmniej jedną osobę trzecią.

---

## 10. Profil Kandydata i Informacje Orientacyjne

### Wymagania Obowiązkowe (Must-have):
- 3+ lat doświadczenia na stanowisku Compliance Officer, Data Protection Officer lub Regulatory Risk Analyst w sektorze finansowym/FinTech.
- Praktyczna znajomość RODO (w szczególności art. 5, 25, 32, 35 - DPIA) oraz wymogów KNF dotyczących outsourcingu i chmury obliczeniowej.
- Doświadczenie w tworzeniu Rejestrów Czynności Przetwarzania (ROPA) i procedur anonimizacji.

### Wymagania Preferowane (Nice-to-have):
- Certyfikacja CIPP/E, CIPM lub równoważna.
- Doświadczenie w audytach systemów maklerskich i obrotu instrumentami finansowymi (MiFID II).

### Informacja Orientacyjna o Wynagrodzeniu *(Stan na Q3 2026, charakter wyłącznie informacyjny)*:
- Kontrakt B2B / Konsultacje: *1 200 – 2 500 PLN / dzień netto*.
- Umowa / Pełny etat: *18 000 – 30 000 PLN / miesiąc brutto*.