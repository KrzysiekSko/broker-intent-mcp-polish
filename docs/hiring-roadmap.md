# Hiring & Team Onboarding Roadmap

This document outlines the recruitment sequence, onboarding packages, and priority mapping for key roles in `broker-intent-mcp-polish`.

---

## 📌 Recruitment Phasing & Priority Matrix

| Phase | Role | Priority | Timeline Target | Key Focus Area | Onboarding Package |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Phase 1** | **Security Expert** | **P0 (CRITICAL)** | Immediate (Weeks 1–2) | Threat Model Review & Sign-off, PII Redaction Engine | [`JD_Security_Expert.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_Security_Expert.md), [`security-backlog.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/security-backlog.md), [`threat-model.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/threat-model.md) |
| **Phase 1** | **Compliance Officer** | **P0 (CRITICAL)** | Immediate (Weeks 1–2) | Regulatory Applicability Matrix, DPIA, Stage 0 Gate Sign-off | [`JD_Compliance_Officer.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_Compliance_Officer.md), [`emakler-profile.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/compliance/emakler-profile.md), [`regulatory-scope.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/research/freeze-bundle-v1.0/regulatory-scope.md) |
| **Phase 2** | **DevOps Engineer** | **P1 (HIGH)** | Weeks 2–4 | CI/CD Secret Scanning, SCA Integration, Automated Pipeline Hardening | [`JD_DevOps_Engineer.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_DevOps_Engineer.md), `.github/workflows/`, [`scripts/triage.py`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/scripts/triage.py) |
| **Phase 3** | **Senior Backend Lead** | **P1 (HIGH)** | Weeks 3–6 | Core Broker Intent MCP Architecture & Broker Adapter Implementation | [`JD_Senior_Backend_Lead.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_Senior_Backend_Lead.md), [`0001-initial-scope.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/rfcs/0001-initial-scope.md), `order-intent.schema.json` |

---

## 🛠️ Onboarding Package Breakdown

### 1. Security Expert (Phase 1 — Critical)
- **Goal**: Rapid audit of project architecture, threat model validation, and PII protection mechanisms.
- **Onboarding Assets**:
  - [`docs/JD_Security_Expert.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_Security_Expert.md)
  - [`docs/security-backlog.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/security-backlog.md)
  - [`docs/threat-model.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/threat-model.md)
- **Immediate First Deliverable**: Threat Model Sign-off and PII Redaction DoD.

### 2. Compliance Officer (Phase 1 — Critical)
- **Goal**: Establishing operational governance, legal boundaries, and Stage 0 gate approval.
- **Onboarding Assets**:
  - [`docs/JD_Compliance_Officer.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_Compliance_Officer.md)
  - [`docs/compliance/emakler-profile.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/compliance/emakler-profile.md)
  - [`docs/compliance/export-api-register.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/compliance/export-api-register.md)
- **Immediate First Deliverable**: Regulatory Applicability Matrix completion (resolving `TBD` states).

### 3. DevOps Engineer (Phase 2 — High)
- **Goal**: CI/CD automation, secret scanning, and environment reproducibility.
- **Onboarding Assets**:
  - [`docs/JD_DevOps_Engineer.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_DevOps_Engineer.md)
  - `.github/workflows/triage-workflow.yml`
- **Immediate First Deliverable**: SCA & Secret Scanning CI integration.

### 4. Senior Backend Lead (Phase 3 — High)
- **Goal**: Core MCP server architecture, order intent state machine, and broker adapter interfaces.
- **Onboarding Assets**:
  - [`docs/JD_Senior_Backend_Lead.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_Senior_Backend_Lead.md)
  - [`docs/rfcs/0001-initial-scope.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/rfcs/0001-initial-scope.md)
  - `docs/research/freeze-bundle-v1.0/order-intent.schema.json`
- **Immediate First Deliverable**: Technical roadmap for Stage 1 adapter development.

---

## 💰 Engagement & Rate Reference (Indicative Q3 2026)

- **Security Expert**: Short-term consultancy / sprint (2–6 weeks) — *2 000 – 4 000 PLN / day*.
- **Compliance Officer**: B2B consultancy (*1 200 – 2 500 PLN / day*) or Full-time (*18 000 – 30 000 PLN / month*).
- **DevOps Engineer**: Sprint contract (1–2 weeks) — *1 500 – 3 000 PLN / day*.
- **Senior Backend Lead**: Full-time (*25 000 – 40 000 PLN / month*) or Senior B2B (*3 000 – 5 000 PLN / day*).
