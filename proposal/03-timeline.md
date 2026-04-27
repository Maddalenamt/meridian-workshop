# Timeline

**RFP #MC-2026-0417 — Meridian Components**
**Assumed engagement start:** May 19, 2026 (week of award notification)
**Target go-live:** June 30, 2026

---

## Phased Delivery Plan

### Phase 0 — Kickoff & Architecture Review (Week 1: May 19–23)

- Engagement kickoff with Meridian stakeholders (Okafor, Tanaka, IT)
- Receive and review Meridian's partial Reports issue list
- IT defines any additional critical flow criteria for test coverage
- Full codebase architecture review; deliver `architecture.html` to Meridian IT by end of week
- Development environment verified and documented

**Milestone:** Architecture document delivered. IT approval criteria confirmed in writing.

---

### Phase 1 — Test Baseline (Week 2: May 26–30)

- Playwright test suite scaffolded and integrated with local dev stack
- Coverage: Dashboard, Inventory, Orders, Reports (existing state — tests will fail on known defects, which is expected and useful)
- Test run output shared with IT for review

**Milestone:** IT confirms test framework meets their approval criteria. Gate opens for Phase 2.

---

### Phase 2 — Reports Remediation (Weeks 3–4: June 2–13)

- Full independent audit of Reports module; all defects logged
- Remediation in severity order; each fix accompanied by a regression test
- Tanaka's team performs UAT against original issue list
- All confirmed defects resolved; test suite passing

**Milestone:** Tanaka sign-off on Reports module. R1 closed.

---

### Phase 3 — Restocking View (Weeks 5–6: June 16–27)

- Restocking view built and integrated (Vue 3, Composition API)
- Recommendation logic validated against stock and demand data
- Playwright tests added for Restocking flow end-to-end
- Tanaka's team performs UAT

**Milestone:** Restocking view in production. R2 and R3 fully closed.

---

### Phase 4 — Desired Items (Week 7–8: June 23–30) *(budget permitting)*

- D1: UI modernization — direction agreed in Phase 0, implementation here
- D2: i18n extension — Japanese locale strings for operational views
- D3: Dark mode — operator-selectable theme
- Final delivery review with all stakeholders

**Milestone:** Go-live by June 30. Handoff package delivered to Meridian IT.

---

## Summary View

| Week | Dates | Deliverable |
|------|-------|-------------|
| 1 | May 19–23 | Architecture doc, kickoff, issue list received |
| 2 | May 26–30 | Playwright test baseline |
| 3–4 | June 2–13 | Reports remediation + UAT |
| 5–6 | June 16–27 | Restocking view + UAT |
| 7–8 | June 23–30 | Desired items (D1–D3), go-live |

---

## Risk & Mitigation

| Risk | Likelihood | Mitigation |
|------|------------|------------|
| Reports defect list larger than expected | Medium | Full audit in scope; no change order for discovered items |
| IT approval criteria not defined at kickoff | Low | Milestone 1 is gated on written confirmation — we don't start Phase 1 until this is resolved |
| Reorder threshold data missing for Restocking | Medium | Assumption flagged in technical approach; defaults agreed with Tanaka in Phase 0 |
| D1–D3 not completable within fixed fee | Medium | Explicitly out of required scope; backlog delivered at no cost if not reached |
