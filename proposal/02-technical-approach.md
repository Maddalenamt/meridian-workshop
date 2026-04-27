# Technical Approach

**RFP #MC-2026-0417 — Meridian Components**

---

Our technical approach addresses each requirement in §3 of the RFP. Where the RFP references known gaps, we describe how we will close them. Where it leaves scope open, we describe the assumptions we are working from and flag where Meridian input will sharpen the estimate.

---

## R3 — Automated Browser Testing (delivered first)

We will establish end-to-end test coverage before touching any application code. This is the precondition for everything that follows: IT's approval gate does not open until a test baseline exists, and without it, every change we make to Reports or Restocking carries unquantifiable risk.

We will use Playwright for browser-level testing, covering all four modules — Dashboard, Inventory, Orders, and Reports — plus the new Restocking view once delivered. Test coverage will include:

- Page load and rendering for each view
- Filter application and result verification (the class of defect most prevalent in the Reports module)
- Data table interactions and pagination where applicable
- The full Restocking recommendation flow end-to-end

Tests will run against the local development stack and will be structured so Meridian IT can integrate them into whatever CI pipeline they adopt going forward.

**Assumption:** Meridian IT will define any additional flow-specific criteria before test development begins. Our baseline plan covers all four modules; we will incorporate IT's list into the test plan during kickoff.

---

## R1 — Reports Module Remediation

We will perform a full independent audit of the Reports module, using Meridian's partial issue list as a starting point. Known issue categories from the handoff notes — filter wiring, internationalization gaps, inconsistent API patterns — give us a clear starting inventory. We expect to find additional issues during audit; all confirmed defects will be documented and resolved within scope.

Our approach:

1. **Audit phase:** Walk every filter, data view, and edge case in the Reports module. Log all defects against the known list and any newly discovered issues.
2. **Triage:** Classify by severity. UI cosmetic issues and data correctness bugs are treated differently.
3. **Remediation:** Fix in severity order. Each fix is accompanied by a Playwright regression test so the defect cannot reintroduce silently.
4. **Verification:** Tanaka's team reviews the remediated module against the original issue list before we close R1.

**Assumption:** The partial issue list Meridian holds will be shared at engagement kickoff. Items on that list are in scope; items discovered during audit are also in scope at no additional cost.

---

## R2 — Restocking Recommendations

The Restocking view is a net-new capability. It will appear as a new page in the existing dashboard, consistent with the current navigation structure, and will allow operations staff to:

- Input a budget ceiling (operator-supplied, per the RFP)
- See recommended purchase orders ranked by priority, derived from current stock levels and demand forecast data already present in the system
- Filter recommendations by warehouse (San Francisco, London, Tokyo)

The recommendation logic will use the existing `/api/demand` and `/api/inventory` endpoints as data sources, applying a straightforward prioritization algorithm: items furthest below their reorder threshold, weighted by demand velocity, are surfaced first. The budget ceiling constrains total recommended spend.

The frontend will be built in Vue 3 using the Composition API, consistent with the application's current architecture. We will not introduce new dependencies without prior discussion with Meridian IT.

**Assumption:** Reorder thresholds are either present in the existing data or can be agreed with Meridian operations before development begins. If threshold data does not exist, we will work with R. Tanaka's team to define sensible defaults.

---

## R4 — Architecture Documentation

We will deliver a current-state architecture overview suitable for handoff to Meridian IT. The document will cover:

- System components and their relationships (frontend, backend, data layer)
- API surface and data flow
- Key dependencies and version constraints
- Known technical debt and recommended remediation priorities

Format will be an interactive HTML diagram, written to the proposal package, viewable in any browser without additional tooling. This ensures Meridian IT can reference and share it without requiring specific software.

The architecture review will be completed early in the engagement — it is necessary for accurate scoping of R1 and R2 and gives IT a useful artifact from week one.

---

## Desired Items (D1–D3)

These are scoped as a third phase, delivered after R1–R4 are complete and within the fixed-fee ceiling.

- **D1 (UI modernization):** Visual refresh aligned to a design direction agreed with Meridian stakeholders. We will present two or three directional options for sign-off before implementation.
- **D2 (Internationalization):** Extend i18n support to remaining modules. The Tokyo team's need is well-documented; we will prioritize Japanese locale strings for operational views first.
- **D3 (Dark mode):** Operator-selectable theme. Low implementation risk given the existing CSS token structure; the main work is systematic rather than architectural.

If budget is exhausted after R1–R4, we will deliver a prioritized backlog for D1–D3 at no additional cost so Meridian can fund them in a follow-on engagement.
