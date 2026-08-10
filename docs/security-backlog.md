# Security Domain Backlog & Definition of Done (DoD)

This document establishes the official **Security Backlog** for `broker-intent-mcp-polish`. It organizes security engineering, compliance, and infrastructure hardening tasks into three parallel/sequential streams for onboarding the Security Expert role (as defined in [`JD_Security_Expert.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_Security_Expert.md)).

---

## 📌 Summary Matrix

| Task ID | Title / Task Name | Stream | Priority | Dependency | Definition of Done (DoD) |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **SEC-01** | Threat Model Review & Sign-off | Strumień A | **CRITICAL** | $\emptyset$ | Approved threat matrix, documented attack vectors (Prompt Injection, MCP scope), and mitigation sign-off. |
| **SEC-02** | PII Redaction Engine (RODO Art. 5) | Strumień B | **CRITICAL** | SEC-01 | 100% automated redaction of sensitive financial/personal data in logs & MCP responses; verified by unit tests. |
| **SEC-03** | Dependency & Secret Audit (SCA) | Strumień C | **HIGH** | PR #6 | Automated CVE and secret scanning integrated in CI/CD pipeline blocking P0/P1 vulnerabilities. |
| **SEC-04** | MCP Protocol & Transport Hardening | Strumień A | **HIGH** | SEC-01 | Request authenticity, capability isolation, and least-privilege enforcement in MCP transport. |
| **SEC-05** | Stage 5 Infrastructure Hardening | Strumień C | **MEDIUM** | SEC-03 | OS/Container hardening audit completed with zero unmitigated critical vulnerabilities. |

---

## 🛠️ Detailed Stream Breakdown

### Strumień A: Fundamenty i Analiza (The Blueprint)

#### SEC-01: Threat Model Review & Sign-off
- **Objective**: Audit and approve the baseline threat model in [`docs/threat-model.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/threat-model.md).
- **Scope**:
  - Evaluate threat vectors: Prompt Injection, intent tampering, replay attacks, stale snapshots, PII leaks, and MCP capability escalation.
  - Establish boundary invariants (e.g., AI model is never a security boundary; eMakler orders remain strictly manual).
- **Definition of Done (DoD)**:
  1. Threat model reviewed and signed off by Security Expert.
  2. Attack surface mapped with explicit mitigation strategies assigned to each vector.
  3. Formal review report added to repository.

#### SEC-04: MCP Protocol & Transport Hardening
- **Objective**: Harden transport layer and capability boundaries for the Model Context Protocol server.
- **Scope**:
  - Enforce least-privilege capability registry.
  - Implement request signature verification and payload integrity checks.
- **Definition of Done (DoD)**:
  1. Capability registry prevents out-of-scope tool invocation.
  2. Transport layer passes integrity and authenticity verification.

---

### Strumień B: Prywatność i Zgodność (The Shield)

#### SEC-02: PII Redaction Engine (RODO Art. 5)
- **Objective**: Implement automated PII/secret scrubbing across log outputs, export files, and MCP tool responses.
- **Scope**:
  - Filter account numbers, names, personal IDs, tokens, and credentials.
  - Support fail-closed behavior on unclassified sensitive streams.
- **Definition of Done (DoD)**:
  1. Automated unit/integration tests verify 100% PII removal on synthetic datasets.
  2. Log audit confirms zero sensitive data leaks in application outputs.
  3. Compliance sign-off matching requirements in [`JD_Compliance_Officer.md`](file:///C:/Users/Specjalista.HP-SPECJALISTA/broker-intent-mcp-polish/docs/JD_Compliance_Officer.md).

---

### Strumień C: Utwardzanie i Infrastruktura (The Fortress)

#### SEC-03: Dependency & Secret Audit (SCA)
- **Objective**: Integrate automated Software Composition Analysis (SCA) and secret scanning into GitHub Actions.
- **Scope**:
  - Scan dependencies for known CVEs.
  - Scan repository commits and PRs for leaked API keys, tokens, or credentials.
- **Definition of Done (DoD)**:
  1. Automated CI check blocks PRs containing secrets or high-severity CVEs.
  2. Zero unmitigated P0/P1 dependencies in `main`.

#### SEC-05: Stage 5 Infrastructure Hardening
- **Objective**: Harden container/host environment and deployment pipeline.
- **Scope**:
  - Minimal container base images, non-root user execution, filesystem read-only locks.
  - Port and network egress restriction.
- **Definition of Done (DoD)**:
  1. Container/OS hardening report completed.
  2. Zero open critical findings in infrastructure vulnerability scan.
