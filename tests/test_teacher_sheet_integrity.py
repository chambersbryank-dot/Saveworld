#!/usr/bin/env python3
"""Tests for the teacher-sheet single-source rule and the scientific gate.

Run: python3 -m unittest tests/test_teacher_sheet_integrity.py
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from teacher_sheet_source import apply_tes_overlay  # noqa: E402


class OverlayCannotWin(unittest.TestCase):
    def test_stale_overlay_set_does_not_replace_corrected_source(self):
        source = {
            "title": "Coral Reef Watch",
            "answers_blocks": ["Classroom model assumption: daily HotSpot values; the constant-week model gives 9.0 °C-weeks."],
            "student_pages": ["A", "B"],
            "version": "2.2",
        }
        overlay = {
            "slug": "coral-reef-watch-satellite-heat-stress-lesson",
            "replace": [],
            "drop": [],
            "set": {
                "answers_blocks": ["using weekly values here gives the same idea in fewer steps"],
                "review": ["edition review row"],
            },
        }
        built, notes = apply_tes_overlay(source, overlay)
        self.assertEqual(built["answers_blocks"], source["answers_blocks"])
        self.assertNotIn("weekly values here gives the same idea", json.dumps(built))
        self.assertIn("answers_blocks", notes["ignored_overlay_keys"])
        self.assertEqual(built["review"], ["edition review row"])

    def test_overlay_may_fill_a_key_the_source_does_not_have(self):
        source = {"title": "Argo", "tasks": ["Task 1"]}
        overlay = {"replace": [], "drop": [], "set": {"student_pages": ["Student page A"]}}
        built, notes = apply_tes_overlay(source, overlay)
        self.assertEqual(built["student_pages"], ["Student page A"])
        self.assertIn("student_pages", notes["filled_from_overlay"])

    def test_pr966_coral_reef_watch_overlay_loses_to_source(self):
        """If the PR #966 commit is available, the real stale overlay must not win."""
        sha = subprocess.run(["git", "rev-parse", "--verify", "-q", "d2e81305f0^{commit}"],
                             cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if not sha:
            self.skipTest("PR #966 head d2e81305f0 not in this clone")
        en = json.loads(subprocess.run(["git", "show", "d2e81305f0:data/teacher-sheets/en/Coral_Reef_Watch.json"],
                                       cwd=ROOT, capture_output=True, text=True).stdout)
        ov = json.loads(subprocess.run(["git", "show", "d2e81305f0:data/teacher-sheets/tes/Coral_Reef_Watch.json"],
                                       cwd=ROOT, capture_output=True, text=True).stdout)
        built, notes = apply_tes_overlay(en, ov)
        self.assertEqual(built["answers_blocks"], en["answers_blocks"])
        self.assertIn("answers_blocks", notes["ignored_overlay_keys"])


class PlantedStaleValueFails(unittest.TestCase):
    def _checkout(self):
        td = Path(tempfile.mkdtemp(prefix="ts-gate-"))
        for rel in ("scripts", "data/teacher-sheets", "assets/teacher-sheets", "docs/tes", "assets/data", "i18n"):
            src = ROOT / rel
            if src.exists():
                shutil.copytree(src, td / rel, dirs_exist_ok=True)
        (td / "search").mkdir(exist_ok=True)
        index = ROOT / "search/semantic-index.json"
        if index.exists():
            shutil.copy2(index, td / "search/semantic-index.json")
        for p in ROOT.glob("*.html"):
            shutil.copy2(p, td / p.name)
        for lang in ("fr", "es", "ar", "it", "he"):
            src_dir = ROOT / lang
            if not src_dir.exists():
                continue
            (td / lang).mkdir(exist_ok=True)
            for name in (
                "Posidonia_Meadows.html", "Phoenix_Islands_Protected_Area.html",
                "Hawaii_Wildlife_Fund.html", "Ocean_Cleanup.html",
                "Ways_to_Help.html", "Solutions.html",
                "Oceans.html", "Search.html", "World_Map.html", "Amazing_Facts.html",
                "index.html", "Myth_or_Fact_Arcade.html",
            ):
                src = src_dir / name
                if src.exists():
                    shutil.copy2(src, td / lang / name)
        return td

    def run_gate(self, root, *extra):
        return subprocess.run(
            [sys.executable, str(root / "scripts/teacher_sheet_numbers_check.py"), "--strict",
             "--root", str(root), *extra],
            capture_output=True, text=True)

    def test_planted_stale_copernicus_value_fails_strict_gate(self):
        """Correct the stale Copernicus answer in a temp source, confirm that source is not
        flagged, then plant the stale value and prove the strict gate flags it and fails."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Copernicus_Marine.json"
            raw = src.read_text(encoding="utf-8")
            raw = raw.replace("5,500 ÷ 50 = 110 m on average", "5,500 ÷ 49 ≈ 112.24 m on average")
            src.write_text(raw, encoding="utf-8")

            def source_flagged(output):
                section, hit = None, False
                for l in output.splitlines():
                    if l.startswith("[") and "COP-001" in l:
                        section = "COP-001"
                    elif l.startswith("["):
                        section = None
                    if section == "COP-001" and l.strip().startswith("WRONG") and "data/teacher-sheets/en/Copernicus_Marine.json" in l:
                        hit = True
                return hit

            before = self.run_gate(td, "--sheet", "Copernicus_Marine")
            self.assertFalse(source_flagged(before.stdout), before.stdout[-2000:])

            data = json.loads(src.read_text(encoding="utf-8"))
            if isinstance(data.get("answers"), list):
                data["answers"].append("Planted stale value: 5,500 ÷ 50 = 110 m on average.")
            else:
                data["lead"] = str(data.get("lead", "")) + " Planted stale value: 5,500 ÷ 50 = 110 m on average."
            src.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Copernicus_Marine")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertTrue(source_flagged(after.stdout), after.stdout[-2000:])
            self.assertIn("COP-001", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_mote_value_fails_strict_gate(self):
        """Plant MOTE-001's old four-draw and per-mile claims and prove the strict gate fails."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Mote_Marine_Laboratory.json"

            def source_flagged(output):
                section, hit = None, False
                for l in output.splitlines():
                    if l.startswith("[") and "MOTE-001" in l:
                        section = "MOTE-001"
                    elif l.startswith("["):
                        section = None
                    if section == "MOTE-001" and l.strip().startswith("WRONG") and "data/teacher-sheets/en/Mote_Marine_Laboratory.json" in l:
                        hit = True
                return hit

            before = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertFalse(source_flagged(before.stdout), before.stdout[-2000:])

            data = json.loads(src.read_text(encoding="utf-8"))
            data["answers"].append([
                "Planted stale value",
                "The spawned set shows variation. 216,000 ÷ 350 ≈ 617 corals per mile (at least, since it is more than 216,000)."
            ])
            src.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertTrue(source_flagged(after.stdout), after.stdout[-2000:])
            self.assertIn("MOTE-001", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_posidonia_rubric_fails_even_when_key_is_correct(self):
        """A correct Task 1 key must not hide an obsolete rubric value, and a matching
        artifact hash is not a scientific pass. Reuses the narrow Copernicus planted-value pattern."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Posidonia_Meadows.json"
            before = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertEqual(before.returncode, 0, before.stdout[-2000:])
            self.assertIn("Posidonia item-bound", before.stdout)

            data = json.loads(src.read_text(encoding="utf-8"))
            # Keep the corrected key. Plant the obsolete Strong criterion only.
            data["rubric"]["rows"][0][1] = "1,177.5 mm, 640 mm, 7 to 18 units, 616.9 million and 53 percent correct."
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("obsolete", after.stdout)
            self.assertIn("44 mm", json.dumps(data["answers"]))
        finally:
            shutil.rmtree(td)

    def test_planted_wrong_posidonia_citation_fails_even_when_title_remains(self):
        """Changing source [3] to the press-summary URL must fail even if the genetics title stays."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Posidonia_Meadows.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["sources"][2][2] = "https://www.ceab.csic.es/en/the-illetes-posidonia-meadow-is-over-2000-years-old/"
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("genetics paper", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_arabic_posidonia_copy_fails(self):
        """A corrected sheet must not hide the old meadow-age claim on an Arabic copy."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertEqual(before.returncode, 0, before.stdout[-2000:])
            path = td / "ar/Ways_to_Help.html"
            text = path.read_text(encoding="utf-8")
            planted = "يشكّل عشب البوسيدونيا المتوسطي (Posidonia oceanica) مروجًا عمر بعضها أكثر من 2000 عام، تخزّن الكربون في قاع البحر وتؤوي صغار الأسماك (CEAB-CSIC)."
            path.write_text(text + planted, encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("ar/Ways_to_Help.html", after.stdout)
            self.assertIn("whole-meadow age", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_hebrew_posidonia_copy_fails(self):
        """A corrected sheet must not hide the old meadow-age claim on a Hebrew copy."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertEqual(before.returncode, 0, before.stdout[-2000:])
            path = td / "he/World_Map.html"
            text = path.read_text(encoding="utf-8")
            planted = "עשב הים הים-תיכוני Posidonia oceanica יוצר כרי מרעה בני אלפי שנים שאוגרים פחמן בקרקעית הים (CEAB-CSIC)."
            path.write_text(text + planted, encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("he/World_Map.html", after.stdout)
            self.assertIn("whole-meadow age", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_pipa_2022_date_fails_english_arabic_hebrew(self):
        """A planted 'reversed in 2022'-style date must fail the strict gate in English,
        Arabic and Hebrew copies, even when the teacher-sheet numbers stay correct."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Phoenix_Islands_Protected_Area")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])

            en = td / "Phoenix_Islands_Protected_Area.html"
            en.write_text(en.read_text(encoding="utf-8") + " Planted stale date: reversed in 2022.", encoding="utf-8")
            after_en = self.run_gate(td, "--sheet", "Phoenix_Islands_Protected_Area")
            self.assertNotEqual(after_en.returncode, 0, after_en.stdout[-1500:])
            self.assertIn("Phoenix_Islands_Protected_Area.html", after_en.stdout)
            self.assertIn("reversed in 2022", after_en.stdout)

            ar = td / "ar/Phoenix_Islands_Protected_Area.html"
            ar.write_text(ar.read_text(encoding="utf-8") + " ثم أعادت فتح معظمها عام 2022.", encoding="utf-8")
            after_ar = self.run_gate(td, "--sheet", "Phoenix_Islands_Protected_Area")
            self.assertNotEqual(after_ar.returncode, 0, after_ar.stdout[-1500:])
            self.assertIn("ar/Phoenix_Islands_Protected_Area.html", after_ar.stdout)

            he = td / "he/Phoenix_Islands_Protected_Area.html"
            he.write_text(he.read_text(encoding="utf-8") + " ופתחה מחדש את רובם ב-2022.", encoding="utf-8")
            after_he = self.run_gate(td, "--sheet", "Phoenix_Islands_Protected_Area")
            self.assertNotEqual(after_he.returncode, 0, after_he.stdout[-1500:])
            self.assertIn("he/Phoenix_Islands_Protected_Area.html", after_he.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_hwf_maui_and_annual_rate_fails_strict_gate(self):
        """A corrected Hawaiʻi Wildlife Fund sheet must still fail if Maui or 15 tons/year is planted."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Hawaii_Wildlife_Fund.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["answers"].append([
                "Planted stale value",
                "154,150 lb on Maui. 450 ÷ 30 = 15 tons a year on average.",
            ])
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("HWF-ITEM", after.stdout)
            self.assertTrue("Maui" in after.stdout or "15 tons" in after.stdout, after.stdout[-2000:])
        finally:
            shutil.rmtree(td)

    def test_planted_stale_hwf_source_url_and_diet_claim_fail(self):
        """The HWF gate must fail if the intermediate report URL or exclusive diet claim returns."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Hawaii_Wildlife_Fund.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["sources"][2][2] = "https://www.wildhawaii.org/accomplishments/hwf-2024-impact-report-6-2-25/"
            data["background"][0][1] = (
                "It feeds mainly on sea sponges that live on coral reefs, and it is the only sea turtle that can survive on a diet of mostly sponges."
            )
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("HWF-ITEM", after.stdout)
            self.assertTrue(
                "impact-report" in after.stdout or "sponge-diet" in after.stdout or "direct 2024" in after.stdout,
                after.stdout[-2000:],
            )
        finally:
            shutil.rmtree(td)

    def test_planted_stale_hwf_approval_on_bumped_version_fails(self):
        """A bumped Hawaiʻi Wildlife Fund edition must fail if Version 2.1 approval is shown as current."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Hawaii_Wildlife_Fund.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data.pop("candidate_status", None)
            data["version"] = "2.4"
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            html = td / "Hawaii_Wildlife_Fund.html"
            html.write_text(
                html.read_text(encoding="utf-8").replace(
                    "Candidate under review. Not cleared or released. December 29, 2026 checklist approval applies to Version 2.1 only.",
                    "Checked against the named sources by SI and approved under the Founder’s release checklist, December 29, 2026.",
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("HWF-ITEM", after.stdout)
            self.assertTrue(
                "candidate" in after.stdout.lower() or "Version 2.1" in after.stdout or "checklist approval" in after.stdout,
                after.stdout[-2000:],
            )
        finally:
            shutil.rmtree(td)

    def test_planted_stale_ocean_cleanup_exact_56_percent_fails_strict_gate(self):
        """A corrected Ocean Cleanup sheet must fail if an exact 56 percent claim is planted."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["answers"].append([
                "Planted stale value",
                "25 ÷ 45 = 0.556, so about 56 percent of the total catch came in 2025.",
            ])
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("56 percent", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_ocean_cleanup_when_figure_and_exit_citations_fail(self):
        """The Ocean Cleanup gate must fail if the unverified 2025 figure or uncited exit model returns."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            for row in data["answers"]:
                if row and str(row[0]).startswith("Exit"):
                    row[1] = row[1].replace(" in 2025 [1].", " in 2025.").replace(" in the patch [2].", " in the patch.")
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            html = td / "Ocean_Cleanup.html"
            html.write_text(
                html.read_text(encoding="utf-8").replace(
                    "removed over 25 million kilograms of trash from aquatic environments",
                    "removed more than 27 million kilograms (27,385,000 kg)",
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertTrue(
                "27,385,000" in after.stdout or "source numbers" in after.stdout,
                after.stdout[-2000:],
            )
        finally:
            shutil.rmtree(td)

    def test_planted_stale_ocean_cleanup_homepage_figure_fails(self):
        """The Ocean Cleanup gate must fail if 27,385,000 kg returns on the homepage."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            home = td / "index.html"
            home.write_text(
                home.read_text(encoding="utf-8").replace(
                    "over 25M kg",
                    "27M kg (27,385,000 kg)",
                    1,
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("index.html", after.stdout)
            self.assertIn("27,385,000", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_ocean_cleanup_made_up_practice_intro_fails(self):
        """The Ocean Cleanup gate must fail if tasks_intro again says practice numbers are made up."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["tasks_intro"] = (
                'Numbers come from the sources in brackets. Where a task says "practice", '
                "the number is made up for this lesson."
            )
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("made up", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_ocean_cleanup_exact_mass_answer_fails(self):
        """The Ocean Cleanup gate must fail if Task 2.2 again states 36,340 and 59,250 as exact masses."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            for row in data["answers"]:
                if row and row[0] == "Task 2":
                    row[1] = row[1].replace(
                        "so at least 36,340 metric tons of nets, and strictly more than 0.75 × 79,000 = 59,250 metric tons of debris over 5 cm. These are not exact measured masses [2].",
                        "so the nets weigh 36,340 metric tons and the debris over 5 cm weighs 0.75 × 79,000 = 59,250 metric tons [2].",
                    )
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertTrue(
                "exact measured mass" in after.stdout or "mass caveat" in after.stdout,
                after.stdout[-2000:],
            )
        finally:
            shutil.rmtree(td)

    def test_planted_ocean_cleanup_short_27m_stat_fails(self):
        """The Ocean Cleanup gate must fail if the short 27M kg 2025 stat returns."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            home = td / "index.html"
            home.write_text(
                home.read_text(encoding="utf-8").replace("over 25M kg", "27M kg", 1),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("index.html", after.stdout)
            es_home = td / "es/index.html"
            es_home.write_text(
                es_home.read_text(encoding="utf-8").replace("más de 25 M kg", "27 M kg", 1),
                encoding="utf-8",
            )
            after_es = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after_es.returncode, 0, after_es.stdout[-1500:])
            self.assertIn("es/index.html", after_es.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_ocean_cleanup_candidate_stamp_on_released_edition_fails(self):
        """A released Ocean Cleanup edition must fail if the candidate stamp returns."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["candidate_status"] = {
                "status": "candidate under review",
                "display": "Candidate under review. Not cleared or released.",
            }
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            html = td / "Ocean_Cleanup.html"
            html.write_text(
                html.read_text(encoding="utf-8").replace(
                    "approved under the Founder",
                    "Candidate under review. Not cleared or released. Approved under the Founder",
                    1,
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("candidate", after.stdout.lower())
            # Also plant stale Dec 29 Founder approval on Version 2.6 without historic qualification
            data.pop("candidate_status", None)
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            html.write_text(
                html.read_text(encoding="utf-8").replace(
                    "Candidate under review. Not cleared or released. Approved under the Founder",
                    "Reviewed by the Founder, December 29, 2026. Checked against the named sources by SI and approved under the Founder’s release checklist, December 29, 2026",
                    1,
                ),
                encoding="utf-8",
            )
            stale = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(stale.returncode, 0, stale.stdout[-1500:])
            self.assertIn("stale Dec 29", stale.stdout)
        finally:
            shutil.rmtree(td)

    def test_sheet_filter_runs_one_sheet(self):
        td = self._checkout()
        try:
            r = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_numbers_check.py"), "--report",
                 "--root", str(td), "--sheet", "Argo"],
                capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr[-800:])
            self.assertIn("Argo", r.stdout)
            self.assertNotIn("COP-001 · Copernicus_Marine", r.stdout)
        finally:
            shutil.rmtree(td)




    def test_planted_stale_blue_ventures_table_label_fails_strict_gate(self):
        """Plant BV-002's old table label (income +132% called modeled net earnings) and prove the strict gate fails."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Blue_Ventures.json"

            def source_flagged(output):
                section, hit = None, False
                for l in output.splitlines():
                    if l.startswith("[") and "BV-002" in l:
                        section = "BV-002"
                    elif l.startswith("["):
                        section = None
                    if section == "BV-002" and l.strip().startswith("WRONG") and "data/teacher-sheets/en/Blue_Ventures.json" in l:
                        hit = True
                return hit

            before = self.run_gate(td, "--sheet", "Blue_Ventures")
            self.assertEqual(before.returncode, 0, before.stdout[-2000:])
            self.assertFalse(source_flagged(before.stdout), before.stdout[-2000:])

            text = src.read_text(encoding="utf-8")
            fixed = "Mean 30-day octopus fishery income (28 closure events, PPP 2011 int'l $)"
            self.assertIn(fixed, text)
            src.write_text(text.replace(fixed, "Modeled octopus closure net earnings (28 closures)"), encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Blue_Ventures")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertTrue(source_flagged(after.stdout), after.stdout[-2000:])
        finally:
            shutil.rmtree(td)

    def test_unlinked_gfw_icc_bop_translations_fail_strict_gate(self):
        """The es/it translations of GFW, ICC and BOP must stay linked to their English source version."""
        for sheet in ("Global_Fishing_Watch", "International_Coastal_Cleanup", "Billion_Oyster_Project"):
            with self.subTest(sheet=sheet):
                td = self._checkout()
                try:
                    before = self.run_gate(td, "--sheet", sheet)
                    self.assertEqual(before.returncode, 0, before.stdout[-2000:])
                    self.assertIn("linked and current: 2; stale: 0; unlinked: 0", before.stdout)
                    dp = td / "data/teacher-sheets/derivatives.json"
                    d = json.loads(dp.read_text(encoding="utf-8"))
                    for row in d["derivatives"]:
                        if row["sheet"] == sheet and row["kind"] == "translation source":
                            row["translated_from_source_sha256"] = None
                            row["translated_from_source_version"] = None
                    dp.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
                    for lang in ("es", "it"):
                        src = td / "data/teacher-sheets" / lang / f"{sheet}.json"
                        data = json.loads(src.read_text(encoding="utf-8"))
                        data["translated_from_source_sha256"] = None
                        data["translated_from_source_version"] = None
                        src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    after = self.run_gate(td, "--sheet", sheet)
                    self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
                    self.assertIn("unlinked: 2", after.stdout)
                finally:
                    shutil.rmtree(td)

    def test_pr1068_semantic_previews_and_planted_defects_fail(self):
        """PR #1068: semantic previews contain only student pages (en/es/it) and planted BV/GFW/ICC/BOP defects fail the strict gate."""
        forbidden = (
            "for teachers only", "teacher only.", "solo para docentes", "solo para el profesorado",
            "solo per docenti", "solo per l’insegnante", "solo per l'insegnante",
            "answer key", "clave de respuestas", "chiave delle risposte",
            "how to assess it", "cómo evaluarlo", "come valutarlo",
            "support, challenge and access", "apoyo, reto y accesibilidad", "supporto, sfida e accessibilità",
            "optional hands-on extension", "extensión práctica opcional", "estensione pratica facoltativa",
            "teacher background", "common mistakes and how to fix them",
            "errores frecuentes y cómo corregirlos", "errori comuni e come correggerli",
        )
        previews = [
            "docs/tes/preview/global-fishing-watch-preview-student-pages.pdf",
            "docs/tes/es/preview/global-fishing-watch-preview-student-pages-es.pdf",
            "docs/tes/it/preview/global-fishing-watch-preview-student-pages-it.pdf",
            "docs/tes/preview/international-coastal-cleanup-preview-student-pages.pdf",
            "docs/tes/es/preview/international-coastal-cleanup-preview-student-pages-es.pdf",
            "docs/tes/it/preview/international-coastal-cleanup-preview-student-pages-it.pdf",
            "docs/tes/preview/billion-oyster-project-preview-student-pages.pdf",
            "docs/tes/es/preview/billion-oyster-project-preview-student-pages-es.pdf",
            "docs/tes/it/preview/billion-oyster-project-preview-student-pages-it.pdf",
        ]
        for out_rel in previews:
            txt = subprocess.run(["pdftotext", str(ROOT / out_rel), "-"], check=True, capture_output=True, text=True).stdout
            pages = [p for p in txt.split("") if p.strip()]
            self.assertGreaterEqual(len(pages), 2, f"{out_rel} should have at least 2 student pages")
            for idx, pg in enumerate(pages):
                low = " ".join(pg.split()).lower()
                self.assertGreater(len(low), 40, f"{out_rel} page {idx+1} is blank")
                for marker in forbidden:
                    self.assertNotIn(marker, low, f"{out_rel} page {idx+1} leaked teacher marker: {marker}")

        # 2. Plant defects in GFW, ICC, and BOP and assert strict gate fails
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Blue_Ventures", "--sheet", "Global_Fishing_Watch", "--sheet", "International_Coastal_Cleanup", "--sheet", "Billion_Oyster_Project")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])

            # Plant GFW-002 old vessel denominator
            gfw = td / "data/teacher-sheets/en/Global_Fishing_Watch.json"
            gfw_orig = gfw.read_text(encoding="utf-8")
            gfw.write_text(gfw_orig.replace("200 industrial fishing vessel detections", "a port region has 200 industrial fishing vessels", 1), encoding="utf-8")
            after_gfw = self.run_gate(td, "--sheet", "Global_Fishing_Watch")
            self.assertNotEqual(after_gfw.returncode, 0, after_gfw.stdout[-1500:])
            self.assertIn("GFW-002", after_gfw.stdout)
            gfw.write_text(gfw_orig, encoding="utf-8")

            # Plant ICC-002 old intro
            icc = td / "data/teacher-sheets/en/International_Coastal_Cleanup.json"
            icc_orig = icc.read_text(encoding="utf-8")
            icc.write_text(icc_orig.replace("lower reference thresholds", "Only the 35-year scenario is made up for practice.", 1), encoding="utf-8")
            after_icc = self.run_gate(td, "--sheet", "International_Coastal_Cleanup")
            self.assertNotEqual(after_icc.returncode, 0, after_icc.stdout[-1500:])
            self.assertIn("ICC-002", after_icc.stdout)
            icc.write_text(icc_orig, encoding="utf-8")

            # Plant BV-002 bad paired-control wording
            bv = td / "data/teacher-sheets/en/Blue_Ventures.json"
            bv_orig = bv.read_text(encoding="utf-8")
            bv.write_text(bv_orig.replace("Of the 36 focal closures, 17 were independent", "Comparing 17 independent no-ban control sites with 19 regional-ban closures", 1), encoding="utf-8")
            after_bv = self.run_gate(td, "--sheet", "Blue_Ventures")
            self.assertNotEqual(after_bv.returncode, 0, after_bv.stdout[-1500:])
            self.assertIn("BV-002", after_bv.stdout)
            bv.write_text(bv_orig, encoding="utf-8")

            # Plant BOP-002 stale review provenance in Billion_Oyster_Project.html
            bop = td / "Billion_Oyster_Project.html"
            bop_orig = bop.read_text(encoding="utf-8")
            bop.write_text(bop_orig.replace("Checked against the named sources by SI", "Reviewed by a person: fact check, curriculum review and Founder approval", 1), encoding="utf-8")
            after_bop = self.run_gate(td, "--sheet", "Billion_Oyster_Project")
            self.assertNotEqual(after_bop.returncode, 0, after_bop.stdout[-1500:])
            self.assertIn("BOP-002", after_bop.stdout)
            bop.write_text(bop_orig, encoding="utf-8")

            # Locale-bound plants of the cycle-2 remaining fields
            plants = [
                ("data/teacher-sheets/es/Global_Fishing_Watch.json", "Global_Fishing_Watch",
                 "Detecciones de buques pesqueros en Asia y Europa, de cada 10",
                 "Buques pesqueros detectados en Asia y Europa, de cada 10", "GFW-002"),
                ("data/teacher-sheets/it/Global_Fishing_Watch.json", "Global_Fishing_Watch",
                 "Rilevamenti di pescherecci industriali non monitorati pubblicamente (2017–2021)",
                 "Ogni 10 pescherecci individuati, 7 erano in Asia", "GFW-002"),
                ("data/teacher-sheets/es/International_Coastal_Cleanup.json", "International_Coastal_Cleanup",
                 "Tu respuesta a la pregunta 2 de la tarea 1 usa el umbral inferior de referencia de 400 millones de libras a lo largo de varios años",
                 "Tu respuesta a la pregunta 2 de la tarea 1 es un total de varios años", "ICC-002"),
                ("data/teacher-sheets/it/International_Coastal_Cleanup.json", "International_Coastal_Cleanup",
                 "La risposta alla domanda 2 del Compito 1 usa la soglia inferiore di riferimento di 400 milioni di libbre su molti anni",
                 "La risposta alla domanda 2 del Compito 1 è un totale pluriennale", "ICC-002"),
                ("data/teacher-sheets/es/Billion_Oyster_Project.json", "Billion_Oyster_Project",
                 "19,58 acres de arrecifes restaurados solo en 2026",
                 "19,58 acres acumulados de arrecife (el informe de impacto de 2026 recoge además 66 especies y 3,35 millones de libras de conchas; los ejercicios usan la captura fechada del 6 de diciembre de 2026 de la portada: 3,2 millones de libras y 48 especies)s restaurados solo en 2026",
                 "BOP-002"),
            ]
            for rel, sheet, good, bad, code in plants:
                path = td / rel
                orig = path.read_text(encoding="utf-8")
                self.assertIn(good, orig, rel)
                path.write_text(orig.replace(good, bad, 1), encoding="utf-8")
                after = self.run_gate(td, "--sheet", sheet)
                self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
                self.assertIn(code, after.stdout)
                path.write_text(orig, encoding="utf-8")
        finally:
            shutil.rmtree(td)

    def test_pr1068_locale_bound_source_and_artifact_fields(self):
        """Exact designated fields and rebuilt artifacts, not a sitewide substring."""
        checks = {
            "data/teacher-sheets/en/Global_Fishing_Watch.json": [
                "Fishing vessel detections found: Asia and Europe, per 10",
                "how a boat can be seen when it has no publicly accessible AIS report",
            ],
            "data/teacher-sheets/es/Global_Fishing_Watch.json": [
                "Detecciones de buques pesqueros en Asia y Europa, de cada 10",
                "¿cuántas detecciones esperarías en cada región?",
            ],
            "data/teacher-sheets/it/Global_Fishing_Watch.json": [
                "Rilevamenti di pescherecci industriali non monitorati pubblicamente (2017–2021)",
                "500 rilevamenti di pescherecci",
            ],
            "data/teacher-sheets/es/International_Coastal_Cleanup.json": [
                "umbral inferior de referencia de 400 millones de libras a lo largo de varios años",
                "macroplásticos fluviales",
            ],
            "data/teacher-sheets/it/International_Coastal_Cleanup.json": [
                "soglia inferiore di riferimento di 400 milioni di libbre su molti anni",
                "macroplastica fluviale",
            ],
            "data/teacher-sheets/es/Billion_Oyster_Project.json": [
                "19,58 acres de arrecifes restaurados solo en 2026",
                "19,58 acres de arrecifes restaurados en total [6]",
            ],
        }
        stale = [
            "Fishing vessels found: Asia and Europe, per 10",
            "without a GPS signal",
            "Buques pesqueros detectados en Asia y Europa, de cada 10",
            "Ogni 10 pescherecci individuati, 7 erano in Asia",
            "es un total de varios años",
            "è un totale pluriennale",
            "especies)s restaurados",
            "señal GPS privado",
            "segnale GPS privato",
        ]
        for rel, needles in checks.items():
            text = (ROOT / rel).read_text(encoding="utf-8")
            for needle in needles:
                self.assertIn(needle, text, f"{rel} missing {needle}")
            for bad in stale:
                self.assertNotIn(bad, text, f"{rel} still has {bad}")
        artifacts = [
            "docs/tes/global-fishing-watch-satellite-fishing-vessels-lesson.pdf",
            "docs/tes/es/global-fishing-watch-satellite-fishing-vessels-lesson-es.pdf",
            "docs/tes/it/global-fishing-watch-satellite-fishing-vessels-lesson-it.pdf",
            "docs/tes/international-coastal-cleanup-plastic-data-lesson.pdf",
            "docs/tes/es/international-coastal-cleanup-plastic-data-lesson-es.pdf",
            "docs/tes/it/international-coastal-cleanup-plastic-data-lesson-it.pdf",
            "docs/tes/billion-oyster-project-reef-restoration.pdf",
            "docs/tes/es/billion-oyster-project-reef-restoration-es.pdf",
            "docs/tes/it/billion-oyster-project-reef-restoration-it.pdf",
            "docs/tes/preview/global-fishing-watch-preview-student-pages.pdf",
            "docs/tes/es/preview/global-fishing-watch-preview-student-pages-es.pdf",
            "docs/tes/it/preview/global-fishing-watch-preview-student-pages-it.pdf",
            "docs/tes/es/preview/international-coastal-cleanup-preview-student-pages-es.pdf",
            "docs/tes/it/preview/international-coastal-cleanup-preview-student-pages-it.pdf",
            "docs/tes/es/preview/billion-oyster-project-preview-student-pages-es.pdf",
        ]
        for rel in artifacts:
            txt = subprocess.run(["pdftotext", str(ROOT / rel), "-"], check=True, capture_output=True, text=True).stdout
            for bad in stale:
                self.assertNotIn(bad, txt, f"{rel} still has {bad}")
        # Positive artifact checks for the corrected designated fields
        def flat(rel):
            txt = subprocess.run(["pdftotext", str(ROOT / rel), "-"], check=True, capture_output=True, text=True).stdout
            return " ".join(txt.split())
        self.assertIn("Detecciones de buques pesqueros en Asia y Europa", flat("docs/tes/es/preview/global-fishing-watch-preview-student-pages-es.pdf"))
        self.assertIn("Rilevamenti di pescherecci industriali non monitorati pubblicamente", flat("docs/tes/it/preview/global-fishing-watch-preview-student-pages-it.pdf"))
        self.assertIn("umbral inferior de referencia", flat("docs/tes/es/preview/international-coastal-cleanup-preview-student-pages-es.pdf"))
        self.assertIn("soglia inferiore di riferimento", flat("docs/tes/it/preview/international-coastal-cleanup-preview-student-pages-it.pdf"))
        self.assertIn("19,58 acres de arrecifes restaurados solo en 2026", flat("docs/tes/es/preview/billion-oyster-project-preview-student-pages-es.pdf"))

class NumbersCheckFalsePositives(unittest.TestCase):
    def test_json_strings_skips_released_pdf_sha256(self):
        from teacher_sheet_numbers_check import json_strings
        obj = {
            "title": "Sample",
            "released_pdf_sha256": "84b27b4ea8881234567890abcdef1234567890abcdef1234567890abcdef1234",
            "nested": {"lead": "Keep 42."},
        }
        out = json_strings(obj, [])
        self.assertIn("Sample", out)
        self.assertIn("Keep 42.", out)
        self.assertFalse(any("84b27b4ea888" in s for s in out))

    def test_equation_parser_accepts_decimal_commas_for_es_it_fr(self):
        from teacher_sheet_numbers_check import parse_number, check_chain, decimals
        for lang in ("es", "it", "fr"):
            self.assertAlmostEqual(parse_number("14,649", lang), 14.649)
            self.assertEqual(decimals("14,649", lang), 3)
            ok, got = check_chain("1.440 ÷ 98,3", "14,649", False, lang)
            self.assertTrue(ok, f"expected pass for {lang}, got {got}")


class LocalizedEditions(unittest.TestCase):
    """Spanish and Italian editions marked "localized_edition": the finished PDF and Word files, not only their source."""
    ENGLISH = ("At a glance", "Sources and further reading", "Review log", "How this sheet is designed", "Lesson plan:", "Answer Key", "Release check")
    LOCAL = {"es": ("De un vistazo", "Fuentes y lecturas complementarias", "Registro de revisiones", "Clave de respuestas"),
             "it": ("In breve", "Fonti e letture di approfondimento", "Registro delle revisioni", "Chiave delle risposte")}

    def editions(self):
        for lang in ("es", "it"):
            for p in sorted((ROOT / "data/teacher-sheets" / lang).glob("*.json")):
                d = json.loads(p.read_text(encoding="utf-8"))
                if d.get("localized_edition"):
                    yield lang, p.stem, d, ROOT / "docs/tes" / lang / d["slug"]

    def problems(self, lang, text):
        return [f"English heading: {x}" for x in self.ENGLISH if x in text] + [f"missing: {x}" for x in self.LOCAL[lang] if x not in text]

    def test_headings_paper_figures_and_source(self):
        import hashlib
        import re
        import zipfile
        if not shutil.which("pdftotext"):
            self.skipTest("pdftotext not installed")
        seen = 0
        for lang, sheet, d, stem in self.editions():
            with self.subTest(edition=f"{lang}/{sheet}"):
                seen += 1
                text = " ".join(subprocess.run(["pdftotext", "-raw", f"{stem}.pdf", "-"], capture_output=True, text=True).stdout.split())
                self.assertEqual(self.problems(lang, text), [])
                size = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", subprocess.run(["pdfinfo", f"{stem}.pdf"], capture_output=True, text=True).stdout)
                for got, want in ((size[1], 595.3), (size[2], 841.9)):   # Letter is 612 x 792
                    self.assertAlmostEqual(float(got), want, delta=2, msg="PDF is not A4")
                with zipfile.ZipFile(f"{stem}.docx") as z:
                    xml = z.read("word/document.xml").decode("utf-8")
                    media = {hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith("word/media/")}
                w = re.search(r'<w:pgSz[^>]*w:w="(\d+)"', xml)
                self.assertAlmostEqual(int(w[1]), 11909, delta=5, msg="Word file is not A4")
                figs = set(re.findall(r"assets/teacher-sheets/img/[^\"]+\.png", json.dumps(d)))
                for f in figs:
                    self.assertIn(f"/{lang}/", f, "figure is not the localized one")
                    self.assertIn(hashlib.sha256((ROOT / f).read_bytes()).hexdigest(), media, f)
                en = (ROOT / "data/teacher-sheets/en" / f"{sheet}.json").read_bytes()
                self.assertEqual(d["translated_from_source_sha256"], hashlib.sha256(en).hexdigest(), "source changed since translation")
        self.assertGreaterEqual(seen, 2)

    def test_an_english_heading_is_caught(self):
        self.assertTrue(self.problems("es", "De un vistazo Fuentes y lecturas complementarias Registro de revisiones Clave de respuestas Review log"))

    def test_argo_cycle_cites_the_page_that_supports_it(self):
        """about 9 days near 1,000 m is on 'How do floats work', not in the FAQ (reviews of PR #1017)"""
        for lang in ("en", "es", "it"):
            d = json.loads((ROOT / "data/teacher-sheets" / lang / "Argo.json").read_text(encoding="utf-8"))
            sentence = next(x for x in d["background"][1][1].split("]") if " 9 " in x) + "]"
            n = int(sentence[sentence.rindex("[") + 1:-1])
            self.assertEqual(d["sources"][n - 1][2], "https://argo.ucsd.edu/how-do-floats-work/", lang)





class ReleaseHashAndDateIntegrity(unittest.TestCase):
    def test_date_published_preserved_separately_from_sources_checked(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("ts_v2", ROOT / "scripts/teacher-sheet-v2.py")
        ts_v2 = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ts_v2)
        sample = json.loads((ROOT / "data/teacher-sheets/en/Global_Fishing_Watch.json").read_text(encoding="utf-8"))
        sample["date_published"] = "December 6, 2026"
        sample["sources_checked"] = "January 1, 2027"
        lr = ts_v2.learning_resource("Global_Fishing_Watch.html", sample, "<title>GFW</title>")
        self.assertEqual(lr["datePublished"], "2026-12-06")
        self.assertEqual(lr["dateModified"], "2027-01-01")
        planted = dict(sample)
        planted.pop("date_published", None)
        lr_planted = ts_v2.learning_resource("Global_Fishing_Watch.html", planted, "<title>GFW</title>")
        self.assertNotEqual(lr_planted["datePublished"], "2026-12-06")

    def test_sync_released_pdf_sha256_and_planted_mismatch_fails(self):
        import hashlib, tempfile, shutil
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            (tmp / "data/teacher-sheets/en").mkdir(parents=True)
            (tmp / "assets/teacher-sheets").mkdir(parents=True)
            src = tmp / "data/teacher-sheets/en/Global_Fishing_Watch.json"
            pdf = tmp / "assets/teacher-sheets/Global_Fishing_Watch-teacher-sheet.pdf"
            shutil.copy2(ROOT / "data/teacher-sheets/en/Global_Fishing_Watch.json", src)
            pdf.write_bytes(b"%PDF-1.4\nnew-rebuilt-bytes\n")
            probs = tsr.check_release_hash_sync(["Global_Fishing_Watch.html"], root=tmp)
            self.assertTrue(any("released_pdf_sha256 mismatch" in p for p in probs), probs)
            self.assertIsNone(tsr.sync_released_pdf_sha256(src, pdf))
            after = json.loads(src.read_text(encoding="utf-8"))
            self.assertEqual(after.get("released_pdf_sha256"), json.loads((ROOT / "data/teacher-sheets/en/Global_Fishing_Watch.json").read_text(encoding="utf-8")).get("released_pdf_sha256"))
            self.assertTrue(tsr.check_release_hash_sync(["Global_Fishing_Watch.html"], root=tmp))

    def test_pr1068_rebuilt_pdfs_do_not_inherit_old_release_hash(self):
        import hashlib
        for stem in ("Global_Fishing_Watch", "International_Coastal_Cleanup", "Billion_Oyster_Project"):
            src = json.loads((ROOT / f"data/teacher-sheets/en/{stem}.json").read_text(encoding="utf-8"))
            actual = hashlib.sha256((ROOT / f"assets/teacher-sheets/{stem}-teacher-sheet.pdf").read_bytes()).hexdigest()
            self.assertNotEqual(src.get("released_pdf_sha256"), actual, stem)
        bv = json.loads((ROOT / "data/teacher-sheets/en/Blue_Ventures.json").read_text(encoding="utf-8"))
        bv_pdf = hashlib.sha256((ROOT / "assets/teacher-sheets/Blue_Ventures-teacher-sheet.pdf").read_bytes()).hexdigest()
        self.assertEqual(bv.get("released_pdf_sha256"), bv_pdf)

    def test_preview_builder_fails_closed_on_blank_and_teacher_content(self):
        from unittest import mock
        sys.path.insert(0, str(ROOT / "scripts"))
        import build_student_previews as bsp

        class FakePage:
            def __init__(self, text):
                self._text = text
            def extract_text(self):
                return self._text

        class FakeReader:
            def __init__(self, pages):
                self.pages = [FakePage(t) for t in pages]

        # Negative fixture 1: blank-only PDF fails closed
        with mock.patch.object(bsp, "PdfReader", return_value=FakeReader(["   ", ""])):
            with self.assertRaises(RuntimeError):
                bsp.select_student_pages(Path("blank.pdf"))

        # Negative fixture 2: student page leaking teacher-only content fails closed
        leaked = "Student page A: practice data\nTask 1: compute the percent.\nFor teachers only. Answer key: 42."
        with mock.patch.object(bsp, "PdfReader", return_value=FakeReader([leaked])):
            with self.assertRaises(RuntimeError):
                bsp.select_student_pages(Path("leaked.pdf"))

        # Negative fixture 3: trailing blank page is excluded, clean student page selected
        clean = "Student page A: practice data\nTask 1: compute the percent using the table."
        with mock.patch.object(bsp, "PdfReader", return_value=FakeReader([clean, "   "])):
            _, idxs = bsp.select_student_pages(Path("clean.pdf"))
            self.assertEqual(idxs, [0])

if __name__ == "__main__":
    unittest.main()
