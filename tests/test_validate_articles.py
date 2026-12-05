import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import validate_articles


class ValidateArticlesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.articles = self.root / "articles"
        self.project = self.articles / "20261205-092402-draft"
        self.batch = self.project / "idea-batches" / "batch-01.md"
        self.project.mkdir(parents=True)
        (self.project / "idea-batches").mkdir(exist_ok=True)

        for filename in validate_articles.REQUIRED_FILES:
            (self.project / filename).write_text("placeholder\n", encoding="utf-8")
        (self.project / "02-idea-bank.md").write_text(
            "`idea-batches/batch-01.md`\n", encoding="utf-8"
        )
        self.write_batch()

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def write_batch(self, score: str = "16 | 12 | 16 | 16 | 12 | 8", status: str = "🟡 DIPERTIMBANGKAN") -> None:
        rows = "\n".join(
            f"| B01-I{number:02d} | Idea {number} | Contribution | {score} | 80 | `{status}` | Badge | Rationale |"
            for number in range(1, 25)
        )
        self.batch.write_text(
            "- **Status batch:** `MENUNGGU PILIHAN`\n\n"
            "| ID | Ide/pertanyaan kerja | Fokus/kontribusi yang diharapkan | Relevansi /20 | Fokus /15 | Kontribusi /20 | Kelayakan /20 | Data /15 | Etik /10 | Total /100 | Status | Badge rekomendasi/validasi | Alasan, asumsi, risiko |\n"
            "|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|---|\n"
            f"{rows}\n",
            encoding="utf-8",
        )

    def run_validator(self) -> validate_articles.Validator:
        validator = validate_articles.Validator()
        with patch.object(validate_articles, "ROOT", self.root), patch.object(
            validate_articles, "ARTICLES", self.articles
        ):
            validator.run()
        return validator

    def test_accepts_valid_project_and_weighted_scores(self) -> None:
        validator = self.run_validator()
        self.assertEqual(validator.errors, [])

    def test_reports_score_outside_weighted_column_range(self) -> None:
        self.write_batch(score="21 | 12 | 16 | 16 | 12 | 8")
        validator = self.run_validator()
        self.assertTrue(any("Relevansi /20 harus berupa angka" in error for error in validator.errors))

    def test_reports_missing_required_file_without_crashing(self) -> None:
        (self.project / "02-idea-bank.md").unlink()
        validator = self.run_validator()
        self.assertTrue(any("berkas wajib tidak ditemukan: 02-idea-bank.md" in error for error in validator.errors))

    def test_reports_missing_local_link(self) -> None:
        (self.project / "01-premise.md").write_text("[Premise](missing.md)\n", encoding="utf-8")
        validator = self.run_validator()
        self.assertTrue(any("tautan lokal tidak ditemukan" in error for error in validator.errors))


if __name__ == "__main__":
    unittest.main()
