# Methodology: Strict Filtering Logic

This document defines the exact pass/fail criteria and workflow for producing an auditable scholarship shortlist.

## Applicant Profile

- **Nationality**: Zimbabwe
- **Education**: ZIMSEC O-levels + Cambridge A-levels (English-medium schooling)
- **Target**: Undergraduate/Bachelor degree
- **Field**: STEM, specifically Electrical Engineering
- **Intake**: Fall 2026 (or equivalent term starting 2026)

---

## Filtering Criteria (C1-C10)

### C1: Nationality Eligibility (Zimbabwe Accepted)

**Pass if** official page states one of:
- "International applicants are eligible"
- "All nationalities" or lists Zimbabwe explicitly
- "Open to applicants from any country"

**Fail if**:
- Only regional lists that do not explicitly include Zimbabwe or "international"
- Limited to specific countries that exclude Zimbabwe

**Required proof**: Official eligibility URL with exact quote

---

### C2: Degree Level (Undergraduate/Bachelor)

**Pass if** official text says:
- "Undergraduate" or "bachelor" or "bachelor's degree"
- Equivalent phrasing like "first-cycle" with explicit bachelor context

**Fail if**:
- Only says "graduate," "postgraduate," or "master's/PhD"
- Ambiguous without explicit undergraduate mention

**Required proof**: Official program/eligibility URL with exact quote

---

### C3: Tuition Coverage

**Pass if** official benefits explicitly state:
- "Full tuition" or "tuition waiver" or "tuition fees covered"
- "100% tuition" or "full coverage of tuition"

**Fail if**:
- Partial tuition or tuition implied but not explicit
- "May cover tuition" or "tuition assistance"

**Required proof**: Official benefits/funding URL with exact quote

---

### C4: Accommodation Coverage

**Pass if** official benefits explicitly state:
- "Accommodation" or "housing" or "residence"
- "Housing allowance" or "room and board"
- "On-campus housing provided"

**Fail if**:
- Housing implied but not explicit
- "Assistance with housing" without guarantee

**Required proof**: Official benefits/funding URL with exact quote

---

### C5: Stipend/Living Allowance

**Pass if** official benefits explicitly state:
- "Stipend" or "living allowance" or "maintenance allowance"
- "Monthly allowance" or "personal expenses allowance"
- Specific monetary amount for living costs

**Fail if**:
- Only tuition and housing without living costs
- "May provide stipend" without guarantee

**Required proof**: Official benefits/funding URL with exact quote

---

### C6: STEM/EE Field Allowed

**Pass if** official scope clearly includes STEM and either:
- Explicitly lists "Electrical Engineering" or "Electrical and Electronic Engineering"
- Provides a majors list that includes EE or equivalent
- States "all STEM fields" or "engineering" with EE not excluded

**Near-miss if**:
- Only says "STEM" but no majors list and no EE mention
- Says "engineering" but EE not explicitly listed

**Fail if**:
- Limited to specific non-EE fields
- STEM excluded or EE explicitly excluded

**Required proof**: Official fields/majors URL with exact quote

---

### C7: Deadline (After 2026-01-15)

**Pass if**:
- The scholarship/program clearly applies to 2026 intake AND
- An official page shows a specific deadline date strictly after 2026-01-15

**Fail if**:
- Only "Spring 2026" / "for 2026 entry" without actual date
- Deadline is on or before 2026-01-15
- No specific date provided

**Required proof**: Official deadline URL with exact date

---

### C8: SAT Not Required

**Pass if** official admissions/scholarship requirements explicitly state:
- "SAT not required" or "SAT/ACT not required"
- "We do not require SAT/ACT"
- "Standardized tests not required"
- "Test-optional" or "test-free"

**Fail if**:
- SAT appears as a standard requirement
- SAT "recommended" without clear waiver
- No mention of SAT policy (ambiguous)

**Required proof**: Official testing policy URL with exact quote

---

### C9: IELTS/TOEFL Not Required or Waiver Route

**Pass if either**:
1. Official page explicitly says "IELTS/TOEFL not required"
2. Official page provides a waiver route that Zimbabwe applicant can meet:
   - Medium of Instruction (MOI) letter accepted
   - Prior education in English-medium school accepted
   - A-level English qualification accepted
   - Specific curriculum exemption (e.g., Cambridge A-levels)

**Fail if**:
- IELTS/TOEFL stated as required with no clear waiver route
- Waiver only for native English-speaking countries (Zimbabwe typically not listed)

**Required proof**: Official English policy URL with exact quote about requirement or waiver

---

### C10: Not Embassy-Administered/Funded

**Pass if**:
- Official page indicates university/institution-administered
- Application is via university portal or scholarship foundation portal
- No embassy involvement in administration or funding

**Fail if**:
- Administered by an embassy or foreign mission
- Application routed through an embassy
- Funded by embassy/foreign mission (government ministry scholarships are OK if not embassy-run)

**Required proof**: Official application process URL showing who administers/where to apply

---

## Evidence Collection Requirements

For each criterion, capture:

| Field | Description |
|-------|-------------|
| Official URL | Direct link to official source |
| Page Title | Title of the web page |
| Exact Quote | 1-3 sentences copy-pasted from source |
| Date Accessed | UTC timestamp (YYYY-MM-DD HH:MM UTC) |
| Pass/Fail | Binary outcome |

---

## Outcome Classification

### Shortlist
- **All C1-C10 pass** with official proof for each
- Included in final shortlist table

### Near Miss
- **Exactly one criterion fails** (or exactly one missing proof)
- Record which criterion failed
- Record official quote that caused failure
- Record what would need to change to pass

### Rejected
- **Two or more criteria fail** or multiple missing proofs
- Log briefly in rejected log (not detailed)

---

## Quality Pass (Consistency Checks)

For every shortlisted item, verify:

1. **Deadline stability**: Date appears on stable official page (not news post that changes yearly)
2. **Benefits completeness**: Benefits page explicitly includes tuition + accommodation + stipend
3. **Testing clarity**: No hidden "standardized tests required" elsewhere in admissions pages
4. **Application route**: Direct to institution portal, not embassy-linked

---

## Research Workflow

```
Lead Generation (directories)
         │
         ▼
   Candidate Longlist
         │
         ▼
  Find Official Pages
         │
         ▼
Extract Proof Links + Quotes
         │
         ▼
  Criterion Scoring (C1-C10)
         │
         ├── All Pass ──────► Shortlist Table
         │
         ├── Fail Exactly 1 ─► Near Misses Table
         │
         └── Fail 2+ ────────► Rejected Log
         │
         ▼
   Quality Pass (cross-check)
         │
         ▼
    Final Publish
```

---

## Search Strategy

For each lead, use targeted queries to surface official pages:

```
[scholarship name] site:[university-domain] undergraduate
site:[university-domain] scholarship benefits stipend accommodation
site:[university-domain] SAT not required OR standardized tests not required
site:[university-domain] IELTS not required OR English waiver OR Medium of Instruction
site:[university-domain] deadline 2026
```

---

## Known Limitations

1. **Restrictive criteria**: Full ride + stipend + undergrad + Zimbabwe + no SAT + no IELTS (or waiver) + deadline after 2026-01-15 is extremely restrictive
2. **Small/empty shortlist**: Expected outcome given strict requirements
3. **Mitigation**: Near-misses table maintained at high quality for potential criterion relaxation

---

*Document version: 1.0 | Created: 2025-12-26*
