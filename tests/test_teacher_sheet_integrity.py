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

    def test_planted_stale_ocean_cleanup_approval_on_bumped_version_fails(self):
        """A bumped Ocean Cleanup edition must fail if Version 2.1 approval is shown as current."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data.pop("candidate_status", None)
            data["version"] = "2.4"
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            html = td / "Ocean_Cleanup.html"
            html.write_text(
                html.read_text(encoding="utf-8").replace(
                    "Candidate under review. Not cleared or released. December 29, 2026 checklist approval applies to Version 2.1 only.",
                    "Reviewed by the Founder, December 29, 2026. Checked against the named sources by SI and approved under the Founder’s release checklist, December 29, 2026.",
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertTrue(
                "candidate" in after.stdout.lower() or "Version 2.1" in after.stdout or "checklist approval" in after.stdout,
                after.stdout[-2000:],
            )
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


class FrenchHebrewPdfFlags(unittest.TestCase):
    def test_fr_and_he_flags_fail_closed_without_language_json(self):
        """--fr and --he are wired, and a missing language JSON must not build an English PDF."""
        for flag, lang in (("--fr", "fr"), ("--he", "he")):
            r = subprocess.run(
                [sys.executable, str(ROOT / "scripts/teacher-sheet-v2-pdf.py"), flag, "Argo.html"],
                cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn(f"data/teacher-sheets/{lang}/Argo.json", r.stderr + r.stdout)
            self.assertFalse((ROOT / "docs/tes" / lang / "argo-ocean-floats-temperature-profile-lesson.pdf").exists())

    def test_french_and_hebrew_renders_do_not_keep_english_fixed_labels(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("tsv2", ROOT / "scripts/teacher-sheet-v2.py")
        sheet = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sheet)
        pdf_spec = importlib.util.spec_from_file_location("tspdf", ROOT / "scripts/teacher-sheet-v2-pdf.py")
        pdf = importlib.util.module_from_spec(pdf_spec)
        pdf_spec.loader.exec_module(pdf)
        data = json.loads((ROOT / "data/teacher-sheets/es/Argo.json").read_text(encoding="utf-8"))
        banned = ("Name:", "Date:", "Optional hands-on extension", "Lesson plan", "Review log")
        needed = {"fr": ("Nom :", "Date :", "Plan de la leçon"), "he": ("שם:", "תאריך:", "מערך השיעור")}
        for lang in ("fr", "he"):
            rendered = dict(data)
            rendered["lang"] = lang
            rendered["localized_edition"] = True
            html = pdf.doc("Argo.html", rendered, "tes")
            for label in banned:
                self.assertNotIn(label, html, f"{lang} render still has English label {label}")
            for label in needed[lang]:
                self.assertIn(label, html, f"{lang} render is missing {label}")
            self.assertEqual(set(sheet.LBL[lang]), set(sheet.LBL["es"]))

    def test_hebrew_pdf_footer_check_passes_and_fails_when_changed(self):
        try:
            import playwright  # noqa: F401
        except ImportError:
            self.fail("playwright is required to build the Hebrew footer proof")
        src = ROOT / "data/teacher-sheets/es/Argo.json"
        dest_dir = ROOT / "data/teacher-sheets/he"
        dest = dest_dir / "Argo.json"
        raw = src.read_text(encoding="utf-8").replace("es/Argo.html", "he/Argo.html")
        data = json.loads(raw)
        data["lang"] = "he"
        data["localized_edition"] = True
        slug = data["slug"]
        pdf_path = ROOT / "docs/tes/he" / f"{slug}.pdf"
        created_dir = not dest_dir.exists()
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        try:
            built = subprocess.run(
                [sys.executable, str(ROOT / "scripts/teacher-sheet-v2-pdf.py"), "--he", "Argo.html"],
                cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(built.returncode, 0, built.stdout[-1500:] + built.stderr[-1500:])
            self.assertTrue(pdf_path.exists())
            import importlib.util
            spec = importlib.util.spec_from_file_location("tspdf", ROOT / "scripts/teacher-sheet-v2-pdf.py")
            pdf = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(pdf)
            pdf.check_pdf(str(pdf_path), data, "tes")
            english = subprocess.run(
                ["pdftotext", "-layout", str(ROOT / "assets/teacher-sheets/Argo-teacher-sheet.pdf"), "-"],
                capture_output=True, text=True, check=True).stdout
            self.assertNotIn("דף למורה", english)
            self.assertNotIn("עמוד", english)
        finally:
            if dest.exists():
                dest.unlink()
            if pdf_path.exists():
                pdf_path.unlink()
            html_path = pdf_path.with_suffix(".html")
            if html_path.exists():
                html_path.unlink()
            if created_dir and dest_dir.exists() and not any(dest_dir.iterdir()):
                dest_dir.rmdir()
            tes_dir = ROOT / "docs/tes/he"
            if tes_dir.exists() and not any(tes_dir.iterdir()):
                tes_dir.rmdir()

    def test_workflow_fails_when_a_requested_language_source_is_missing(self):
        text = (ROOT / ".github/workflows/teacher-sheet-pdf.yml").read_text(encoding="utf-8")
        self.assertNotIn("skip ${lang}", text)
        self.assertIn("Requested ${lang} source is missing", text)
        self.assertIn('git push origin "HEAD:refs/heads/${ref}"', text)


if __name__ == "__main__":
    unittest.main()
