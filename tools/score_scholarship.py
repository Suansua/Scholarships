#!/usr/bin/env python3
"""
Scholarship Scoring Tool

Provides interactive scoring of scholarships against C1-C10 criteria.
Outputs structured data for the DATA-TEMPLATE.csv.
"""

import json
import sys
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple

CRITERIA = {
    "C1": {
        "name": "Nationality Eligibility",
        "question": "Does the official page state international/all nationalities/Zimbabwe accepted?",
        "pass_keywords": [
            "international",
            "all nationalities",
            "zimbabwe",
            "any country",
            "worldwide",
        ],
        "fail_keywords": ["only", "limited to", "restricted"],
    },
    "C2": {
        "name": "Degree Level",
        "question": "Does the official page explicitly say undergraduate/bachelor?",
        "pass_keywords": [
            "undergraduate",
            "bachelor",
            "bachelors",
            "first-cycle",
            "4-year degree",
        ],
        "fail_keywords": ["graduate", "postgraduate", "masters", "phd", "doctoral"],
    },
    "C3": {
        "name": "Tuition Coverage",
        "question": "Does the benefits page explicitly state full tuition covered?",
        "pass_keywords": [
            "full tuition",
            "tuition waiver",
            "tuition covered",
            "100% tuition",
            "tuition fees paid",
        ],
        "fail_keywords": ["partial", "tuition assistance", "may cover"],
    },
    "C4": {
        "name": "Accommodation Coverage",
        "question": "Does the benefits page explicitly state accommodation/housing covered?",
        "pass_keywords": [
            "accommodation",
            "housing",
            "residence",
            "room and board",
            "housing allowance",
        ],
        "fail_keywords": [],
    },
    "C5": {
        "name": "Stipend/Living Allowance",
        "question": "Does the benefits page explicitly state stipend/living allowance?",
        "pass_keywords": [
            "stipend",
            "living allowance",
            "maintenance",
            "monthly allowance",
            "personal expenses",
        ],
        "fail_keywords": [],
    },
    "C6": {
        "name": "STEM/EE Allowed",
        "question": "Does the official scope include STEM and explicitly allow Electrical Engineering?",
        "pass_keywords": [
            "electrical engineering",
            "electrical and electronic",
            "all engineering",
            "all stem",
            "engineering",
        ],
        "fail_keywords": ["excludes engineering", "humanities only", "arts only"],
    },
    "C7": {
        "name": "Deadline After 2026-01-15",
        "question": "Does the official page show a specific deadline date after 2026-01-15?",
        "pass_keywords": [],
        "fail_keywords": [],
    },
    "C8": {
        "name": "SAT Not Required",
        "question": "Does the official page explicitly state SAT/ACT not required?",
        "pass_keywords": [
            "sat not required",
            "act not required",
            "standardized tests not required",
            "test optional",
            "test free",
            "we do not require sat",
        ],
        "fail_keywords": ["sat required", "act required", "must submit sat"],
    },
    "C9": {
        "name": "IELTS/TOEFL Not Required or Waiver",
        "question": "Does the official page state IELTS/TOEFL not required OR provide waiver route?",
        "pass_keywords": [
            "ielts not required",
            "toefl not required",
            "english waiver",
            "medium of instruction",
            "moi letter",
            "a-level english",
            "english-medium",
        ],
        "fail_keywords": [],
    },
    "C10": {
        "name": "Not Embassy Administered",
        "question": "Is application via university/institution portal (not embassy)?",
        "pass_keywords": ["apply online", "university portal", "application portal"],
        "fail_keywords": ["embassy", "consulate", "foreign mission"],
    },
}


