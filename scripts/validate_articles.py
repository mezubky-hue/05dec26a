#!/usr/bin/env python3
"""Validate article-project structure and idea-batch consistency."""

from __future__ import annotations

import math
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
ARTICLES = ROOT / "articles"
REQUIRED_FILES = (
    "00-project.md",
    "01-premise.md",
    "02-idea-bank.md",
    "03-decision-log.md",
    "04-sources.md",
    "05-outline.md",
    "06-manuscript.md",
    "07-submission-checklist.md",
)
PROJECT_DIR = re.compile(r"(?P<date>\d{8})-(?P<time>\d{6})-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)\Z")
BATCH_FILE = re.compile(r"batch-(\d{2})\.md\Z")
IDEA_ID = re.compile(r"B(?P<batch>\d{2})-I(?P<idea>\d{2})\Z")
IDEA_STATUSES = {"🟡 DIPERTIMBANGKAN", "❌ DITOLAK", "✅ TERPILIH"}
BATCH_STATUSES = {"MENUNGGU PILIHAN", "SELESAI — IDE DIPILIH", "DITOLAK — BATCH BARU DIMINTA"}
SCORE_COLUMNS = (
    ("Relevansi /20", 20.0),
    ("Fokus /15", 15.0),
    ("Kontribusi /20", 20.0),
    ("Kelayakan /20", 20.0),
    ("Data /15", 15.0),
    ("Etik /10", 10.0),
)


