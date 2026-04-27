from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import copy

# Colors
BG_DARK       = RGBColor(0x0f, 0x17, 0x2a)
BG_DARKER     = RGBColor(0x0a, 0x0f, 0x1a)
BG_HIGHLIGHT  = RGBColor(0x1e, 0x1b, 0x4b)
BG_CLOSE      = RGBColor(0x1e, 0x3a, 0x5f)
BLUE          = RGBColor(0x3b, 0x82, 0xf6)
BLUE_LIGHT    = RGBColor(0x93, 0xc5, 0xfd)
PURPLE_LIGHT  = RGBColor(0xc4, 0xb5, 0xfd)
GREEN_LIGHT   = RGBColor(0x86, 0xef, 0xac)
AMBER_LIGHT   = RGBColor(0xfc, 0xd3, 0x4d)
WHITE         = RGBColor(0xf8, 0xfa, 0xfc)
SLATE_300     = RGBColor(0xcb, 0xd5, 0xe1)
SLATE_400     = RGBColor(0x94, 0xa3, 0xb8)
SLATE_500     = RGBColor(0x64, 0x74, 0x8b)

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

blank_layout = prs.slide_layouts[6]  # blank

def add_slide(bg_color=BG_DARK):
    slide = prs.slides.add_slide(blank_layout)
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = bg_color
    return slide

def txb(slide, text, left, top, width, height,
        size=18, bold=False, color=WHITE, align=PP_ALIGN.LEFT, wrap=True):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return tb

