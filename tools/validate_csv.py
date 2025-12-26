#!/usr/bin/env python3
"""
CSV Validation Tool for Scholarship Data Template

Validates that the DATA-TEMPLATE.csv follows the required schema
and all entries have proper proof documentation.
"""

import csv
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

# Required columns in the CSV
REQUIRED_COLUMNS = [
    # Identity fields
    "scholarship_name",
    "university_institution",
    "country",
    "target_intake",
    "scope",
    # Proof URLs
    "eligibility_url",
    "degree_level_url",
    "funding_benefits_url",
    "fields_majors_url",
    "deadline_url",
    "testing_policy_url",
    "application_process_url",
    # Evidence snippets (C1-C10)
    "c1_nationality_quote",
    "c1_nationality_page_title",
    "c1_nationality_accessed_utc",
    "c2_degree_quote",
    "c2_degree_page_title",
    "c2_degree_accessed_utc",
    "c3_tuition_quote",
    "c3_tuition_page_title",
    "c3_tuition_accessed_utc",
    "c4_accommodation_quote",
    "c4_accommodation_page_title",
    "c4_accommodation_accessed_utc",
    "c5_stipend_quote",
    "c5_stipend_page_title",
    "c5_stipend_accessed_utc",
    "c6_stem_ee_quote",
    "c6_stem_ee_page_title",
    "c6_stem_ee_accessed_utc",
    "c7_deadline_quote",
    "c7_deadline_page_title",
    "c7_deadline_accessed_utc",
    "c8_sat_quote",
    "c8_sat_page_title",
    "c8_sat_accessed_utc",
    "c9_english_quote",
    "c9_english_page_title",
    "c9_english_accessed_utc",
    "c10_admin_quote",
    "c10_admin_page_title",
    "c10_admin_accessed_utc",
    # Pass/fail flags
    "c1_nationality_pass",
    "c2_degree_pass",
    "c3_tuition_pass",
    "c4_accommodation_pass",
    "c5_stipend_pass",
    "c6_stem_ee_pass",
    "c7_deadline_pass",
    "c8_sat_pass",
    "c9_english_pass",
    "c10_not_embassy_pass",
    # Outcome
    "outcome",
    "failed_criteria",
    "notes",
]

PASS_FAIL_COLUMNS = [
    "c1_nationality_pass",
    "c2_degree_pass",
    "c3_tuition_pass",
    "c4_accommodation_pass",
    "c5_stipend_pass",
    "c6_stem_ee_pass",
    "c7_deadline_pass",
    "c8_sat_pass",
    "c9_english_pass",
    "c10_not_embassy_pass",
]

VALID_OUTCOMES = ["Shortlist", "Near miss", "Rejected", ""]


def validate_columns(headers: List[str]) -> Tuple[bool, List[str]]:
    """Check if all required columns are present."""
    errors = []
    for col in REQUIRED_COLUMNS:
        if col not in headers:
            errors.append(f"Missing required column: {col}")

    extra_cols = set(headers) - set(REQUIRED_COLUMNS)
    if extra_cols:
        errors.append(f"Extra columns found (warning): {extra_cols}")

    return len(errors) == 0 or all("warning" in e for e in errors), errors


def validate_pass_fail(row: Dict[str, str], row_num: int) -> List[str]:
    """Validate pass/fail columns contain valid values."""
    errors = []
    for col in PASS_FAIL_COLUMNS:
        value = row.get(col, "").strip().lower()
        if value and value not in ["pass", "fail", "true", "false", "yes", "no", "1", "0"]:
            errors.append(f"Row {row_num}: Invalid value in {col}: '{value}'")
    return errors


