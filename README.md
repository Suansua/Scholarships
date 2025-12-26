# Scholarship Research Project: UAE & Asia (2026 Intake)

## Purpose

This repository contains a strict, auditable scholarship shortlist for undergraduate students from Zimbabwe seeking fully-funded scholarships in UAE and Asia for the 2026 intake.

## Target Applicant Profile

- **Nationality**: Zimbabwe
- **Education Level**: Undergraduate/Bachelor's degree
- **Field of Study**: STEM (specifically Electrical Engineering)
- **Qualifications**: ZIMSEC O-level + Cambridge A-level
- **Target Intake**: 2026

## Criteria Summary (Courtroom Standard)

All scholarships must pass **ALL** of the following criteria to be shortlisted:

| Code | Criterion | Requirement |
|------|-----------|-------------|
| C1 | Nationality | Zimbabwe/International explicitly accepted |
| C2 | Degree Level | Undergraduate/Bachelor explicitly stated |
| C3 | Tuition | Full tuition coverage explicitly stated |
| C4 | Accommodation | Housing/residence explicitly covered |
| C5 | Stipend | Living allowance/stipend explicitly stated |
| C6 | STEM/EE | Electrical Engineering explicitly allowed |
| C7 | Deadline | After 2026-01-15 with specific date |
| C8 | SAT | Not required (explicit statement) |
| C9 | IELTS/TOEFL | Not required OR explicit waiver route |
| C10 | Admin | Not embassy-run/funded |

## Repository Structure

```
Scholarships/
├── README.md                           # This file
├── docs/
│   ├── filtering-criteria.md           # Detailed filtering logic
│   ├── research-workflow.md            # Step-by-step research process
│   └── search-strategy.md              # Search queries and sources
├── templates/
│   ├── data-capture-template.csv       # Main auditable template
│   ├── evidence-snippets-template.md   # Quote collection template
│   └── application-checklist-template.md # Per-scholarship checklist
├── data/
│   ├── leads/
│   │   ├── uae-leads.md                # UAE scholarship leads
│   │   └── asia-leads.md               # Asia scholarship leads
│   ├── longlist.csv                    # Initial candidate list
│   ├── shortlist.csv                   # Final approved scholarships
│   └── near-misses.csv                 # Scholarships failing 1 criterion
├── output/
│   ├── final-shortlist.md              # Formatted shortlist table
│   ├── near-misses-report.md           # Near misses with explanations
│   └── application-checklists/         # Per-scholarship checklists
└── audit/
    └── evidence-log.md                 # All evidence snippets with dates
```

## Regions Covered

### UAE (United Arab Emirates)
- Universities and government scholarship programs
- Focus on fully-funded international student programs

### Asia
- China, Japan, South Korea, Singapore, Malaysia, Taiwan, Hong Kong
- Government and university-level scholarship programs
- Focus on STEM/Engineering programs

## Usage

1. Start with lead generation files in `data/leads/`
2. Use `templates/data-capture-template.csv` for systematic evaluation
3. Apply filtering criteria from `docs/filtering-criteria.md`
4. Record all evidence in `audit/evidence-log.md`
5. Generate final outputs in `output/`

## Important Notes

- All proof must come from official university/scholarship websites
- No ambiguity allowed - if criteria cannot be verified, scholarship is rejected
- Near-misses (failing exactly 1 criterion) are tracked separately
- All evidence includes exact quotes, page titles, and access dates (UTC)

## License

This research is for educational purposes.