class Validator:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.idea_ids: set[str] = set()
        self.merges: list[tuple[Path, int, str]] = []

    def error(self, path: Path, line: int | None, message: str) -> None:
        try:
            display_path = path.relative_to(ROOT).as_posix()
        except ValueError:
            display_path = str(path)
        location = f"{display_path}:{line}" if line else display_path
        self.errors.append(f"{location}: {message}")

    @staticmethod
    def cells(line: str) -> list[str]:
        return [cell.strip() for cell in line.strip().strip("|").split("|")]

    @staticmethod
    def numeric(value: str) -> float | None:
        try:
            return float(value.strip())
        except ValueError:
            return None

    def validate_project_name(self, project: Path) -> None:
        match = PROJECT_DIR.fullmatch(project.name)
        if not match:
            self.error(project, None, "nama folder harus YYYYMMDD-HHmmss-draft atau YYYYMMDD-HHmmss-judul-slug")
            return
        try:
            datetime.strptime(match.group("date") + match.group("time"), "%Y%m%d%H%M%S")
        except ValueError:
            self.error(project, None, "prefix tanggal/waktu folder bukan tanggal UTC yang valid")

    def validate_batch(self, path: Path, batch_number: int) -> tuple[list[tuple[str, str]], str | None]:
        lines = path.read_text(encoding="utf-8").splitlines()
        status_match = next((re.fullmatch(r"- \*\*Status batch:\*\* `([^`]+)`", line.strip()) for line in lines if "**Status batch:**" in line), None)
        batch_status = status_match.group(1) if status_match else None
        if batch_status not in BATCH_STATUSES:
            self.error(path, None, f"status batch tidak valid atau tidak ditemukan: {batch_status!r}")

        header_index = next(
            (i for i, line in enumerate(lines) if line.lstrip().startswith("|") and "| ID |" in line and "| Status |" in line),
            None,
        )
        if header_index is None:
            self.error(path, None, "tabel ide harus memiliki kolom ID dan Status")
            return [], batch_status
        header = self.cells(lines[header_index])
        required = ["ID", *(name for name, _ in SCORE_COLUMNS), "Total /100", "Status"]
        if any(column not in header for column in required):
            self.error(path, header_index + 1, "kolom ID, skor, Total /100, atau Status tidak sesuai template")
            return [], batch_status
        positions = {name: header.index(name) for name in required}
        parsed_ideas: list[tuple[str, str]] = []

        for row_index in range(header_index + 1, len(lines)):
            line = lines[row_index]
            if not line.lstrip().startswith("|"):
                if parsed_ideas:
                    break
                continue
            values = self.cells(line)
            if not values or all(re.fullmatch(r":?-+:?", value or "-") for value in values):
                continue
            if len(values) < len(header):
                self.error(path, row_index + 1, "baris tabel tidak memiliki semua kolom")
                continue

            idea_id = values[positions["ID"]].strip(" `")
            match = IDEA_ID.fullmatch(idea_id)
            if not match:
                self.error(path, row_index + 1, f"format ID tidak valid: {idea_id!r}; gunakan BNN-INN")
                continue
            if int(match.group("batch")) != batch_number:
                self.error(path, row_index + 1, f"ID {idea_id} tidak cocok dengan batch {batch_number:02d}")
            if idea_id in self.idea_ids:
                self.error(path, row_index + 1, f"ID ide duplikat: {idea_id}")
            self.idea_ids.add(idea_id)

            status = values[positions["Status"]].strip().strip("`")
            merged = re.fullmatch(r"🔁 DIGABUNG\s*→\s*`?(B\d{2}-I\d{2})`?", status)
            if status not in IDEA_STATUSES and not merged:
                self.error(path, row_index + 1, f"status ide tidak valid atau tidak eksplisit: {status!r}")
            if merged:
                self.merges.append((path, row_index + 1, merged.group(1)))
            parsed_ideas.append((idea_id, status))

            weighted_scores: list[float] = []
            scores_valid = True
            for name, maximum in SCORE_COLUMNS:
                score = self.numeric(values[positions[name]])
                if score is None or not math.isfinite(score) or score < 0 or score > maximum:
                    self.error(path, row_index + 1, f"{name} harus berupa angka antara 0 dan {maximum:g}")
                    scores_valid = False
                    continue
                weighted_scores.append(score)
            total = self.numeric(values[positions["Total /100"]])
            if total is None or not math.isfinite(total) or total < 0 or total > 100:
                self.error(path, row_index + 1, "Total /100 harus berupa angka antara 0 dan 100")
            elif scores_valid and len(weighted_scores) == len(SCORE_COLUMNS) and abs(sum(weighted_scores) - total) > 0.11:
                self.error(path, row_index + 1, f"total {total:g} tidak cocok dengan jumlah skor berbobot {sum(weighted_scores):g}")

        count = len(parsed_ideas)
        if batch_number == 1 and count < 24:
            self.error(path, None, f"batch pertama wajib memuat sedikitnya 24 ide; ditemukan {count}")
        if batch_number > 1 and not 5 <= count <= 12:
            self.error(path, None, f"batch lanjutan wajib memuat 5–12 ide; ditemukan {count}")
        selected = sum(status == "✅ TERPILIH" for _, status in parsed_ideas)
        rejected = sum(status == "❌ DITOLAK" for _, status in parsed_ideas)
        if batch_status == "MENUNGGU PILIHAN" and selected:
            self.error(path, None, "batch menunggu pilihan tidak boleh memiliki ide berstatus ✅ TERPILIH")
        elif batch_status == "SELESAI — IDE DIPILIH" and selected != 1:
            self.error(path, None, "batch selesai harus memiliki tepat satu ide berstatus ✅ TERPILIH")
        elif batch_status == "DITOLAK — BATCH BARU DIMINTA" and rejected != count:
            self.error(path, None, "semua ide dalam batch yang ditolak harus berstatus ❌ DITOLAK")
        if not parsed_ideas:
            self.error(path, None, "tabel tidak berisi ide")
        return parsed_ideas, batch_status

    def validate_index(self, project: Path, batch_numbers: list[int]) -> None:
        index_path = project / "02-idea-bank.md"
        text = index_path.read_text(encoding="utf-8")
        indexed: set[int] = set()
        for line_number, line in enumerate(text.splitlines(), start=1):
            match = re.search(r"`idea-batches/batch-(\d{2})\.md`", line)
            if not match:
                continue
            number = int(match.group(1))
            if number in indexed:
                self.error(index_path, line_number, f"batch {number:02d} tercantum lebih dari sekali")
            indexed.add(number)
        for number in batch_numbers:
            if number not in indexed:
                self.error(index_path, None, f"batch-{number:02d}.md tidak tercantum di indeks")
        for number in indexed - set(batch_numbers):
            self.error(index_path, None, f"indeks merujuk batch-{number:02d}.md yang tidak ada")

    def validate_links(self, project: Path) -> None:
        pattern = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
        for markdown in project.rglob("*.md"):
            for line_number, line in enumerate(markdown.read_text(encoding="utf-8").splitlines(), start=1):
                for match in pattern.finditer(line):
                    destination = match.group(1).strip().strip("<>").split()[0]
                    parsed = urlparse(destination)
                    if parsed.scheme or destination.startswith("//") or not parsed.path:
                        continue
                    target = (markdown.parent / unquote(parsed.path)).resolve()
                    if not target.exists():
                        self.error(markdown, line_number, f"tautan lokal tidak ditemukan: {destination}")

    def validate_project(self, project: Path) -> None:
        self.validate_project_name(project)
        for filename in REQUIRED_FILES:
            if not (project / filename).is_file():
                self.error(project, None, f"berkas wajib tidak ditemukan: {filename}")
        batch_dir = project / "idea-batches"
        if not batch_dir.is_dir():
            self.error(project, None, "direktori idea-batches/ tidak ditemukan")
            return

        batches: dict[int, Path] = {}
        for path in sorted(batch_dir.glob("*.md")):
            if path.name == "README.md":
                continue
            match = BATCH_FILE.fullmatch(path.name)
            if not match:
                self.error(path, None, "nama file batch harus batch-NN.md")
                continue
            number = int(match.group(1))
            if number in batches:
                self.error(path, None, f"nomor batch duplikat: {number:02d}")
            batches[number] = path
        if not batches:
            self.error(batch_dir, None, "tidak ada file batch ide")
            return
        if sorted(batches) != list(range(1, max(batches) + 1)):
            self.error(batch_dir, None, "nomor batch harus berurutan mulai dari 01")
        if (project / "02-idea-bank.md").is_file():
            self.validate_index(project, sorted(batches))

        project_ideas: dict[str, str] = {}
        for number, path in sorted(batches.items()):
            ideas, _ = self.validate_batch(path, number)
            project_ideas.update(ideas)
        selected_count = sum(status == "✅ TERPILIH" for status in project_ideas.values())
        if selected_count > 1:
            self.error(project, None, "maksimal satu ide dapat berstatus ✅ TERPILIH per proyek")
        for path, line, target in self.merges:
            if target not in project_ideas:
                self.error(path, line, f"ID tujuan penggabungan tidak ditemukan: {target}")
        self.merges.clear()
        self.idea_ids.clear()
        self.validate_links(project)

    def run(self) -> int:
        if not ARTICLES.is_dir():
            print("ERROR: articles/ tidak ditemukan", file=sys.stderr)
            return 1
        projects = sorted(path for path in ARTICLES.iterdir() if path.is_dir())
        for project in projects:
            self.validate_project(project)
        if self.errors:
            print("Validasi artikel gagal:")
            for error in self.errors:
                print(f"- {error}")
            return 1
        print(f"Validasi artikel berhasil ({len(projects)} proyek).")
        return 0


if __name__ == "__main__":
    raise SystemExit(Validator().run())