def validate_outcome(row: Dict[str, str], row_num: int) -> List[str]:
    """Validate outcome matches pass/fail results."""
    errors = []
    outcome = row.get("outcome", "").strip()

    if outcome and outcome not in VALID_OUTCOMES:
        errors.append(f"Row {row_num}: Invalid outcome: '{outcome}'")

    # Count failures
    fail_count = 0
    failed_criteria = []
    for col in PASS_FAIL_COLUMNS:
        value = row.get(col, "").strip().lower()
        if value in ["fail", "false", "no", "0"]:
            fail_count += 1
            failed_criteria.append(col.replace("_pass", ""))

    # Validate outcome matches fail count
    if outcome == "Shortlist" and fail_count > 0:
        errors.append(
            f"Row {row_num}: Outcome is 'Shortlist' but has {fail_count} failures"
        )
    elif outcome == "Near miss" and fail_count != 1:
        errors.append(
            f"Row {row_num}: Outcome is 'Near miss' but has {fail_count} failures (should be 1)"
        )
    elif outcome == "Rejected" and fail_count < 2:
        errors.append(
            f"Row {row_num}: Outcome is 'Rejected' but has {fail_count} failures (should be 2+)"
        )

    return errors


def validate_urls(row: Dict[str, str], row_num: int) -> List[str]:
    """Validate URLs are present for pass criteria."""
    errors = []
    url_columns = [
        "eligibility_url",
        "degree_level_url",
        "funding_benefits_url",
        "fields_majors_url",
        "deadline_url",
        "testing_policy_url",
        "application_process_url",
    ]

    for col in url_columns:
        url = row.get(col, "").strip()
        if url and not (url.startswith("http://") or url.startswith("https://")):
            errors.append(f"Row {row_num}: Invalid URL format in {col}: '{url}'")

    return errors


def validate_dates(row: Dict[str, str], row_num: int) -> List[str]:
    """Validate date formats in accessed_utc columns."""
    errors = []
    date_columns = [col for col in row.keys() if col.endswith("_accessed_utc")]

    for col in date_columns:
        date_str = row.get(col, "").strip()
        if date_str:
            try:
                # Try common formats
                parsed = False
                for fmt in ["%Y-%m-%d %H:%M UTC", "%Y-%m-%d", "%Y-%m-%dT%H:%M:%SZ"]:
                    try:
                        datetime.strptime(date_str, fmt)
                        parsed = True
                        break
                    except ValueError:
                        continue
                if not parsed:
                    errors.append(
                        f"Row {row_num}: Invalid date format in {col}: '{date_str}'"
                    )
            except ValueError as e:
                errors.append(f"Row {row_num}: Invalid date in {col}: {e}")

    return errors


def validate_csv(filepath: str) -> Tuple[bool, List[str]]:
    """Main validation function."""
    errors = []
    warnings = []

    path = Path(filepath)
    if not path.exists():
        return False, [f"File not found: {filepath}"]

    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        # Validate columns
        headers = reader.fieldnames or []
        col_valid, col_errors = validate_columns(headers)
        for e in col_errors:
            if "warning" in e.lower():
                warnings.append(e)
            else:
                errors.append(e)

        # Validate each row
        for row_num, row in enumerate(reader, start=2):
            errors.extend(validate_pass_fail(row, row_num))
            errors.extend(validate_outcome(row, row_num))
            errors.extend(validate_urls(row, row_num))
            errors.extend(validate_dates(row, row_num))

    # Report
    all_issues = errors + warnings
    is_valid = len(errors) == 0

    return is_valid, all_issues


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        filepath = "../DATA-TEMPLATE.csv"
    else:
        filepath = sys.argv[1]

    print(f"Validating: {filepath}")
    print("-" * 50)

    is_valid, issues = validate_csv(filepath)

    if issues:
        for issue in issues:
            print(f"  {'ERROR' if 'warning' not in issue.lower() else 'WARN'}: {issue}")
    else:
        print("  No issues found.")

    print("-" * 50)
    if is_valid:
        print("RESULT: VALID")
        return 0
    else:
        print("RESULT: INVALID")
        return 1


if __name__ == "__main__":
    sys.exit(main())
