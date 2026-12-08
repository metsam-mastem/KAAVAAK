import tempfile
import unittest
from pathlib import Path

from scripts.validate_catalogue import validate_csv


class CatalogueValidationTests(unittest.TestCase):
    def _write(self, content: str) -> Path:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "catalogue.csv"
        path.write_text(content, encoding="utf-8", newline="")
        return path

    def test_valid_catalogue_csv_passes(self):
        path = self._write("source_id,publisher,official_url\nSRC-1,FAA,https://www.faa.gov/\n")
        self.assertEqual(validate_csv(path, ["source_id", "publisher", "official_url"], "source_id", ["official_url"]), [])

    def test_duplicate_stable_ids_are_rejected(self):
        path = self._write("source_id,publisher,official_url\nSRC-1,FAA,https://www.faa.gov/\nSRC-1,EASA,https://www.easa.europa.eu/\n")
        errors = validate_csv(path, ["source_id", "publisher", "official_url"], "source_id", ["official_url"])
        self.assertTrue(any("duplicate source_id" in item for item in errors))

    def test_non_https_or_malformed_urls_are_rejected(self):
        path = self._write("source_id,publisher,official_url\nSRC-1,FAA,http://example.com/\n")
        errors = validate_csv(path, ["source_id", "publisher", "official_url"], "source_id", ["official_url"])
        self.assertTrue(any("must be an absolute HTTPS URL" in item for item in errors))

    def test_extra_csv_columns_are_rejected(self):
        path = self._write("source_id,publisher,official_url\nSRC-1,FAA,https://www.faa.gov/,unexpected\n")
        errors = validate_csv(path, ["source_id", "publisher", "official_url"], "source_id", ["official_url"])
        self.assertTrue(any("unexpected extra column" in item for item in errors))

    def test_empty_discovery_queue_is_valid_when_header_is_present(self):
        path = self._write("candidate_id,discovered_at,official_url\n")
        self.assertEqual(validate_csv(path, ["candidate_id", "discovered_at", "official_url"], "candidate_id", ["official_url"]), [])


if __name__ == "__main__":
    unittest.main()