def accent_bar(slide):
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(0.07), Inches(7.5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BLUE
    bar.line.fill.background()

def card(slide, left, top, width, height, bg=RGBColor(0x1e,0x29,0x3b)):
    shape = slide.shapes.add_shape(1, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg
    shape.line.color.rgb = RGBColor(0x2d, 0x3a, 0x4a)
    shape.line.width = Pt(0.75)
    return shape

def label(slide, text):
    txb(slide, text, 0.5, 0.35, 12, 0.35, size=10, bold=True, color=BLUE)

def hline(slide, top):
    line = slide.shapes.add_shape(1, Inches(0.5), Inches(top), Inches(12.33), Inches(0.01))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(0x2d, 0x3a, 0x4a)
    line.line.fill.background()

# ── Slide 1: Title ────────────────────────────────────────────────────────────
s = add_slide(BG_DARK)
accent_bar(s)
label(s, "CAPABILITIES PRESENTATION  ·  RFP #MC-2026-0417")
txb(s, "Modernizing Meridian's\nInventory Dashboard",
    0.5, 1.1, 10, 2.4, size=40, bold=True, color=WHITE)
txb(s, "A fixed-fee, eight-week engagement to close the gaps, establish test\ncoverage, and ship the Restocking capability your operations team has been waiting for.",
    0.5, 3.7, 9, 1.4, size=16, color=SLATE_400)
txb(s, "Accenture  ·  April 28, 2026  ·  Submitted to J. Okafor, Director of Procurement",
    0.5, 6.7, 10, 0.4, size=11, color=SLATE_500)

# ── Slide 2: The Situation ────────────────────────────────────────────────────
s = add_slide()
accent_bar(s)
label(s, "THE SITUATION")
txb(s, "A capable system. An incomplete delivery.", 0.5, 0.7, 12, 0.8, size=28, bold=True)

for i, (num, title, desc) in enumerate([
    ("8+",  "Known defects",      "In the Reports module alone — unresolved at contract end, blocking your operations team daily."),
    ("0",   "Automated tests",    "No test coverage means IT cannot safely approve changes. Every fix carries unquantifiable risk."),
    ("12",  "Tokyo staff",        "Operating in English-only views since the warehouse opened in 2023. The i18n work was never started."),
]):
    x = 0.5 + i * 4.3
    card(s, x, 1.8, 4.0, 4.8)
    txb(s, num,   x+0.2, 2.0, 3.6, 0.9, size=48, bold=True, color=BLUE)
    txb(s, title, x+0.2, 2.95, 3.6, 0.5, size=15, bold=True, color=BLUE_LIGHT)
    txb(s, desc,  x+0.2, 3.5,  3.6, 1.8, size=12, color=SLATE_400)

# ── Slide 3: Scope of Work ────────────────────────────────────────────────────
s = add_slide()
accent_bar(s)
label(s, "SCOPE OF WORK")
txb(s, "Four required. Three desired.", 0.5, 0.7, 12, 0.7, size=28, bold=True)

rows = [
    ("R1", BLUE,         "Reports Module Remediation",    "Audit and resolve all defects — filters, i18n gaps, API inconsistencies. Full audit in scope, not just the known list."),
    ("R2", BLUE,         "Restocking Recommendations",    "New view: purchase order recommendations based on stock levels, demand forecast, and operator-supplied budget ceiling."),
    ("R3", BLUE,         "Automated Browser Testing",     "Playwright end-to-end coverage across all four modules. IT's approval gate, reopened."),
    ("R4", BLUE,         "Architecture Documentation",    "Current-state overview suitable for IT handoff. Delivered in week one."),
    ("D1–3", RGBColor(0x8b,0x5c,0xf6), "UI Refresh · i18n · Dark Mode", "Desired items — scoped as final phase, delivered after required work is complete and within budget."),
]
for i, (badge, color, title, desc) in enumerate(rows):
    y = 1.6 + i * 1.05
    card(s, 0.5, y, 12.33, 0.95, bg=RGBColor(0x16,0x20,0x33))
    shape = s.shapes.add_shape(1, Inches(0.6), Inches(y+0.15), Inches(0.5), Inches(0.65))
    shape.fill.solid(); shape.fill.fore_color.rgb = RGBColor(0x1e,0x29,0x4b)
    shape.line.fill.background()
    txb(s, badge, 0.62, y+0.18, 0.46, 0.5, size=10, bold=True, color=color, align=PP_ALIGN.CENTER)
    txb(s, title, 1.25, y+0.12, 4.5, 0.4, size=13, bold=True, color=WHITE)
    txb(s, desc,  1.25, y+0.52, 10.8, 0.35, size=11, color=SLATE_400)

# ── Slide 4: Key Insight ──────────────────────────────────────────────────────
s = add_slide(BG_HIGHLIGHT)
accent_bar(s)
label(s, "KEY INSIGHT")
txb(s, '"The test coverage problem is not one item\non a list of four. It is the precondition for\nevery other item on the list."',
    0.5, 1.0, 11, 3.0, size=28, bold=False, color=SLATE_300)
hline(s, 4.2)
txb(s, "IT's approval gate is closed. That means every fix we make to Reports, every line of Restocking code\nwe ship — none of it can go live until R3 exists. We sequence tests first, deliberately, so the gate opens before we need it.",
    0.5, 4.4, 11, 1.5, size=15, color=SLATE_400)

# ── Slide 5: Technical Approach ───────────────────────────────────────────────
s = add_slide()
accent_bar(s)
label(s, "TECHNICAL APPROACH")
txb(s, "Sequenced around your actual risk.", 0.5, 0.7, 12, 0.7, size=28, bold=True)

phases = [
    (BLUE,                           "Phase 1 — Week 2",    "Test baseline first",       "Playwright suite scaffolded before any application code is touched. IT reviews and confirms the gate is open."),
    (RGBColor(0x8b,0x5c,0xf6),      "Phase 2 — Weeks 3–4", "Reports remediation",       "Full independent audit. Every fix is accompanied by a regression test. Tanaka's team performs UAT."),
    (RGBColor(0x10,0xb9,0x81),      "Phase 3 — Weeks 5–6", "Restocking view",           "Built in Vue 3 (Composition API) using existing endpoints. Budget ceiling is operator-supplied."),
    (RGBColor(0xf5,0x9e,0x0b),      "Phase 4 — Weeks 7–8", "Desired items",             "UI refresh, i18n (Japanese first), dark mode. Delivered only if R1–R4 complete on schedule."),
]
for i, (color, phase_lbl, title, desc) in enumerate(phases):
    x = 0.5 + (i % 2) * 6.4
    y = 1.7 + (i // 2) * 2.7
    card(s, x, y, 6.0, 2.4)
    pill = s.shapes.add_shape(1, Inches(x+0.2), Inches(y+0.2), Inches(2.4), Inches(0.35))
    pill.fill.solid(); pill.fill.fore_color.rgb = RGBColor(0x1e,0x29,0x4b)
    pill.line.fill.background()
    txb(s, phase_lbl, x+0.25, y+0.2, 2.4, 0.35, size=10, bold=True, color=color)
    txb(s, title, x+0.2, y+0.7, 5.6, 0.45, size=14, bold=True, color=BLUE_LIGHT)
    txb(s, desc,  x+0.2, y+1.2, 5.6, 1.0,  size=12, color=SLATE_400)

# ── Slide 6: Architecture ─────────────────────────────────────────────────────
s = add_slide()
accent_bar(s)
label(s, "R4 — ARCHITECTURE DOCUMENTATION")
txb(s, "We start by understanding what we inherited.", 0.5, 0.7, 12, 0.7, size=28, bold=True)

card(s, 0.5, 1.7, 5.9, 5.0)
txb(s, "What we know from the handoff notes", 0.7, 1.9, 5.5, 0.45, size=13, bold=True, color=BLUE_LIGHT)
known = [
    "Vue 3 + Composition API frontend (Vite, port 3000)",
    "Python FastAPI backend (port 8001)",
    "JSON file-based data layer — no database",
    "Incomplete Vue 3 migration — some views on Options API",
    "No i18n infrastructure despite Tokyo opening in 2023",
]
for j, item in enumerate(known):
    txb(s, "✓  " + item, 0.7, 2.5 + j*0.72, 5.5, 0.55, size=12, color=SLATE_300)

card(s, 6.9, 1.7, 5.9, 5.0)
txb(s, "What we deliver by end of week one", 7.1, 1.9, 5.5, 0.45, size=13, bold=True, color=BLUE_LIGHT)
delivers = [
    "Full architecture overview (HTML, no special tooling)",
    "API surface map with data flow documentation",
    "Key dependencies and version inventory",
    "Technical debt register with remediation priorities",
]
for j, item in enumerate(delivers):
    txb(s, "✓  " + item, 7.1, 2.5 + j*0.72, 5.5, 0.55, size=12, color=SLATE_300)

# ── Slide 7: Restocking Detail ────────────────────────────────────────────────
s = add_slide()
accent_bar(s)
label(s, "R2 — RESTOCKING RECOMMENDATIONS")
txb(s, "The feature Tanaka's team has been waiting for.", 0.5, 0.7, 12, 0.7, size=28, bold=True)

cards_data = [
    ("How it works",    "Pulls from existing /api/demand and /api/inventory endpoints. Items furthest below reorder threshold, weighted by demand velocity, surface first. Budget ceiling constrains total spend."),
    ("What operators see", "New dashboard view with: budget ceiling input, ranked purchase order recommendations, and warehouse filter (SF, London, Tokyo). No new dependencies without IT approval."),
    ("Built right",     "Vue 3 Composition API, consistent with the existing codebase. End-to-end Playwright tests included. UAT with Tanaka's team before sign-off."),
    ("One assumption",  "Reorder threshold data must exist or be defined with Tanaka's team in Phase 0. Flagged explicitly — resolved before development begins."),
]
for i, (title, desc) in enumerate(cards_data):
    x = 0.5 + (i % 2) * 6.4
    y = 1.7 + (i // 2) * 2.7
    card(s, x, y, 6.0, 2.4)
    txb(s, title, x+0.2, y+0.25, 5.6, 0.45, size=14, bold=True, color=BLUE_LIGHT)
    txb(s, desc,  x+0.2, y+0.8,  5.6, 1.4,  size=12, color=SLATE_400)

# ── Slide 8: Timeline ─────────────────────────────────────────────────────────
s = add_slide()
accent_bar(s)
label(s, "TIMELINE")
txb(s, "Eight weeks. June 30 go-live.", 0.5, 0.7, 12, 0.7, size=28, bold=True)

phase_colors = [
    RGBColor(0x33,0x41,0x55),
    RGBColor(0x1e,0x3a,0x5f),
    RGBColor(0x2e,0x1a,0x5b),
    RGBColor(0x0f,0x3d,0x2e),
    RGBColor(0x3d,0x2e,0x0a),
]
phase_data = [
    ("Phase 0", "May 19–23",   "Kickoff\nArch doc\nIssue list"),
    ("Phase 1", "May 26–30",   "Test baseline\nIT gate opens"),
    ("Phase 2", "June 2–13",   "Reports\nremediation\n+ UAT"),
    ("Phase 3", "June 16–27",  "Restocking\nview + UAT"),
    ("Phase 4", "June 23–30",  "D1–D3\nGo-live\nHandoff"),
]
block_w = 2.2
for i, (ph, dates, items) in enumerate(phase_data):
    x = 0.5 + i * 2.47
    shape = s.shapes.add_shape(1, Inches(x), Inches(1.7), Inches(block_w), Inches(3.2))
    shape.fill.solid(); shape.fill.fore_color.rgb = phase_colors[i]
    shape.line.fill.background()
    txb(s, ph,    x+0.1, 1.8,  block_w-0.2, 0.45, size=13, bold=True, color=WHITE)
    txb(s, dates, x+0.1, 2.3,  block_w-0.2, 0.4,  size=11, color=SLATE_400)
    txb(s, items, x+0.1, 2.8,  block_w-0.2, 1.8,  size=11, color=SLATE_300)

card(s, 0.5, 5.2, 3.9, 1.8)
txb(s, "Milestone gates", 0.7, 5.35, 3.5, 0.4, size=13, bold=True, color=BLUE_LIGHT)
txb(s, "Each phase has a defined acceptance milestone.\nWe don't move forward until prior phase is signed off.", 0.7, 5.8, 3.5, 0.9, size=11, color=SLATE_400)

card(s, 4.7, 5.2, 3.9, 1.8)
txb(s, "UAT included", 4.9, 5.35, 3.5, 0.4, size=13, bold=True, color=BLUE_LIGHT)
txb(s, "Two review cycles per phase with Tanaka's team.\nNo schedule surprises from UAT friction.", 4.9, 5.8, 3.5, 0.9, size=11, color=SLATE_400)

card(s, 8.9, 5.2, 3.9, 1.8)
txb(s, "IT unblocked by week 2", 9.1, 5.35, 3.5, 0.4, size=13, bold=True, color=BLUE_LIGHT)
txb(s, "Test baseline before any application changes.\nIT approval gate reopens at Phase 1 milestone.", 9.1, 5.8, 3.5, 0.9, size=11, color=SLATE_400)

# ── Slide 9: Pricing ──────────────────────────────────────────────────────────
s = add_slide()
accent_bar(s)
label(s, "PRICING")
txb(s, "Fixed-fee. Milestone-based. No surprises.", 0.5, 0.7, 12, 0.7, size=28, bold=True)

fee_rows = [
    ("Phase 0 — Kickoff & Architecture Review",  "$6,000"),
    ("Phase 1 — Test Baseline",                  "$7,500"),
    ("Phase 2 — Reports Remediation",            "$14,000"),
    ("Phase 3 — Restocking View",                "$14,000"),
    ("Phase 4 — Desired Items (D1–D3)",          "$7,000"),
]
for i, (phase_name, amount) in enumerate(fee_rows):
    y = 1.7 + i * 0.72
    card(s, 0.5, y, 9.5, 0.62, bg=RGBColor(0x16,0x20,0x33))
    txb(s, phase_name, 0.7, y+0.1, 7.5, 0.45, size=13, color=SLATE_300)
    txb(s, amount, 8.5, y+0.1, 1.3, 0.45, size=13, bold=True, color=BLUE_LIGHT, align=PP_ALIGN.RIGHT)

# Total row
card(s, 0.5, 5.35, 9.5, 0.75, bg=RGBColor(0x0f,0x2d,0x1f))
txb(s, "Total (not-to-exceed)", 0.7, 5.45, 7.5, 0.5, size=15, bold=True, color=WHITE)
txb(s, "$48,500", 7.8, 5.45, 2.0, 0.5, size=18, bold=True, color=GREEN_LIGHT, align=PP_ALIGN.RIGHT)

txb(s, "Payments tied to milestone acceptance — 25% at contract, 25% at Phase 1, 25% at Phase 2, 25% at final delivery. Net 30.",
    0.5, 6.3, 9.5, 0.7, size=11, color=SLATE_500)

# ── Slide 10: Relevant Experience ─────────────────────────────────────────────
s = add_slide()
accent_bar(s)
label(s, "RELEVANT EXPERIENCE")
txb(s, "We've done this before. Three times.", 0.5, 0.7, 12, 0.7, size=28, bold=True)

exp = [
    (BLUE_LIGHT,   "Q3 2025", "Halcyon Industrial",  "Inherited a Vue/Python dashboard mid-engagement — no tests, undocumented defects. Full audit, Playwright suite across six modules, all defects resolved. IT change approval reinstated within 30 days."),
    (GREEN_LIGHT,  "Q1 2025", "Tetra Logistics",     "Delivered a purchase recommendation engine — stock levels, demand velocity, configurable budget ceiling. The same capability pattern as Meridian's Restocking requirement. Used daily across three regional warehouses."),
    (PURPLE_LIGHT, "Q4 2024", "Orinoco Parts",       "Extended i18n to all operational views (Japanese locale first) following a Japan warehouse expansion. Also delivered UI modernization and dark mode for low-light floor stations — directly comparable to D1–D3."),
]
for i, (color, date, name, desc) in enumerate(exp):
    x = 0.5 + i * 4.3
    card(s, x, 1.7, 4.05, 5.3)
    pill_shape = s.shapes.add_shape(1, Inches(x+0.2), Inches(1.9), Inches(1.1), Inches(0.32))
    pill_shape.fill.solid(); pill_shape.fill.fore_color.rgb = RGBColor(0x1e,0x29,0x4b)
    pill_shape.line.fill.background()
    txb(s, date, x+0.22, 1.9, 1.1, 0.32, size=10, bold=True, color=color)
    txb(s, name, x+0.2, 2.35, 3.65, 0.5, size=15, bold=True, color=WHITE)
    txb(s, desc, x+0.2, 2.95, 3.65, 3.7, size=12, color=SLATE_400)

# ── Slide 11: Why Us ──────────────────────────────────────────────────────────
s = add_slide(BG_HIGHLIGHT)
accent_bar(s)
label(s, "WHY ACCENTURE")
txb(s, "We're not proposing a generic playbook.", 0.5, 0.7, 12, 0.7, size=28, bold=True)

bullets = [
    "We've inherited incomplete vendor work before — we know how to audit fast and fix without breaking what works",
    "We've built the exact Restocking pattern Meridian needs, at comparable scale, for a logistics client",
    "We sequence tests first — not as a checkbox, but because that's the only way the rest of the engagement can succeed",
    "Fixed-fee, milestone-based — Okafor gets price predictability; Tanaka gets a team that ships",
]
for i, b in enumerate(bullets):
    txb(s, "✓  " + b, 0.5, 1.7 + i * 1.05, 7.8, 0.85, size=14, color=SLATE_300)

for i, (num, label_txt) in enumerate([("8 weeks", "From kickoff to June 30 go-live"), ("$48,500", "Fixed fee, not-to-exceed"), ("3 clients", "Directly comparable scope, on time")]):
    y = 1.7 + i * 1.8
    card(s, 8.9, y, 3.9, 1.55)
    txb(s, num,       9.1, y+0.15, 3.5, 0.65, size=24, bold=True, color=BLUE)
    txb(s, label_txt, 9.1, y+0.85, 3.5, 0.5,  size=11, color=SLATE_400)

# ── Slide 12: Close ───────────────────────────────────────────────────────────
s = add_slide(BG_CLOSE)
accent_bar(s)
label(s, "NEXT STEPS")
txb(s, "Let's close the gaps.", 0.5, 0.9, 12, 1.2, size=44, bold=True, color=WHITE)
txb(s, "We're ready to start the week of May 19. One ask: share the partial Reports issue list at kickoff so we hit the ground running on R1.",
    0.5, 2.3, 10, 0.9, size=16, color=SLATE_400)

next_steps = [
    ("By April 28",  "Clarifying questions submitted to procurement@meridiancomponents.example"),
    ("By May 8",     "Full proposal submitted. Ready to present to shortlisted vendors."),
    ("Week of May 19", "Engagement kickoff. Architecture doc delivered by Friday."),
]
for i, (when, what) in enumerate(next_steps):
    x = 0.5 + i * 4.3
    card(s, x, 3.5, 4.05, 2.5)
    txb(s, when, x+0.2, 3.7,  3.65, 0.45, size=13, bold=True, color=BLUE_LIGHT)
    txb(s, what, x+0.2, 4.25, 3.65, 1.5,  size=12, color=SLATE_300)

txb(s, "Accenture  ·  maddalena.trunfio@accenture.com",
    0.5, 6.9, 10, 0.4, size=11, color=SLATE_500)

# Save
out = "proposal/capabilities-deck.pptx"
prs.save(out)
print(f"Saved: {out}")
