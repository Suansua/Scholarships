# Research Workflow: One-Time, Reproducible Process

## Overview

This document outlines the step-by-step research workflow for building the scholarship shortlist. The process is designed to be reproducible and auditable.

## Workflow Diagram

```
┌─────────────────────┐
│  Lead Generation    │
│  (Directories)      │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Candidate Longlist │
│  (High Recall)      │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Find Official      │
│  Pages              │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Extract Proof      │
│  Links & Quotes     │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Criterion Scoring  │
│  (Pass/Fail)        │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────────────────────────┐
│              Outcome Split              │
├─────────────┬─────────────┬─────────────┤
│ All Pass    │ Fail 1      │ Fail 2+     │
│     │       │     │       │     │       │
│     ▼       │     ▼       │     ▼       │
│ Shortlist   │ Near Miss   │ Rejected    │
└─────────────┴─────────────┴─────────────┘
          │
          ▼
┌─────────────────────┐
│  Quality Pass       │
│  (Cross-check)      │
└─────────┬───────────┘
          │
          ▼
┌─────────────────────┐
│  Final Publish      │
│  Tables + Checklist │
└─────────────────────┘
```

---

## Step 1: Lead Generation (Directories as Lead Sources)

### Purpose
Use reputable sources to discover scholarship candidates. These sources are for discovery only - all proof must come from official pages.

### UAE Lead Sources
1. **UAE University Scholarship Pages**
   - NYU Abu Dhabi: nyuad.nyu.edu/en/admissions/undergraduate-admissions/financing-your-education.html
   - American University of Sharjah: aus.edu/scholarships
   - University of Sharjah: sharjah.ac.ae/en/Admissions/scholarships
   - Khalifa University: ku.ac.ae/admissions/scholarships
   - UAE University: uaeu.ac.ae/en/admission/scholarships

2. **UAE Government Programs**
   - Ministry of Education UAE scholarship programs

### Asia Lead Sources
1. **China**
   - Chinese Government Scholarship (CSC): campuschina.org
   - Provincial government scholarships
   - University-specific scholarships (Tsinghua, Peking, Zhejiang, etc.)

2. **Japan**
   - MEXT Scholarship: studyinjapan.go.jp
   - JASSO scholarships
   - University scholarships (University of Tokyo, Kyoto University, etc.)

3. **South Korea**
   - Korean Government Scholarship Program (KGSP/GKS): studyinkorea.go.kr
   - University scholarships (KAIST, POSTECH, Seoul National University)

4. **Singapore**
   - NUS scholarships: nus.edu.sg/oam/scholarships
   - NTU scholarships: ntu.edu.sg/admissions/undergraduate/scholarships
   - Singapore Government scholarships

5. **Malaysia**
   - Malaysian Government scholarships
   - University scholarships (UM, USM, UTM)

6. **Taiwan**
   - Taiwan Scholarship: taiwanscholarship.moe.gov.tw
   - University scholarships

7. **Hong Kong**
   - HKU scholarships
   - HKUST scholarships
   - CUHK scholarships

### Lead Recording Format
For each lead discovered:
```
Source: [directory/database name]
Scholarship Name: [name as discovered]
University/Institution: [if applicable]
Country: [country]
Lead Source URL: [where discovered]
Date Discovered: [YYYY-MM-DD]
Initial Assessment: [looks promising/uncertain/likely fail]
Next Step: [find official eligibility page]
```

---

## Step 2: Longlist Creation (High Recall)

### Purpose
Create an initial list of all scholarships that MIGHT meet the criteria. Cast a wide net.

### Inclusion Criteria (Generous)
Include any scholarship that appears to be:
- Undergraduate/bachelor level scholarships for international students
- "Full funding" or "fully funded" language anywhere
- STEM-friendly or general (not humanities-only)
- 2026 intake likely or not specified (could be annual)

### Exclusion at Longlist Stage
Do NOT exclude yet based on:
- SAT requirements (need to verify on official pages)
- English testing requirements (need to verify waiver routes)
- Specific deadline (need to find official dates)

### DO Exclude at Longlist Stage
- Clearly postgraduate/master's/PhD only
- Clearly excludes African countries or Zimbabwe specifically
- Clearly only for specific countries (e.g., "EU citizens only")
- Clearly scholarship has ended or is one-time historical

### Longlist Entry Format
Add to `data/longlist.csv` with minimal information:
- Scholarship name
- Institution/Country
- Lead source
- Date added
- Initial notes
- Status: PENDING_VERIFICATION

---

## Step 3: Official Page Collection

### Purpose
For each longlist candidate, find and record all required official proof URLs.

### Required Official URLs (per candidate)
| URL Type | Purpose |
|----------|---------|
| Eligibility URL | Verify nationality (C1) |
| Degree Level URL | Verify undergraduate (C2) |
| Benefits URL | Verify tuition, accommodation, stipend (C3-C5) |
| Fields URL | Verify STEM/EE eligibility (C6) |
| Deadline URL | Verify date after 2026-01-15 (C7) |
| Testing URL | Verify SAT and IELTS/TOEFL policy (C8-C9) |
| Application URL | Verify not embassy-run (C10) |

### Search Strategy per Candidate
Use targeted queries:
```
[scholarship name] site:[university-domain] undergraduate
site:[university-domain] scholarship benefits stipend accommodation
site:[university-domain] SAT not required OR standardized tests not required
site:[university-domain] IELTS not required OR English waiver OR Medium of Instruction
site:[university-domain] deadline 2026
site:[university-domain] application portal international
```

