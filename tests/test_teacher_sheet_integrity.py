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
        env = dict(**{k: v for k, v in __import__("os").environ.items()})
        env["INTEGRITY_BASELINE_LEDGER"] = str(ROOT / "data/teacher-sheets/corrections-ledger.json")
        return subprocess.run(
            [sys.executable, str(root / "scripts/teacher_sheet_numbers_check.py"), "--strict",
             "--root", str(root), *extra],
            capture_output=True, text=True, env=env)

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
    def _generator(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("ts_v2", ROOT / "scripts/teacher-sheet-v2.py")
        ts_v2 = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ts_v2)
        return ts_v2

    def test_date_published_preserved_separately_from_sources_checked(self):
        ts_v2 = self._generator()
        sample = json.loads((ROOT / "data/teacher-sheets/en/GLOBE_Program.json").read_text(encoding="utf-8"))
        html = (ROOT / "GLOBE_Program.html").read_text(encoding="utf-8")
        sample["sources_checked"] = "January 1, 2027"
        lr = ts_v2.learning_resource("GLOBE_Program.html", sample, html)
        self.assertEqual(lr["datePublished"], "2026-10-16")
        self.assertEqual(lr["dateModified"], "2026-12-29")
        self.assertNotEqual(lr["datePublished"], "2027-01-01")
        self.assertNotEqual(lr["dateModified"], "2027-01-01")

    def test_planted_sources_checked_fallback_fails(self):
        """A generator that infers dates from a later source check must fail."""
        ts_v2 = self._generator()
        sample = json.loads((ROOT / "data/teacher-sheets/en/GLOBE_Program.json").read_text(encoding="utf-8"))
        sample.pop("date_published", None)
        sample.pop("date_modified", None)
        sample["sources_checked"] = "January 1, 2027"
        html = (ROOT / "GLOBE_Program.html").read_text(encoding="utf-8")
        lr = ts_v2.learning_resource("GLOBE_Program.html", sample, html)
        self.assertEqual(lr["datePublished"], "2026-10-16")
        planted = dict(lr)
        planted["datePublished"] = ts_v2.iso_date(sample["sources_checked"])
        planted["dateModified"] = ts_v2.iso_date(sample["sources_checked"])
        self.assertEqual(planted["datePublished"], "2027-01-01")
        self.assertNotEqual(lr["datePublished"], planted["datePublished"])
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        problems = tsr.check_invariants(ROOT)
        self.assertEqual(problems, [])
        planted_generator = (ROOT / "scripts/teacher-sheet-v2.py").read_text(encoding="utf-8")
        planted_generator = planted_generator.replace(
            "**_learning_dates(page, d, src),",
            "'datePublished': iso_date(d.get('date_published') or d['sources_checked']), 'dateModified': iso_date(d.get('date_modified') or d['sources_checked']),",
        )
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            shutil.copytree(ROOT / "scripts", tmp / "scripts")
            shutil.copytree(ROOT / "data/teacher-sheets", tmp / "data/teacher-sheets")
            (tmp / "assets/teacher-sheets").mkdir(parents=True)
            for pdf in (ROOT / "assets/teacher-sheets").glob("*-teacher-sheet.pdf"):
                shutil.copy2(pdf, tmp / "assets/teacher-sheets" / pdf.name)
            for page in (ROOT / "data/teacher-sheets/en").glob("*.json"):
                html_name = json.loads(page.read_text(encoding="utf-8"))["page"]
                shutil.copy2(ROOT / html_name, tmp / html_name)
            shutil.copy2(ROOT / "sitemap-teacher-sheets.xml", tmp / "sitemap-teacher-sheets.xml")
            (tmp / "scripts/teacher-sheet-v2.py").write_text(planted_generator, encoding="utf-8")
            planted_problems = tsr.check_invariants(tmp)
            self.assertTrue(any("infers datePublished from sources_checked" in p for p in planted_problems), planted_problems)

    def test_routine_build_does_not_bless_changed_pdf(self):
        import hashlib
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            (tmp / "data/teacher-sheets/en").mkdir(parents=True)
            (tmp / "assets/teacher-sheets").mkdir(parents=True)
            src = tmp / "data/teacher-sheets/en/GLOBE_Program.json"
            pdf = tmp / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf"
            shutil.copy2(ROOT / "data/teacher-sheets/en/GLOBE_Program.json", src)
            original = json.loads(src.read_text(encoding="utf-8"))
            pdf.write_bytes(b"%PDF-1.4\nnew-rebuilt-bytes\n")
            probs = tsr.check_release_hash_sync(["GLOBE_Program.html"], root=tmp)
            self.assertTrue(any("released_pdf_sha256 mismatch" in p for p in probs), probs)
            self.assertIsNone(tsr.sync_released_pdf_sha256(src, pdf))
            after = json.loads(src.read_text(encoding="utf-8"))
            self.assertEqual(after.get("released_pdf_sha256"), original.get("released_pdf_sha256"))
            self.assertNotEqual(after.get("released_pdf_sha256"), hashlib.sha256(pdf.read_bytes()).hexdigest())
            with self.assertRaises(ValueError):
                tsr.promote_released_edition(src, pdf, {})

    def test_candidate_editions_are_ineligible(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        pdf = "assets/teacher-sheets/Hawaii_Wildlife_Fund-teacher-sheet.pdf"
        self.assertEqual(tsr.pdf_release_state(pdf), "draft")
        self.assertFalse(tsr.pdf_sitemap_eligible(pdf))
        sitemap = (ROOT / "sitemap-teacher-sheets.xml").read_text(encoding="utf-8")
        self.assertNotIn("Hawaii_Wildlife_Fund-teacher-sheet.pdf", sitemap)
        self.assertIn("Ocean_Cleanup-teacher-sheet.pdf", sitemap)

    def test_planted_candidate_sitemap_listing_fails(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            shutil.copytree(ROOT / "scripts", tmp / "scripts")
            shutil.copytree(ROOT / "data/teacher-sheets", tmp / "data/teacher-sheets")
            (tmp / "assets/teacher-sheets").mkdir(parents=True)
            for pdf in (ROOT / "assets/teacher-sheets").glob("*-teacher-sheet.pdf"):
                shutil.copy2(pdf, tmp / "assets/teacher-sheets" / pdf.name)
            for page in (ROOT / "data/teacher-sheets/en").glob("*.json"):
                html_name = json.loads(page.read_text(encoding="utf-8"))["page"]
                shutil.copy2(ROOT / html_name, tmp / html_name)
            sitemap = (ROOT / "sitemap-teacher-sheets.xml").read_text(encoding="utf-8")
            sitemap = sitemap.replace(
                "</urlset>",
                '  <url><loc>https://www.savingplanets.com/assets/teacher-sheets/Hawaii_Wildlife_Fund-teacher-sheet.pdf</loc></url>\n</urlset>',
            )
            (tmp / "sitemap-teacher-sheets.xml").write_text(sitemap, encoding="utf-8")
            problems = tsr.check_invariants(tmp)
            self.assertTrue(any("candidate PDF is listed" in p for p in problems), problems)

    def test_promotion_transition_binds_the_reviewed_edition(self):
        import hashlib
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            (tmp / "data/teacher-sheets/en").mkdir(parents=True)
            (tmp / "assets/teacher-sheets").mkdir(parents=True)
            src = tmp / "data/teacher-sheets/en/GLOBE_Program.json"
            pdf = tmp / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf"
            shutil.copy2(ROOT / "data/teacher-sheets/en/GLOBE_Program.json", src)
            shutil.copy2(ROOT / "data/teacher-sheets/release-bindings.json", tmp / "data/teacher-sheets/release-bindings.json")
            shutil.copy2(ROOT / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf", pdf)
            shutil.copy2(ROOT / "GLOBE_Program.html", tmp / "GLOBE_Program.html")
            shutil.copytree(ROOT / "scripts", tmp / "scripts")
            for lang in ("ar", "es", "it", "fr", "he"):
                src_lang = ROOT / "data/teacher-sheets" / lang / "GLOBE_Program.json"
                if src_lang.exists():
                    (tmp / "data/teacher-sheets" / lang).mkdir(parents=True, exist_ok=True)
                    shutil.copy2(src_lang, tmp / "data/teacher-sheets" / lang / "GLOBE_Program.json")
            if (ROOT / "data/teacher-sheets/released-manifest.json").exists():
                shutil.copy2(ROOT / "data/teacher-sheets/released-manifest.json", tmp / "data/teacher-sheets/released-manifest.json")
            if (ROOT / "data/teacher-sheets/derivatives.json").exists():
                shutil.copy2(ROOT / "data/teacher-sheets/derivatives.json", tmp / "data/teacher-sheets/derivatives.json")
            if (ROOT / "data/teacher-sheets/corrections-ledger.json").exists():
                shutil.copy2(ROOT / "data/teacher-sheets/corrections-ledger.json", tmp / "data/teacher-sheets/corrections-ledger.json")
            data = json.loads(src.read_text(encoding="utf-8"))
            history_before = json.dumps(data.get("review_history"), sort_keys=True)
            data["lead"] = data["lead"] + " Material revision for the promotion transition."
            src.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            pdf.write_bytes(pdf.read_bytes() + b"\n% revised edition\n")
            revised = json.loads(src.read_text(encoding="utf-8"))
            self.assertFalse(tsr.current_approval_bound(revised, tmp))
            head = "a" * 40
            approval = {
                "commit": head,
                "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                "edition_sha256": tsr.edition_fingerprint(revised),
                "reviewed_edition_sha256": tsr.edition_fingerprint(revised),
                "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
                "generator_sha256": tsr.generator_fingerprint(tmp),
                "pdf_source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                "builder_go": {"seat": "Chief of Staff", "sha": head, "verdict": "GO"},
                "independent_go": {"seat": "ChatGPT", "sha": head, "verdict": "GO"},
                "rebind_current_edition": True,
            }
            stale = dict(approval)
            stale.pop("rebind_current_edition")
            with self.assertRaises(ValueError):
                tsr.promote_released_edition(src, pdf, stale)
            distinct = dict(approval)
            distinct["independent_go"] = {"seat": "ChatGPT", "sha": "b" * 40}
            with self.assertRaises(ValueError):
                tsr.promote_released_edition(src, pdf, distinct)
            approval["translation_sha256"] = tsr.translation_fingerprint("GLOBE_Program", tmp)
            with self.assertRaises(ValueError):
                tsr.promote_released_edition(src, pdf, approval)
            unchanged = json.loads(src.read_text(encoding="utf-8"))
            self.assertNotEqual(unchanged.get("released_pdf_sha256"), approval["pdf_sha256"])
            self.assertEqual(json.dumps(unchanged.get("review_history"), sort_keys=True), history_before)

    def test_review_stamp_unbinds_when_edition_changes(self):
        ts_v2 = self._generator()
        sample = json.loads((ROOT / "data/teacher-sheets/en/GLOBE_Program.json").read_text(encoding="utf-8"))
        self.assertTrue(ts_v2.current_approval_bound(sample))
        sample["lead"] = sample["lead"] + " Planted substantive edition change."
        self.assertFalse(ts_v2.current_approval_bound(sample))
        self.assertIn("kept only as history", ts_v2.review_status(sample))

    def test_release_invariants_pass_on_current_tree(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        self.assertEqual(tsr.check_invariants(ROOT), [])

    def test_learning_resource_dates_match_publication_record(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        dates = tsr.load_publication_dates(ROOT)
        html = (ROOT / "GLOBE_Program.html").read_text(encoding="utf-8")
        published, modified = tsr.html_jsonld_dates(html)
        self.assertEqual(published, "October 16, 2026")
        self.assertEqual(modified, "December 29, 2026")
        self.assertEqual(published, dates["GLOBE_Program"]["date_published"])
        self.assertNotEqual(published, "December 18, 2026")

    def test_planted_stale_learning_resource_dates_fail(self):
        """Article dates can stay correct while LearningResource dates reset."""
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            shutil.copytree(ROOT / "scripts", tmp / "scripts")
            shutil.copytree(ROOT / "data/teacher-sheets", tmp / "data/teacher-sheets")
            (tmp / "assets/teacher-sheets").mkdir(parents=True)
            for pdf in (ROOT / "assets/teacher-sheets").glob("*-teacher-sheet.pdf"):
                shutil.copy2(pdf, tmp / "assets/teacher-sheets" / pdf.name)
            for page in (ROOT / "data/teacher-sheets/en").glob("*.json"):
                html_name = json.loads(page.read_text(encoding="utf-8"))["page"]
                shutil.copy2(ROOT / html_name, tmp / html_name)
            shutil.copy2(ROOT / "sitemap-teacher-sheets.xml", tmp / "sitemap-teacher-sheets.xml")
            html_path = tmp / "GLOBE_Program.html"
            html = html_path.read_text(encoding="utf-8")
            html = html.replace(
                '"@type": "LearningResource"',
                '"@type": "LearningResource"',
                1,
            )
            # Reset only the teacher-sheet LearningResource dates.
            marker = '"@id": "https://www.savingplanets.com/GLOBE_Program.html#teacher-sheet"'
            start = html.find(marker)
            self.assertGreater(start, 0)
            end = html.find("</script>", start)
            block = html[start:end]
            planted = block.replace('"datePublished": "2026-10-16"', '"datePublished": "2026-12-18"', 1)
            planted = planted.replace('"dateModified": "2026-12-29"', '"dateModified": "2026-12-18"', 1)
            html_path.write_text(html[:start] + planted + html[end:], encoding="utf-8")
            problems = tsr.check_invariants(tmp)
            self.assertTrue(any("published datePublished" in p for p in problems), problems)

    def test_unmatched_pdf_is_sitemap_ineligible(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        pdf = "assets/teacher-sheets/Copernicus_Marine-teacher-sheet.pdf"
        self.assertEqual(tsr.pdf_release_state(pdf), "draft")
        self.assertFalse(tsr.pdf_sitemap_eligible(pdf))
        sitemap = (ROOT / "sitemap-teacher-sheets.xml").read_text(encoding="utf-8")
        self.assertNotIn("Copernicus_Marine-teacher-sheet.pdf", sitemap)

    def test_planted_unmatched_pdf_sitemap_listing_fails(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            shutil.copytree(ROOT / "scripts", tmp / "scripts")
            shutil.copytree(ROOT / "data/teacher-sheets", tmp / "data/teacher-sheets")
            (tmp / "assets/teacher-sheets").mkdir(parents=True)
            for pdf in (ROOT / "assets/teacher-sheets").glob("*-teacher-sheet.pdf"):
                shutil.copy2(pdf, tmp / "assets/teacher-sheets" / pdf.name)
            for page in (ROOT / "data/teacher-sheets/en").glob("*.json"):
                html_name = json.loads(page.read_text(encoding="utf-8"))["page"]
                shutil.copy2(ROOT / html_name, tmp / html_name)
            sitemap = (ROOT / "sitemap-teacher-sheets.xml").read_text(encoding="utf-8")
            sitemap = sitemap.replace(
                "</urlset>",
                '  <url><loc>https://www.savingplanets.com/assets/teacher-sheets/Copernicus_Marine-teacher-sheet.pdf</loc></url>\n</urlset>',
            )
            (tmp / "sitemap-teacher-sheets.xml").write_text(sitemap, encoding="utf-8")
            problems = tsr.check_invariants(tmp)
            self.assertTrue(any("ineligible PDF is listed" in p for p in problems), problems)

class SharedReleaseAndDateCorrections(unittest.TestCase):
    def _checkout(self):
        td = Path(tempfile.mkdtemp(prefix="ts-rel-"))
        for rel in ("scripts", "data/teacher-sheets", "assets/teacher-sheets"):
            shutil.copytree(ROOT / rel, td / rel, dirs_exist_ok=True)
        for page in (ROOT / "data/teacher-sheets/en").glob("*.json"):
            html_name = json.loads(page.read_text(encoding="utf-8"))["page"]
            shutil.copy2(ROOT / html_name, td / html_name)
            for lang in ("fr", "es", "ar", "it", "he"):
                src = ROOT / lang / html_name
                if src.exists():
                    (td / lang).mkdir(exist_ok=True)
                    shutil.copy2(src, td / lang / html_name)
        shutil.copy2(ROOT / "sitemap-teacher-sheets.xml", td / "sitemap-teacher-sheets.xml")
        return td

    def test_sheet_dates_do_not_use_source_override_or_jsonld_fallback(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        sample = json.loads((ROOT / "data/teacher-sheets/en/GLOBE_Program.json").read_text(encoding="utf-8"))
        sample["date_published"] = "January 1, 2027"
        sample["sources_checked"] = "January 1, 2027"
        published, modified = tsr.sheet_dates("GLOBE_Program.html", sample, "<html></html>")
        self.assertEqual(published, "October 16, 2026")
        self.assertEqual(modified, "December 29, 2026")

    def test_generator_dates_across_sheets(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("ts_v2", ROOT / "scripts/teacher-sheet-v2.py")
        ts_v2 = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ts_v2)
        dates = json.loads((ROOT / "data/teacher-sheets/publication-dates.json").read_text(encoding="utf-8"))["sheets"]
        for src in sorted((ROOT / "data/teacher-sheets/en").glob("*.json")):
            data = json.loads(src.read_text(encoding="utf-8"))
            html = (ROOT / data["page"]).read_text(encoding="utf-8")
            lr = ts_v2.learning_resource(data["page"], data, html)
            rec = dates[src.stem]
            self.assertEqual(lr["datePublished"], ts_v2.iso_date(rec["date_published"]), src.stem)
            self.assertEqual(lr["dateModified"], ts_v2.iso_date(rec["date_modified"]), src.stem)
            self.assertNotEqual(lr["datePublished"], ts_v2.iso_date(data["sources_checked"]))

    def test_planted_missing_datepublished_fails(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            html_path = td / "GLOBE_Program.html"
            html = html_path.read_text(encoding="utf-8")
            marker = '"@id": "https://www.savingplanets.com/GLOBE_Program.html#teacher-sheet"'
            start = html.find(marker)
            end = html.find("</script>", start)
            block = html[start:end].replace('"datePublished": "2026-10-16"', "", 1)
            html_path.write_text(html[:start] + block + html[end:], encoding="utf-8")
            problems = tsr.check_invariants(td)
            self.assertTrue(any("datePublished missing" in p or "datePublished" in p for p in problems), problems)
        finally:
            shutil.rmtree(td)

    def test_planted_translated_learning_resource_dates_fail(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            path = td / "fr/Posidonia_Meadows.html"
            html = path.read_text(encoding="utf-8")
            path.write_text(html.replace('"datePublished": "2026-10-13", "dateModified": "2026-12-30"',
                                         '"datePublished": "2026-12-31", "dateModified": "2026-12-31"', 1), encoding="utf-8")
            problems = tsr.check_invariants(td)
            self.assertTrue(any("Posidonia_Meadows: fr" in p and "date" in p for p in problems), problems)
        finally:
            shutil.rmtree(td)

    def test_planted_publication_date_changed_in_html_and_record_fails(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            dates_path = td / "data/teacher-sheets/publication-dates.json"
            dates = json.loads(dates_path.read_text(encoding="utf-8"))
            dates["sheets"]["GLOBE_Program"]["date_published"] = "January 1, 2027"
            dates_path.write_text(json.dumps(dates, indent=2) + "\n", encoding="utf-8")
            html_path = td / "GLOBE_Program.html"
            html_path.write_text(html_path.read_text(encoding="utf-8").replace("2026-10-16", "2027-01-01"), encoding="utf-8")
            problems = tsr.check_invariants(td)
            self.assertTrue(any("original publication date changed" in p for p in problems), problems)
        finally:
            shutil.rmtree(td)

    def test_deleted_globe_html_and_pdf_fail(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            (td / "GLOBE_Program.html").unlink()
            (td / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf").unlink()
            problems = tsr.check_invariants(td)
            self.assertTrue(any("missing HTML" in p or "missing PDF" in p for p in problems), problems)
        finally:
            shutil.rmtree(td)

    def test_generator_edit_unbinds_approval(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            gen = td / "scripts/teacher-sheet-v2.py"
            gen.write_text(gen.read_text(encoding="utf-8") + "\n# planted generator edit\n", encoding="utf-8")
            sample = json.loads((td / "data/teacher-sheets/en/GLOBE_Program.json").read_text(encoding="utf-8"))
            self.assertFalse(tsr.current_approval_bound(sample, td))
            problems = tsr.check_invariants(td)
            self.assertTrue(any("generator fingerprint" in p for p in problems), problems)
        finally:
            shutil.rmtree(td)

    def test_translation_edit_unbinds_approval(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            path = td / "data/teacher-sheets/es/Argo.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["lead"] = data.get("lead", "") + " planted translation edit"
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            sample = json.loads((td / "data/teacher-sheets/en/Argo.json").read_text(encoding="utf-8"))
            self.assertFalse(tsr.current_approval_bound(sample, td))
        finally:
            shutil.rmtree(td)

    def test_rewriting_pdf_and_source_hash_does_not_restore_reviewed(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        import hashlib
        td = self._checkout()
        try:
            pdf = td / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf"
            src = td / "data/teacher-sheets/en/GLOBE_Program.json"
            pdf.write_bytes(pdf.read_bytes() + b"\n%planted\n")
            data = json.loads(src.read_text(encoding="utf-8"))
            data["released_pdf_sha256"] = hashlib.sha256(pdf.read_bytes()).hexdigest()
            src.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "draft")
        finally:
            shutil.rmtree(td)

    def test_promote_rejects_arbitrary_seat_and_updates_all_records(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        import hashlib
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/GLOBE_Program.json"
            pdf = td / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf"
            data = json.loads(src.read_text(encoding="utf-8"))
            commit = "a" * 40
            approval = {
                "commit": commit,
                "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                "edition_sha256": tsr.edition_fingerprint(data),
                "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
                "generator_sha256": tsr.generator_fingerprint(td),
                "pdf_source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                "builder_go": {"seat": "Random Reviewer", "sha": commit, "verdict": "GO"},
                "independent_go": {"seat": "ChatGPT", "sha": commit, "verdict": "GO"},
            }
            with self.assertRaises(ValueError):
                tsr.promote_released_edition(src, pdf, approval, root=td)
            approval["builder_go"] = {"seat": "Chief of Staff", "sha": commit, "verdict": "NO-GO"}
            with self.assertRaises(ValueError):
                tsr.promote_released_edition(src, pdf, approval, root=td)
            approval["builder_go"] = {"seat": "Chief of Staff", "sha": commit, "verdict": "GO"}
            approval["independent_go"] = {"seat": "ChatGPT", "sha": "b" * 40, "verdict": "GO"}
            with self.assertRaises(ValueError):
                tsr.promote_released_edition(src, pdf, approval, root=td)
        finally:
            shutil.rmtree(td)

    def test_candidate_build_does_not_write_approval(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            before = json.loads((td / "data/teacher-sheets/en/GLOBE_Program.json").read_text(encoding="utf-8"))
            tsr.candidate_build(td, ["GLOBE_Program"])
            after = json.loads((td / "data/teacher-sheets/en/GLOBE_Program.json").read_text(encoding="utf-8"))
            self.assertEqual(after.get("released_pdf_sha256"), before.get("released_pdf_sha256"))
            self.assertTrue((td / "data/teacher-sheets/candidate-records.json").exists())
            der = json.loads((td / "data/teacher-sheets/derivatives.json").read_text(encoding="utf-8"))
            self.assertTrue(der.get("derivatives"))
        finally:
            shutil.rmtree(td)

    def test_manifest_write_preserves_hosts_and_receipts(self):
        man = json.loads((ROOT / "data/teacher-sheets/released-manifest.json").read_text(encoding="utf-8"))
        ocean = next(f for f in man["files"] if f["path"] == "assets/teacher-sheets/Ocean_Cleanup-teacher-sheet.pdf")
        hosts = {h.get("host") for h in ocean.get("hosts") or []}
        self.assertIn("Internet Archive", hosts)
        argo = next(f for f in man["files"] if f["path"] == "assets/teacher-sheets/Argo-teacher-sheet.pdf")
        self.assertTrue(any(h.get("host") == "Zenodo" and h.get("listing_url") for h in argo.get("hosts") or []))

    def test_identical_approved_edition_is_recognized(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        info = tsr.recognize_identical_approved_editions(ROOT)
        recognized = {row["sheet"] for row in info["recognized"]}
        drafts = {row["sheet"] for row in info["drafts"]}
        self.assertIn("Argo", recognized)
        self.assertIn("Hawaii_Wildlife_Fund", drafts)
        self.assertIn("Copernicus_Marine", drafts)

    def _write_text_pdf(self, path, text):
        safe = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        stream = f"BT /F1 12 Tf 72 720 Td ({safe}) Tj ET".encode("latin-1", "replace")
        objects = [
            b"1 0 obj<< /Type /Catalog /Pages 2 0 R >>endobj\n",
            b"2 0 obj<< /Type /Pages /Kids [3 0 R] /Count 1 >>endobj\n",
            b"3 0 obj<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>endobj\n",
            b"4 0 obj<< /Length %d >>stream\n" % len(stream) + stream + b"\nendstream endobj\n",
            b"5 0 obj<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>endobj\n",
        ]
        out = bytearray(b"%PDF-1.4\n")
        offsets = [0]
        for obj in objects:
            offsets.append(len(out))
            out.extend(obj)
        xref = len(out)
        out.extend(f"xref\n0 {len(offsets)}\n".encode())
        out.extend(b"0000000000 65535 f \n")
        for off in offsets[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode())
        out.extend(f"trailer<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
        Path(path).write_bytes(out)

    def test_release_lifecycle_updates_public_outputs_and_manifest(self):
        import hashlib
        import importlib.util
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        cwd = Path.cwd()
        try:
            src = td / "data/teacher-sheets/en/GLOBE_Program.json"
            pdf = td / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf"
            data = json.loads(src.read_text(encoding="utf-8"))
            before_pdf = pdf.read_bytes()
            import os
            os.chdir(td)
            sys.path.insert(0, str(td / "scripts"))
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "reviewed")
            data["lead"] = data["lead"] + " Material revision for the release lifecycle."
            data["sources_checked"] = "January 2, 2027"
            history = list(data.get("review_history") or [])
            history.append({"version": data.get("version"), "who": "Earlier approval", "date": data["review"]["founder"]["date"], "notes": "Kept only as history."})
            data["review_history"] = history
            data["version"] = "2.2"
            src.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            changed = json.loads(src.read_text(encoding="utf-8"))
            self.assertFalse(tsr.current_review_claim(changed, td, pdf))
            spec = importlib.util.spec_from_file_location("ts_v2_life", Path("scripts/teacher-sheet-v2.py"))
            ts_v2 = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ts_v2)
            self.assertIn("kept only as history", ts_v2.review_status(changed))
            self.assertIn("not cleared", ts_v2.review_rows(changed)[1][3])
            changed["review"] = {
                "edition_sha256": tsr.edition_fingerprint(changed),
                "fact_check": {"date": "January 2, 2027", "who": "Lifecycle fixture review"},
                "curriculum": {"date": "January 2, 2027", "who": "Lifecycle fixture review"},
                "founder": {"date": "January 2, 2027", "who": "Lifecycle fixture review"},
            }
            src.write_text(json.dumps(changed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            final = json.loads(src.read_text(encoding="utf-8"))
            self.assertTrue(tsr.current_review_claim(final, td, pdf))
            stamp = ts_v2.review_status(final)
            self.assertIn("January 2, 2027", stamp)
            self.assertNotIn("December 29, 2026", stamp)
            self.assertIn("January 2, 2027", ts_v2.review_rows(final)[1][2])
            self._write_text_pdf(pdf, "Current edition review January 2, 2027")
            self.assertNotEqual(pdf.read_bytes(), before_pdf)
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "draft")
            head = "c" * 40
            approval = {
                "commit": head,
                "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                "edition_sha256": tsr.edition_fingerprint(final),
                "reviewed_edition_sha256": tsr.edition_fingerprint(final),
                "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
                "content_sha256": tsr.pdf_content_sha256(pdf),
                "generator_sha256": tsr.generator_fingerprint(td),
                "translation_sha256": tsr.translation_fingerprint("GLOBE_Program", td),
                "pdf_source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                "builder_go": {"seat": "Chief of Staff", "sha": head, "verdict": "GO"},
                "independent_go": {"seat": "ChatGPT", "sha": head, "verdict": "GO"},
                "rebind_current_edition": True,
            }
            tsr.promote_released_edition(src, pdf, approval, root=td)
            promoted = json.loads(src.read_text(encoding="utf-8"))
            man = json.loads((td / "data/teacher-sheets/released-manifest.json").read_text(encoding="utf-8"))
            row = next(item for item in man["files"] if item["path"] == "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf")
            self.assertEqual(row["sha256"], approval["pdf_sha256"])
            self.assertEqual(row["content_sha256"], tsr.pdf_content_sha256(pdf))
            self.assertEqual(row["lifecycle"], "release_ready")
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "reviewed")
            self.assertTrue(tsr.pdf_sitemap_eligible(str(pdf)))
            self.assertIn("January 2, 2027", ts_v2.review_status(promoted))
            pdf_text = tsr.pdf_plain_text(pdf)
            self.assertIn("January 2, 2027", pdf_text)
            self.assertNotIn("Current edition is not cleared", pdf_text)
            if (ROOT / "docs/tes").exists():
                shutil.copytree(ROOT / "docs/tes", td / "docs/tes", dirs_exist_ok=True)
            verify = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_manifest.py"), "--verify", "--sheet", "GLOBE_Program", "--root", str(td)],
                capture_output=True, text=True)
            self.assertEqual(verify.returncode, 0, verify.stdout + verify.stderr)
            hub = ts_v2.hub_block()
            self.assertIn("GLOBE_Program.html", hub)
        finally:
            import os
            os.chdir(cwd)
            shutil.rmtree(td)

    def test_failed_promotion_leaves_release_records_unchanged(self):
        import hashlib
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/GLOBE_Program.json"
            pdf = td / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf"
            before = {
                "source": src.read_bytes(),
                "bindings": (td / "data/teacher-sheets/release-bindings.json").read_bytes(),
                "manifest": (td / "data/teacher-sheets/released-manifest.json").read_bytes(),
                "derivatives": (td / "data/teacher-sheets/derivatives.json").read_bytes(),
            }
            data = json.loads(src.read_text(encoding="utf-8"))
            head = "d" * 40
            approval = {
                "commit": head,
                "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                "edition_sha256": tsr.edition_fingerprint(data),
                "pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
                "generator_sha256": tsr.generator_fingerprint(td),
                "translation_sha256": tsr.translation_fingerprint("GLOBE_Program", td),
                "content_sha256": "0" * 64,
                "pdf_source_sha256": hashlib.sha256(src.read_bytes()).hexdigest(),
                "builder_go": {"seat": "Chief of Staff", "sha": head, "verdict": "GO"},
                "independent_go": {"seat": "ChatGPT", "sha": head, "verdict": "GO"},
            }
            with self.assertRaises(ValueError):
                tsr.promote_released_edition(src, pdf, approval, root=td)
            self.assertEqual(src.read_bytes(), before["source"])
            self.assertEqual((td / "data/teacher-sheets/release-bindings.json").read_bytes(), before["bindings"])
            self.assertEqual((td / "data/teacher-sheets/released-manifest.json").read_bytes(), before["manifest"])
            self.assertEqual((td / "data/teacher-sheets/derivatives.json").read_bytes(), before["derivatives"])
        finally:
            shutil.rmtree(td)

    def test_translation_drift_stays_ineligible_and_cannot_rebind(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            path = td / "data/teacher-sheets/es/Global_Fishing_Watch.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["lead"] = data.get("lead", "") + " planted translation drift"
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            pdf = td / "assets/teacher-sheets/Global_Fishing_Watch-teacher-sheet.pdf"
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "draft")
            result = tsr.rebind_identical_approved_editions(td)
            self.assertNotIn("Global_Fishing_Watch", result["rebound"])
            self.assertTrue(any(row["sheet"] == "Global_Fishing_Watch" and "translation drift" in row["reason"] for row in result["skipped"]))
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "draft")
            sample = json.loads((td / "data/teacher-sheets/en/Global_Fishing_Watch.json").read_text(encoding="utf-8"))
            self.assertFalse(tsr.current_approval_bound(sample, td))
        finally:
            shutil.rmtree(td)

    def test_generator_drift_stays_ineligible_until_equivalent_migration(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            gen = td / "scripts/teacher-sheet-v2.py"
            gen.write_text(gen.read_text(encoding="utf-8") + "\n# planted generator edit\n", encoding="utf-8")
            pdf = td / "assets/teacher-sheets/GLOBE_Program-teacher-sheet.pdf"
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "draft")
            refused = tsr.rebind_identical_approved_editions(td)
            self.assertNotIn("GLOBE_Program", refused["rebound"])
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "draft")
            migrated = tsr.rebind_identical_approved_editions(td, equivalent_generator_migration=True)
            self.assertIn("GLOBE_Program", migrated["rebound"])
            self.assertEqual(tsr.pdf_release_state(str(pdf)), "reviewed")
        finally:
            shutil.rmtree(td)

    def test_missing_baseline_locale_learning_resource_date_and_sitemap_fail(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        plants = []
        td = self._checkout()
        try:
            (td / "data/teacher-sheets/original-publication-baseline.json").unlink()
            plants.append(("baseline", tsr.check_invariants(td)))
        finally:
            shutil.rmtree(td)
        td = self._checkout()
        try:
            (td / "fr/Posidonia_Meadows.html").unlink()
            plants.append(("locale", tsr.check_invariants(td)))
        finally:
            shutil.rmtree(td)
        td = self._checkout()
        try:
            html_path = td / "ar/Posidonia_Meadows.html"
            html = html_path.read_text(encoding="utf-8")
            marker = '"@type": "LearningResource"'
            start = html.find(marker)
            self.assertGreater(start, 0)
            end = html.find("</script>", start)
            block = html[start:end].replace('"dateModified": "2026-12-30"', "", 1)
            html_path.write_text(html[:start] + block + html[end:], encoding="utf-8")
            plants.append(("lr", tsr.check_invariants(td)))
        finally:
            shutil.rmtree(td)
        td = self._checkout()
        try:
            (td / "sitemap-teacher-sheets.xml").unlink()
            plants.append(("sitemap", tsr.check_invariants(td)))
        finally:
            shutil.rmtree(td)
        self.assertTrue(any("original-publication-baseline.json is missing" in p for p in plants[0][1]), plants[0][1])
        self.assertTrue(any("missing fr topic page" in p for p in plants[1][1]), plants[1][1])
        self.assertTrue(any("LearningResource dates missing" in p or "LearningResource dateModified" in p for p in plants[2][1]), plants[2][1])
        self.assertTrue(any("sitemap-teacher-sheets.xml is missing" in p for p in plants[3][1]), plants[3][1])

    def _plant_wrong_phrase(self, sheet, phrase):
        td = self._checkout()
        src = td / "data/teacher-sheets/en" / f"{sheet}.json"
        data = json.loads(src.read_text(encoding="utf-8"))
        data["lead"] = data.get("lead", "") + " " + phrase
        src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        env = dict(**{k: v for k, v in __import__("os").environ.items()})
        env["INTEGRITY_BASELINE_LEDGER"] = str(ROOT / "data/teacher-sheets/corrections-ledger.json")
        proc = subprocess.run(
            [sys.executable, str(td / "scripts/teacher_sheet_numbers_check.py"), "--strict",
             "--root", str(td), "--sheet", sheet],
            capture_output=True, text=True, env=env)
        shutil.rmtree(td)
        return proc

    def test_planted_crf_unrounded_cube_removed_fails(self):
        proc = self._plant_wrong_phrase(
            "Coral_Restoration_Foundation",
            "0.65 × 0.65 × 0.65 = 0.275, so about 27 percent",
        )
        self.assertNotEqual(proc.returncode, 0, proc.stdout[-1500:])
        self.assertIn("CRF-001", proc.stdout)

    def test_planted_gfw_scope_drift_fails(self):
        proc = self._plant_wrong_phrase(
            "Global_Fishing_Watch",
            "72 to 76 percent of all fishing vessels are illegal today",
        )
        self.assertNotEqual(proc.returncode, 0, proc.stdout[-1500:])
        self.assertIn("AMD-GFW-001", proc.stdout)

    def test_planted_icc_reference_threshold_as_exact_average_fails(self):
        proc = self._plant_wrong_phrase(
            "International_Coastal_Cleanup",
            "21 pounds per volunteer is the exact average",
        )
        self.assertNotEqual(proc.returncode, 0, proc.stdout[-1500:])
        self.assertIn("AMD-ICC-001", proc.stdout)

    def test_rebind_identical_does_not_approve_changed_pdfs(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        import teacher_sheet_release as tsr
        td = self._checkout()
        try:
            before = json.loads((td / "data/teacher-sheets/en/Copernicus_Marine.json").read_text(encoding="utf-8"))
            result = tsr.rebind_identical_approved_editions(td)
            self.assertIn("Argo", result["rebound"])
            self.assertNotIn("Copernicus_Marine", result["rebound"])
            self.assertNotIn("Hawaii_Wildlife_Fund", result["rebound"])
            after = json.loads((td / "data/teacher-sheets/en/Copernicus_Marine.json").read_text(encoding="utf-8"))
            self.assertEqual(after.get("released_pdf_sha256"), before.get("released_pdf_sha256"))
            self.assertEqual(tsr.pdf_release_state(str(td / "assets/teacher-sheets/Copernicus_Marine-teacher-sheet.pdf")), "draft")
        finally:
            shutil.rmtree(td)

    def test_every_ledger_entry_has_a_planted_test(self):
        teacher = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        site = json.loads((ROOT / "data/corrections-ledger.json").read_text(encoding="utf-8"))
        missing = []
        loader = unittest.TestLoader()
        suite_names = set()
        for case in (OverlayCannotWin, PlantedStaleValueFails, NumbersCheckFalsePositives, LocalizedEditions, ReleaseHashAndDateIntegrity, SharedReleaseAndDateCorrections):
            suite_names.update(loader.getTestCaseNames(case))
        required_ids = {
            "SHEETS-001a", "SHEETS-001b", "SHEETS-001c", "SHEETS-001d", "SHEETS-001e", "SHEETS-001f",
            "SURF-001", "CRF-001", "PAPA-001-B", "AMD-PHY-001", "AMD-COP-002", "AMD-CRW-001",
            "AMD-HMS-001", "AMD-TSU-001", "AMD-HWF-002", "AMD-BV-001", "AMD-CABO-001", "AMD-KELP-001",
            "AMD-PAPA-002", "AMD-WEBB-001", "AMD-GFW-001", "AMD-ICC-001", "Z8-WHALES-001", "Z8-PHY-001",
            "Z8-COP-001", "Z8-SARG-001", "Z8-WEBB-001",
        }
        found_ids = {entry["id"] for entry in teacher["entries"]}
        self.assertTrue(required_ids <= found_ids, sorted(required_ids - found_ids))
        for entry in teacher["entries"] + site["entries"]:
            named = entry.get("planted_error_test") or entry.get("regression_test") or entry.get("test")
            has_patterns = bool(entry.get("wrong_patterns") or entry.get("fixed_patterns"))
            if named:
                method = str(named).rsplit(".", 1)[-1].rsplit("::", 1)[-1]
                script = None
                for token in str(named).replace("python3", " ").split():
                    if token.endswith(".py") and (ROOT / token).exists():
                        script = token
                        break
                if method not in suite_names and script is None:
                    missing.append(entry["id"])
            elif entry["id"] in {"CRF-001", "AMD-GFW-001", "AMD-ICC-001"} or not has_patterns:
                missing.append(entry["id"])
        self.assertEqual(missing, [])

    def test_planted_wrong_value_fails_for_each_teacher_sheet_entry(self):
        ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        sys.path.insert(0, str(ROOT / "scripts"))
        from teacher_sheet_numbers_check import ledger_hits, Copy
        for entry in ledger["entries"]:
            patterns = entry.get("wrong_patterns") or []
            if not patterns:
                src = (ROOT / "data/teacher-sheets/en" / f"{entry['sheet']}.json").read_text(encoding="utf-8")
                for pat in entry.get("fixed_patterns") or []:
                    self.assertRegex(src, pat)
                continue
            plant = None
            re_mod = __import__("re")
            for pat in patterns:
                try:
                    compiled = re_mod.compile(pat, re_mod.I)
                except re_mod.error:
                    continue
                literal = []
                i = 0
                raw = re_mod.sub(r"(?<!\\)[()]", "", pat)
                while i < len(raw):
                    if raw[i] == "\\" and i + 1 < len(raw):
                        literal.append(raw[i + 1]); i += 2; continue
                    if raw[i] == "[":
                        j = raw.find("]", i + 1)
                        if j > i:
                            literal.append(raw[i + 1]); i = j + 1; continue
                    if raw[i] in "^$*+?{}|":
                        i += 1; continue
                    literal.append(raw[i]); i += 1
                literal = "".join(literal)
                for cand in (entry.get("wrong_value"), pat, literal):
                    if cand and compiled.search(str(cand)):
                        plant = str(cand)
                        break
                if plant:
                    break
            self.assertTrue(plant, entry["id"])
            copy = Copy(entry["sheet"], "planted", "text", "planted.json", plant)
            rows = ledger_hits(entry, [copy])
            self.assertTrue(rows and rows[0]["state"] == "wrong value present", entry["id"])

    def test_closed_correction_regression_fails(self):
        td = Path(tempfile.mkdtemp(prefix="ts-closed-"))
        try:
            for rel in ("scripts", "data/teacher-sheets", "assets/teacher-sheets", "docs/tes"):
                shutil.copytree(ROOT / rel, td / rel, dirs_exist_ok=True)
            (td / "data").mkdir(exist_ok=True)
            if (ROOT / "data/corrections-ledger.json").exists():
                shutil.copy2(ROOT / "data/corrections-ledger.json", td / "data/corrections-ledger.json")
            for page in (ROOT / "data/teacher-sheets/en").glob("*.json"):
                html_name = json.loads(page.read_text(encoding="utf-8"))["page"]
                if (ROOT / html_name).exists():
                    shutil.copy2(ROOT / html_name, td / html_name)
            src = td / "data/teacher-sheets/en/Mote_Marine_Laboratory.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["lead"] = data.get("lead", "") + " four draws do not have to show it"
            # Use a known closed MOTE pattern if present; otherwise plant TOC closed phrase.
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            ocean = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(ocean.read_text(encoding="utf-8"))
            data["lead"] = data.get("lead", "") + " about 56 percent of the total catch came in 2025"
            ocean.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            for rel in ("index.html", "Amazing_Facts.html", "Myth_or_Fact_Arcade.html", "Ways_to_Help.html",
                        "Solutions.html", "Oceans.html", "Search.html", "World_Map.html"):
                if (ROOT / rel).exists():
                    shutil.copy2(ROOT / rel, td / rel)
            for lang in ("ar", "es", "fr", "it", "he"):
                src = ROOT / lang / "Ocean_Cleanup.html"
                if src.exists():
                    (td / lang).mkdir(exist_ok=True)
                    shutil.copy2(src, td / lang / "Ocean_Cleanup.html")
            if (ROOT / "assets/data/export").exists():
                shutil.copytree(ROOT / "assets/data/export", td / "assets/data/export", dirs_exist_ok=True)
            if (ROOT / "i18n").exists():
                shutil.copytree(ROOT / "i18n", td / "i18n", dirs_exist_ok=True)
            env = dict(**{k: v for k, v in __import__("os").environ.items()})
            env["INTEGRITY_BASELINE_LEDGER"] = str(ROOT / "data/teacher-sheets/corrections-ledger.json")
            proc = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_numbers_check.py"), "--strict", "--root", str(td)],
                capture_output=True, text=True, env=env)
            self.assertNotEqual(proc.returncode, 0, proc.stdout[-1500:])
            self.assertIn("regression of a closed correction TOC-001", proc.stdout)
        finally:
            shutil.rmtree(td)

    def test_phoenix_wording_preserved(self):
        html = (ROOT / "Phoenix_Islands_Protected_Area.html").read_text(encoding="utf-8")
        self.assertIn("November 2021", html)
        self.assertIn("November 15, 2021", html)
        self.assertIn("commercial fishing was back by 2022", html)


if __name__ == "__main__":
    unittest.main()