def get_current_utc() -> str:
    """Get current UTC timestamp."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def analyze_text(text: str, criterion: Dict) -> Tuple[Optional[bool], List[str]]:
    """Analyze text for pass/fail keywords."""
    text_lower = text.lower()
    found_pass = []
    found_fail = []

    for kw in criterion.get("pass_keywords", []):
        if kw.lower() in text_lower:
            found_pass.append(kw)

    for kw in criterion.get("fail_keywords", []):
        if kw.lower() in text_lower:
            found_fail.append(kw)

    if found_fail:
        return False, found_fail
    elif found_pass:
        return True, found_pass
    else:
        return None, []


def score_single_criterion(code: str) -> Dict:
    """Interactive scoring for a single criterion."""
    crit = CRITERIA[code]
    print(f"\n{'='*60}")
    print(f"{code}: {crit['name']}")
    print(f"{'='*60}")
    print(f"Question: {crit['question']}")
    print()

    # Get URL
    url = input("Official URL: ").strip()
    if not url:
        return {"pass": None, "reason": "No URL provided"}

    # Get page title
    page_title = input("Page title: ").strip()

    # Get quote
    print("Paste the relevant quote (1-3 sentences). End with empty line:")
    lines = []
    while True:
        line = input()
        if not line:
            break
        lines.append(line)
    quote = " ".join(lines)

    # Analyze quote
    result, keywords = analyze_text(quote, crit)

    if result is True:
        print(f"\n[SUGGESTION] PASS - Found keywords: {keywords}")
    elif result is False:
        print(f"\n[SUGGESTION] FAIL - Found concerning keywords: {keywords}")
    else:
        print("\n[SUGGESTION] UNCLEAR - No definitive keywords found")

    # Get manual decision
    decision = input("Enter decision (pass/fail/skip): ").strip().lower()

    return {
        "url": url,
        "page_title": page_title,
        "quote": quote,
        "accessed_utc": get_current_utc(),
        "pass": decision == "pass",
        "suggested": result,
        "keywords_found": keywords,
    }


def score_scholarship() -> Dict:
    """Score a complete scholarship against all criteria."""
    print("\n" + "=" * 60)
    print("SCHOLARSHIP SCORING TOOL")
    print("=" * 60)

    # Get basic info
    name = input("Scholarship name: ").strip()
    university = input("University/Institution: ").strip()
    country = input("Country: ").strip()
    intake = input("Target intake (e.g., Fall 2026): ").strip()
    scope = input("Scope (program-wide/faculty-only/specific degree): ").strip()

    results = {
        "scholarship_name": name,
        "university_institution": university,
        "country": country,
        "target_intake": intake,
        "scope": scope,
        "criteria": {},
    }

    # Score each criterion
    for code in CRITERIA:
        print(f"\nScoring {code}...")
        results["criteria"][code] = score_single_criterion(code)

    # Calculate outcome
    passes = sum(
        1 for c in results["criteria"].values() if c.get("pass") is True
    )
    fails = sum(
        1 for c in results["criteria"].values() if c.get("pass") is False
    )
    skipped = sum(
        1 for c in results["criteria"].values() if c.get("pass") is None
    )

    if fails == 0 and skipped == 0:
        results["outcome"] = "Shortlist"
    elif fails == 1:
        results["outcome"] = "Near miss"
        failed = [
            code for code, c in results["criteria"].items() if c.get("pass") is False
        ]
        results["failed_criteria"] = failed[0] if failed else "unknown"
    else:
        results["outcome"] = "Rejected"
        failed = [
            code for code, c in results["criteria"].items() if c.get("pass") is False
        ]
        results["failed_criteria"] = ", ".join(failed)

    return results


def output_csv_row(results: Dict) -> str:
    """Convert results to CSV row format."""
    fields = [
        results.get("scholarship_name", ""),
        results.get("university_institution", ""),
        results.get("country", ""),
        results.get("target_intake", ""),
        results.get("scope", ""),
    ]

    # URLs
    for code in ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10"]:
        crit = results.get("criteria", {}).get(code, {})
        fields.append(crit.get("url", ""))

    # Quotes, titles, dates
    for code in ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10"]:
        crit = results.get("criteria", {}).get(code, {})
        fields.append(crit.get("quote", "").replace('"', '""'))
        fields.append(crit.get("page_title", ""))
        fields.append(crit.get("accessed_utc", ""))

    # Pass/fail flags
    for code in ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10"]:
        crit = results.get("criteria", {}).get(code, {})
        if crit.get("pass") is True:
            fields.append("pass")
        elif crit.get("pass") is False:
            fields.append("fail")
        else:
            fields.append("")

    # Outcome
    fields.append(results.get("outcome", ""))
    fields.append(results.get("failed_criteria", ""))
    fields.append("")  # notes

    return ",".join(f'"{f}"' for f in fields)


def main():
    """CLI entry point."""
    print("Scholarship Scoring Tool")
    print("========================")
    print()
    print("This tool helps you score scholarships against C1-C10 criteria.")
    print("You will need official URLs and quotes for each criterion.")
    print()

    try:
        results = score_scholarship()

        print("\n" + "=" * 60)
        print("RESULTS SUMMARY")
        print("=" * 60)
        print(f"Scholarship: {results['scholarship_name']}")
        print(f"University: {results['university_institution']}")
        print(f"Country: {results['country']}")
        print(f"Outcome: {results['outcome']}")
        if results.get("failed_criteria"):
            print(f"Failed criteria: {results['failed_criteria']}")

        # Output JSON
        print("\n--- JSON Output ---")
        print(json.dumps(results, indent=2))

        # Output CSV row
        print("\n--- CSV Row ---")
        print(output_csv_row(results))

    except KeyboardInterrupt:
        print("\n\nScoring cancelled.")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
