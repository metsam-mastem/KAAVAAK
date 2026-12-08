"""Structural validation for the KAAVAAK source and standards registers."""
from __future__ import annotations

import csv
import sys
from pathlib import Path
from urllib.parse import urlsplit


def validate_csv(
    path: str | Path,
    expected_headers: list[str],
    primary_key: str,
    url_columns: list[str] | None = None,
    required_columns: list[str] | None = None,
) -> list[str]:
    """Validate a catalogue CSV's schema, stable IDs, required values and URL syntax."""
    file_path = Path(path)
    errors: list[str] = []
    url_columns = url_columns or []
    required_columns = required_columns or []

    try:
        handle = file_path.open("r", encoding="utf-8-sig", newline="")
    except OSError as exc:
        return [f"{file_path}: cannot read file: {exc}"]

    with handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != expected_headers:
            return [
                f"{file_path}: header mismatch; expected {expected_headers!r}, got {reader.fieldnames!r}"
            ]

        seen: set[str] = set()
        for line_number, row in enumerate(reader, start=2):
            extra = row.get(None)
            if extra:
                errors.append(f"{file_path}:{line_number}: unexpected extra column(s): {extra!r}")

            key = (row.get(primary_key) or "").strip()
            if not key:
                errors.append(f"{file_path}:{line_number}: {primary_key} is required")
            elif key in seen:
                errors.append(f"{file_path}:{line_number}: duplicate {primary_key}: {key}")
            else:
                seen.add(key)

            for column in required_columns:
                if not (row.get(column) or "").strip():
                    errors.append(f"{file_path}:{line_number}: {column} is required")

            for column in url_columns:
                value = (row.get(column) or "").strip()
                if not value:
                    continue
                parsed = urlsplit(value)
                if parsed.scheme != "https" or not parsed.netloc:
                    errors.append(
                        f"{file_path}:{line_number}: {column} must be an absolute HTTPS URL"
                    )

    return errors


def validate_catalogue(root: str | Path) -> list[str]:
    root_path = Path(root)
    catalogue = root_path / "CATALOGUE"
    specs = [
        (
            "SOURCE_REGISTER.csv",
            ["source_id", "publisher", "collection_or_document", "scope", "format_or_access", "official_url", "status", "rights_note"],
            "source_id",
            ["official_url"],
            ["publisher", "collection_or_document", "scope", "format_or_access", "official_url", "status", "rights_note"],
        ),
        (
            "SOURCE_DISCOVERY_QUEUE.csv",
            ["candidate_id", "discovered_at", "discovered_by", "publisher", "title", "source_type", "domain", "platform_applicability", "jurisdiction", "official_url", "source_status", "rights_status", "revision", "review_owner", "next_action", "notes"],
            "candidate_id",
            ["official_url"],
            [],
        ),
        (
            "STANDARDS_REGISTER.csv",
            ["standard_id", "issuer_or_authority", "designation_or_family", "domain", "applicability", "access_status", "verification_note"],
            "standard_id",
            [],
            ["issuer_or_authority", "designation_or_family", "domain", "applicability", "access_status", "verification_note"],
        ),
    ]

    errors: list[str] = []
    for filename, headers, key, urls, required in specs:
        errors.extend(validate_csv(catalogue / filename, headers, key, urls, required))
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = validate_catalogue(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("KAAVAAK catalogue structure: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