### Handling Missing URLs
- If a required URL cannot be found after reasonable search (5+ targeted queries), mark as "MISSING_PROOF"
- Document search attempts in evidence log
- Move to REJECTED unless exactly one criterion is missing (then NEAR_MISS)

---

## Step 4: Evidence Extraction

### Purpose
Extract and record exact quotes from official pages for audit trail.

### Evidence Format (per criterion per scholarship)
```markdown
## [Scholarship Name] - [Criterion Code]

**URL:** [direct link]
**Page Title:** [exact page title]
**Accessed:** [YYYY-MM-DD HH:MM UTC]

**Quote:**
> "[Exact text from the page, 1-3 sentences, copy-pasted]"

**Assessment:** [PASS/FAIL/UNCLEAR]
**Notes:** [any clarification needed]
```

### Quote Selection Guidelines
- Copy exact text, including any typos or unusual formatting
- Include enough context to understand the meaning
- Do not paraphrase or summarize
- If multiple relevant quotes exist, include all
- Note if information is in a PDF vs HTML page

---

## Step 5: Criterion Scoring

### Purpose
Apply pass/fail determination to each criterion based on collected evidence.

### Scoring Process
1. Open evidence log for the scholarship
2. For each criterion C1-C10:
   - Review collected evidence
   - Apply pass/fail rules from `filtering-criteria.md`
   - Record determination with justification
3. Count total passes and fails

### Recording Scores
Update `data/longlist.csv` with:
- C1_PASS through C10_PASS columns (TRUE/FALSE/MISSING)
- TOTAL_PASS count
- TOTAL_FAIL count
- OUTCOME (SHORTLIST/NEAR_MISS/REJECTED)

---

## Step 6: Outcome Classification

### Shortlist (All Pass)
- All 10 criteria pass with verified evidence
- Move to `data/shortlist.csv`
- Generate application checklist

### Near Miss (Exactly 1 Fail)
- Exactly 9 passes, 1 fail
- Move to `data/near-misses.csv`
- Document which criterion failed and why
- Document what would need to change

### Rejected (2+ Fails or Missing Proof)
- 2 or more fails, OR
- Any criterion with MISSING_PROOF
- Document in evidence log with reasons
- Remove from active consideration

---

## Step 7: Quality Pass (Cross-Check)

### Purpose
Final verification before publishing shortlist.

### Checks for Each Shortlisted Scholarship

**Check 1: Deadline Stability**
- Confirm deadline appears on stable official page
- Not just a news post that may not update
- Verify it's for 2026 intake specifically

**Check 2: Benefits Completeness**
- Re-verify tuition + accommodation + stipend all explicit
- Check for any hidden costs or partial coverage language

**Check 3: Testing Language Consistency**
- Search other admissions pages for conflicting requirements
- Verify no "standardized tests required" elsewhere
- Verify English waiver applies to undergraduate

**Check 4: Application Route**
- Confirm direct institutional application
- Verify no embassy involvement in process
- Check if any intermediary is required

### Quality Pass Recording
For each shortlisted scholarship:
```
Quality Check Date: [YYYY-MM-DD]
Check 1 (Deadline): [PASS/FLAG: reason]
Check 2 (Benefits): [PASS/FLAG: reason]
Check 3 (Testing): [PASS/FLAG: reason]
Check 4 (Application): [PASS/FLAG: reason]
Overall Quality: [APPROVED/REQUIRES_REVIEW]
```

---

## Step 8: Final Publication

### Outputs to Generate

1. **Final Shortlist Table** (`output/final-shortlist.md`)
   - One row per approved scholarship
   - All proof links included
   - Ready for applicant use

2. **Near Misses Report** (`output/near-misses-report.md`)
   - Scholarships that almost qualified
   - Clear explanation of what failed
   - What would need to change

3. **Application Checklists** (`output/application-checklists/`)
   - One file per shortlisted scholarship
   - Step-by-step application guide
   - Document requirements
   - Timeline with internal deadlines

4. **Evidence Archive** (`audit/evidence-log.md`)
   - Complete record of all evidence collected
   - Timestamps for all access
   - Preserves audit trail

---

## Timeline Estimates

| Phase | Estimated Time |
|-------|----------------|
| Lead Generation | 2-3 hours |
| Longlist Creation | 1-2 hours |
| Official Page Collection | 4-6 hours |
| Evidence Extraction | 3-4 hours |
| Criterion Scoring | 2-3 hours |
| Quality Pass | 1-2 hours |
| Final Publication | 1-2 hours |
| **Total** | **14-22 hours** |

---

## Risk Mitigation

### Risk: Empty Shortlist
The criteria are extremely restrictive. Mitigation:
- Maintain high-quality near-misses table
- Identify which single criterion could be relaxed
- Common relaxation candidates: SAT or English testing

### Risk: Outdated Information
Scholarship details change annually. Mitigation:
- Record access dates for all evidence
- Note which pages are dated vs undated
- Flag scholarships with unclear 2026 applicability

### Risk: Missing Official Sources
Some scholarships may lack detailed official documentation. Mitigation:
- Document all search attempts
- Contact universities directly as last resort (and document response)
- Mark as MISSING_PROOF if cannot verify
