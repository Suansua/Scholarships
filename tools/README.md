# Scholarship Research Tools

This directory contains Python tools for scholarship research and validation.

## Tools

### validate_csv.py

Validates the DATA-TEMPLATE.csv against the required schema.

**Usage**:
```bash
python validate_csv.py ../DATA-TEMPLATE.csv
```

**Checks**:
- All required columns present
- Pass/fail columns contain valid values
- Outcome matches pass/fail counts
- URLs have valid format
- Dates have valid format

### score_scholarship.py

Interactive tool for scoring scholarships against C1-C10 criteria.

**Usage**:
```bash
python score_scholarship.py
```

**Features**:
- Guided prompts for each criterion
- Keyword analysis for pass/fail suggestions
- Outputs JSON and CSV row format
- Tracks access timestamps

## Requirements

- Python 3.8+
- No external dependencies (uses standard library only)

## Workflow

1. Use `score_scholarship.py` to interactively score new scholarships
2. Copy the CSV row output to `DATA-TEMPLATE.csv`
3. Run `validate_csv.py` to verify data integrity
4. Update `SHORTLIST-2026.md` or `NEAR-MISSES-2026.md` based on outcome

## Criteria Reference

| Code | Criterion |
|------|-----------|
| C1 | Nationality eligibility (Zimbabwe/International) |
| C2 | Degree level (Undergraduate/Bachelor) |
| C3 | Tuition coverage (Full) |
| C4 | Accommodation coverage |
| C5 | Stipend/Living allowance |
| C6 | STEM/EE allowed |
| C7 | Deadline after 2026-01-15 |
| C8 | SAT not required |
| C9 | IELTS/TOEFL not required or waiver |
| C10 | Not embassy-administered |
