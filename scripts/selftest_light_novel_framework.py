#!/usr/bin/env python3
from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
from contextlib import nullcontext
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STARTER = ROOT / "skills" / "forge-light-novels" / "assets" / "starter" / "novel.json"
CREATE = ROOT / "scripts" / "create_light_novel_project.py"
AUDIT = ROOT / "scripts" / "audit_wscvn_story_prose.py"
VOICE = ROOT / "scripts" / "report_character_voice.py"
PROSE = ROOT / "scripts" / "report_prose_polish.py"
MOMENTUM = ROOT / "scripts" / "report_chapter_momentum.py"
BRIEFS = ROOT / "scripts" / "make_imagegen_illustration_briefs.py"
SERIES = ROOT / "scripts" / "build_series_bible.py"
RELEASE = ROOT / "scripts" / "build_novel_release.py"
VALIDATOR_PATH = ROOT / "skills" / "forge-light-novels" / "scripts" / "check_light_novel_project.py"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Exercise the reusable light novel framework end to end.")
    parser.add_argument("--keep-dir", type=Path, help="Keep the complete release fixture at this path")
    return parser.parse_args()


def load_validator():
    spec = importlib.util.spec_from_file_location("light_novel_validator", VALIDATOR_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load light novel validator")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def expect(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def joined_manuscript_hash(files: list[Path]) -> str:
    digest = hashlib.sha256()
    for path in sorted(files):
        digest.update(path.name.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def finish_placeholders(value):
    if isinstance(value, dict):
        return {key: finish_placeholders(child) for key, child in value.items()}
    if isinstance(value, list):
        return [finish_placeholders(child) for child in value]
    if isinstance(value, str) and ("TODO" in value or "__" in value):
        return "A finished, concrete production detail grounded in this story"
    return value


def story_manifest() -> dict:
    manifest = finish_placeholders(json.loads(STARTER.read_text(encoding="utf-8")))
    manifest["schema_version"] = 2
    manifest["stage"] = "concept"
    manifest["identity"] = {
        "slug": "last-tea-home",
        "title": "The Last Tea Home",
        "format": "short-light-novel",
        "audience": "Readers who enjoy cozy mysteries with honest grief and relationship comedy",
        "genres": ["cozy mystery", "relationship comedy"],
        "point_of_view": "Close third through Mara",
        "tense": "Past tense",
        "target_words": 1_000,
        "one_sentence_promise": "A missed train turns one borrowed key into a funny, tender inheritance mystery.",
    }
    manifest["development"]["selection_reason"] = (
        "The key and station deadline externalize control, inheritance, and chosen responsibility."
    )
    manifest["creative_contract"].update(
        {
            "hook": "A station locker returns a parcel in a dead sister's handwriting.",
            "emotional_question": "Can Mara share grief without losing the rituals that keep her sister present?",
            "thematic_argument": "An inheritance survives by becoming a responsibility someone else may change.",
            "comic_or_dramatic_engine": "Tea-shop etiquette keeps colliding with impossible station rules.",
            "ending_aftertaste": "Warm cardamom reaches a cold platform as the first train arrives.",
            "signature_question": "Why did a railway ghost insist on perfect tea-shop manners?",
        }
    )
    cast_ids = ("protagonist", "foil")
    manifest["cast"][0]["name"] = "Mara Vale"
    manifest["cast"][1]["name"] = "Teo March"
    for character in manifest["cast"]:
        character["voice"]["sample_required"] = True
    relationship = manifest["relationships"][0]
    relationship["characters"] = list(cast_ids)
    relationship["status_flips"] = [
        {"scene_id": "scene-02", "change": "Mara lets Teo choose which promise they investigate first"}
    ]

    base_scene = manifest["scenes"][0]
    scenes = []
    for index in range(1, 4):
        scene = copy.deepcopy(base_scene)
        scene["id"] = f"scene-0{index}"
        scene["chapter_id"] = "chapter-01"
        scene["pov"] = "protagonist"
        scene["participants"] = list(cast_ids)
        scene["because_of"] = "opening" if index == 1 else f"scene-0{index - 1}"
        scene["entering_state"] = f"Mara protects rule number {index} as a private ritual"
        scene["exit_state"] = f"Mara shares rule number {index} as a chosen responsibility"
        scene["word_target"] = 90
        scene["setup_ids"] = []
        scene["payoff_ids"] = []
        scenes.append(scene)
    manifest["scenes"] = scenes
    manifest["chapters"] = [
        {
            "id": "chapter-01",
            "title": "The Train That Left",
            "dramatic_job": "Turn an overdue key into a shared inheritance decision",
            "entering_state": "Mara is leaving and Teo is borrowing",
            "exit_change": "Mara stays and Teo becomes responsible",
            "opening_hook": "A key arrives in a teacup five minutes before departure",
            "closing_pull": "The reopened kiosk receives a parcel for tomorrow",
            "scene_ids": [scene["id"] for scene in scenes],
        }
    ]
    manifest["setups"] = []
    manifest["motifs"] = []
    manifest["genre_profile"].update(
        {
            "module": "custom",
            "primary_pleasure": "A warm relationship mystery solved through practical acts of care",
            "secondary_pleasures": ["Railway ritual comedy", "A precise magical object mystery"],
            "reader_expectations": [
                "The key changes meaning through use",
                "Mara and Teo earn a warmer working rhythm",
                "The mystery resolves emotionally as well as mechanically",
            ],
            "freshness_move": "Station regulations become a love language without turning the station into a generic magic shop",
            "forbidden_shortcuts": ["No literal ghost explains every strange event"],
            "module_checks": [
                {
                    "id": f"custom-pleasure-0{index}",
                    "expectation": expectation,
                    "planned_delivery": delivery,
                    "payoff_scene": f"scene-0{index}",
                }
                for index, (expectation, delivery) in enumerate(
                    (
                        ("A concrete mystery hook", "The parcel carries impossible fresh evidence"),
                        ("Relationship chemistry changes", "Teo gains permission to question the caretaker"),
                        ("A complete emotional landing", "Mara gives away control of the dawn shift"),
                    ),
                    start=1,
                )
            ],
        }
    )
    manifest["series"].update(
        {
            "mode": "series",
            "series_id": "platform-promises",
            "volume_number": 1,
            "series_promise": "Each volume resolves one impossible station promise through an evolving found family",
            "volume_promise": "Mara decides whether Teo may inherit responsibility for the kiosk",
            "character_arc_position": "Mara moves from guarded ritual keeper to a leader willing to share authority",
            "canon": [
                {
                    "id": "brass-key-rule",
                    "statement": "The brass kiosk key opens only compartments attached to broken promises",
                }
            ],
            "future_hooks": ["A new parcel arrives for a passenger who has not been born"],
        }
    )
    manifest["delight"] = {
        "signature_moments": [
            {
                "id": "delight-01",
                "chapter_id": "chapter-01",
                "scene_id": "scene-02",
                "type": "Humor turning into secret tenderness",
                "setup": "Teo invents etiquette whenever he is afraid",
                "delivery": "The skeptical caretaker corrects Teo's ghost greeting",
                "reader_effect": "A laugh releases tension before the personal reveal",
                "only_here_reason": "Railway bureaucracy and tea hospitality collide in this relationship",
            }
        ],
        "rhythm": [
            {
                "scene_id": scene_id,
                "tension": vector[0],
                "warmth": vector[1],
                "humor": vector[2],
                "wonder": vector[3],
                "dominant_beat": beat,
                "reader_effect": effect,
                "entry_hook": hook,
                "exit_pull": pull,
            }
            for scene_id, vector, beat, effect, hook, pull in (
                ("scene-01", (3, 1, 3, 2), "Impossible arrival", "Curiosity with social unease", "The key sweats in a cup", "The train leaves without them"),
                ("scene-02", (4, 2, 4, 3), "Comic interrogation", "A laugh sharpens the mystery", "The caretaker knows the ritual", "A second compartment opens"),
                ("scene-03", (2, 5, 2, 4), "Earned handoff", "Tender relief and forward appetite", "The message refuses farewell", "Tomorrow's parcel waits"),
            )
        ],
    }
    manifest["illustration_bible"]["moments"][0]["scene_id"] = "scene-01"
    manifest["illustration_bible"]["moments"][1]["scene_id"] = "scene-02"
    manifest["illustration_bible"]["moments"][0]["continuity_refs"] = ["protagonist", "foil", "location-01"]
    manifest["illustration_bible"]["moments"][1]["continuity_refs"] = ["protagonist", "foil", "prop-01"]
    manifest["publication"].update(
        {
            "author": "Framework Test Author",
            "subtitle": "A Platform Promises Story",
            "rights": "Copyright framework test fixture; not for commercial release",
            "identifier": "last-tea-home-test-edition-1",
            "cover_copy": "One overdue key, one missed train, and one promise that refuses to stay buried.",
            "front_matter": ["Framework publication fixture. This is deliberately not a commercial edition."],
            "back_matter": ["Series note: another impossible parcel is waiting on the platform."],
        }
    )
    quality = manifest["quality"]
    quality.update(
        {
            "minimum_premise_candidates": 3,
            "minimum_scenes": 3,
            "minimum_setups": 0,
            "minimum_motifs": 0,
            "minimum_scene_words": 45,
            "maximum_scene_words": 400,
            "minimum_draft_completion_ratio": 0.2,
            "minimum_reader_tests": 2,
            "minimum_general_reader_tests": 1,
            "minimum_target_reader_tests": 1,
            "minimum_genre_reader_tests": 0,
            "minimum_revision_ledger_entries": 3,
            "minimum_signature_moments_per_chapter": 1,
            "maximum_flat_rhythm_run": 2,
            "minimum_voice_samples_per_character": 2,
            "minimum_illustration_moments": 2,
        }
    )
    required_passes = {
        "developmental",
        "scene-causality",
        "character-voice",
        "comedy-tone",
        "chemistry-delight",
        "continuity-payoff",
        "line-prose",
        "read-aloud",
        "publication-polish",
    }
    manifest["editorial"]["passes"] = [
        {
            "id": pass_id,
            "status": "complete",
            "reviewer": f"{pass_id} editor",
            "evidence": ["scene-01 establishes pressure", "scene-03 verifies changed behavior"],
            "changes": [f"Revised {pass_id} evidence and verified the final scene"],
        }
        for pass_id in sorted(required_passes)
    ]
    categories = {
        "premise-promise",
        "causal-structure",
        "character-change",
        "relationship-dynamics",
        "scene-turns",
        "dialogue-voice",
        "prose-rhythm",
        "comedy-tone",
        "setup-payoff",
        "ending-impact",
        "delight-signature",
        "chapter-momentum",
        "genre-satisfaction",
        "presentation-polish",
        "series-continuity",
    }
    manifest["editorial"]["scorecard"] = [
        {
            "category": category,
            "score": 4,
            "evidence": ["scene-01 creates a specific promise", "scene-03 delivers changed behavior"],
            "remaining_risk": "The compressed fixture is less nuanced than a release manuscript.",
        }
        for category in sorted(categories)
    ]
    manifest["editorial"]["revision_ledger"] = [
        {
            "id": f"revision-{index}",
            "severity": "major" if index == 1 else "minor",
            "status": "resolved",
            "issue": f"Scene evidence issue number {index} weakened the intended reader experience",
            "evidence": f"scene-0{index} contained the diagnosed issue",
            "action": f"Revised scene-0{index} with a concrete causal response",
            "verification": f"Read scene-0{index} against its outline card after revision",
        }
        for index in range(1, 4)
    ]
    return manifest


MANUSCRIPT = """# The Train That Left

<!-- scene: scene-01 -->

<!-- voice: protagonist -->
Mara counted the key's teeth twice. “Objects do not become innocent because you put them in a teacup.”

Cardamom steam pressed against the locked kiosk shutter while Teo rehearsed an apology with the dignity of a stationmaster. The last train indicator blinked twice. He admitted the key had opened a locker, but the parcel inside carried her sister's handwriting. Mara checked the minute hand, checked his face, and stopped pretending the object was merely overdue. She let the train leave without them, listening until its rails became a thin silver complaint.

<!-- voice: foil -->
Teo raised both hands. “For the record, the cup was an emergency reliquary, not an attempt at camouflage.”

<!-- scene: scene-02 -->

<!-- voice: protagonist -->
Mara faced the caretaker. “Please deny the impossible part in chronological order. It will save us time.”

Emergency light flattened the locker corridor into copper and gray. The caretaker denied remembering any parcel, then corrected Teo's method for greeting a railway ghost. Mara nearly laughed until she saw a wet clove-colored ring on the old wrapping. The kiosk cup had made it tonight. She asked which promise the caretaker had avoided. His keys rattled once before he showed them a hidden compartment beneath the dead timetable.

<!-- voice: foil -->
Teo bowed to the locker. “Honored passenger, we apologize for the delay and for the absence of biscuits.”

<!-- scene: scene-03 -->

The message asked for no farewell. It asked Mara to teach Teo the family recipe before precision turned into loneliness. Maintenance lamps warmed the platform as she read the request aloud. Teo did not offer a joke or reach for the key. Mara placed it in his palm and named the dawn shift. His first shared pot was ferociously strong. They opened the shutter anyway, and cardamom steam crossed the tracks as the orange morning train arrived. Behind them, the hidden compartment clicked and delivered a parcel dated tomorrow.
"""


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, check=False)


def make_fixture_art(path: Path, title: str, color: tuple[int, int, int]) -> None:
    from PIL import Image, ImageDraw

    image = Image.new("RGB", (900, 1200), color)
    draw = ImageDraw.Draw(image)
    draw.rectangle((55, 55, 845, 1145), outline=(242, 225, 183), width=10)
    draw.text((90, 100), title, fill=(255, 255, 255))
    draw.text((90, 1080), "IMAGEGEN PIPELINE TEST FIXTURE", fill=(242, 225, 183))
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path)


def exercise(root: Path) -> Path:
    validator = load_validator()
    result = run(
        [
            sys.executable,
            str(CREATE),
            "last-tea-home",
            "--title",
            "The Last Tea Home",
            "--destination",
            str(root / "novels"),
            "--genre-profile",
            "cozy-comedy",
            "--series-id",
            "platform-promises",
        ]
    )
    expect(result.returncode == 0, f"Project creator failed: {result.stdout}")
    project = root / "novels" / "last-tea-home"
    scaffold = validator.run_check(project / "novel.json", "concept")
    expect(not scaffold["ok"], "Untouched scaffold must fail the concept gate")
    yaml_create = run(
        [
            sys.executable,
            str(CREATE),
            "yaml-proof",
            "--destination",
            str(root / "yaml-novels"),
            "--manifest-format",
            "yaml",
            "--genre-profile",
            "mystery",
        ]
    )
    yaml_manifest = root / "yaml-novels" / "yaml-proof" / "novel.yaml"
    expect(yaml_create.returncode == 0 and yaml_manifest.is_file(), f"YAML creator failed: {yaml_create.stdout}")
    expect(not validator.run_check(yaml_manifest, "concept")["ok"], "Untouched YAML scaffold must fail normally")

    manifest = story_manifest()
    manifest_path = project / "novel.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    concept = validator.run_check(manifest_path, "concept")
    expect(concept["ok"], f"Concept fixture failed: {concept['errors']}")

    manifest["stage"] = "outline"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    outline = validator.run_check(manifest_path, "outline")
    expect(outline["ok"], f"Outline fixture failed: {outline['errors']}")

    broken = copy.deepcopy(manifest)
    broken["delight"]["signature_moments"] = []
    expect(not validator.run_check(write_case(project, broken, "missing-delight.json"), "outline")["ok"], "Missing delight must fail")
    broken = copy.deepcopy(manifest)
    broken["delight"]["rhythm"] = [
        {**item, "tension": 2, "warmth": 2, "humor": 2, "wonder": 2} for item in broken["delight"]["rhythm"]
    ]
    flat = validator.run_check(write_case(project, broken, "flat-rhythm.json"), "outline")
    expect(any("flat run" in error for error in flat["errors"]), "Flat emotional rhythm must be reported")
    broken = copy.deepcopy(manifest)
    broken["illustration_bible"]["moments"][0]["source_method"] = "programmatic-placeholder"
    provenance = validator.run_check(write_case(project, broken, "wrong-art-source.json"), "outline")
    expect(any("source_method must be imagegen" in error for error in provenance["errors"]), "Non-ImageGen art must fail")

    manuscript_path = project / "manuscript" / "chapter-01.md"
    manuscript_path.write_text(MANUSCRIPT, encoding="utf-8")
    manifest["stage"] = "draft"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    draft = validator.run_check(manifest_path, "draft")
    expect(draft["ok"], f"Draft fixture failed: {draft['errors']}")

    duplicate = " The exact same explanatory sentence should never be copied into another scene because it creates obvious filler."
    manuscript_path.write_text(MANUSCRIPT.replace("<!-- scene: scene-02 -->", duplicate + "\n\n<!-- scene: scene-02 -->" + duplicate), encoding="utf-8")
    repeated = validator.run_check(manifest_path, "draft")
    expect(any("repeated" in error.lower() for error in repeated["errors"]), "Repeated prose must fail")
    manuscript_path.write_text(MANUSCRIPT, encoding="utf-8")

    for script in (VOICE, PROSE, MOMENTUM):
        generated = run([sys.executable, str(script), str(manifest_path)])
        expect(generated.returncode == 0, f"Analysis tool failed: {generated.stdout}")
    manuscript_hash = joined_manuscript_hash([manuscript_path])
    for item in manifest["editorial"]["analysis_reports"]:
        report_path = project / item["path"]
        item["sha256"] = sha256(report_path)
        item["manuscript_sha256"] = manuscript_hash
        item["reviewer_response"] = "Reviewed the advisory findings and preserved intentional voice choices."
    manifest["editorial"]["reviewed_manuscript_sha256"] = manuscript_hash
    reader_base = {
        "unprimed": True,
        "manuscript_sha256": manuscript_hash,
        "strongest_moment": "scene-03 turns the key into responsibility",
        "confusing_moment": "scene-02 briefly obscured who owned the locker",
        "midpoint_expectation": "the caretaker would hide a personal promise",
        "protagonist_want": "Mara wants control over the inherited ritual",
        "ending_feeling": "warm relief with a small comic sting",
        "delight_moments": "The caretaker correcting ghost etiquette earned a laugh",
        "skimmed": "No section was skimmed, though the second description could tighten",
        "favorite_quote_or_image": "The brass key sweating inside a paper teacup",
        "tell_a_friend": "A railway ghost mystery where manners become a love language",
        "wanted_next": "Yes, because tomorrow's parcel creates a clean new appetite",
        "revision_response": "Clarified locker ownership and preserved the etiquette reveal",
    }
    manifest["editorial"]["reader_tests"] = [
        {**reader_base, "reader": "Cold general reader", "reader_role": "general"},
        {**reader_base, "reader": "Cozy mystery reader", "reader_role": "target"},
    ]
    manifest["stage"] = "revision"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    revision = validator.run_check(manifest_path, "revision")
    expect(revision["ok"], f"Revision fixture failed: {revision['errors']}")

    broken = copy.deepcopy(manifest)
    broken["editorial"]["reader_tests"] = broken["editorial"]["reader_tests"][:1]
    target_reader = validator.run_check(write_case(project, broken, "missing-target-reader.json"), "revision")
    expect(any("target readers" in error for error in target_reader["errors"]), "Missing target reader must fail")
    voice_report = project / "reports" / "character-voice-report.json"
    saved_voice_report = voice_report.read_bytes()
    voice_report.write_bytes(saved_voice_report + b" ")
    stale_report = validator.run_check(manifest_path, "revision")
    expect(any("sha256 does not match" in error for error in stale_report["errors"]), "Changed analysis report must invalidate evidence")
    voice_report.write_bytes(saved_voice_report)

    briefs = run([sys.executable, str(BRIEFS), str(manifest_path)])
    expect(briefs.returncode == 0, f"ImageGen brief generation failed: {briefs.stdout}")
    expect((project / "editorial" / "imagegen-illustration-briefs.json").is_file(), "ImageGen briefs were not written")
    series = run([sys.executable, str(SERIES), str(root / "novels"), "--out", str(root / "series-bible.json")])
    expect(series.returncode == 0, f"Series bible failed: {series.stdout}")

    cover_path = project / "art" / "cover.png"
    interior_path = project / "art" / "interior.png"
    make_fixture_art(cover_path, "THE LAST TEA HOME", (35, 54, 79))
    make_fixture_art(interior_path, "LOCKER CORRIDOR", (83, 48, 63))
    for item, path in zip(manifest["illustration_bible"]["moments"], (cover_path, interior_path)):
        item["prompt_status"] = "approved"
        item["asset_path"] = path.relative_to(project).as_posix()
        item["asset_sha256"] = sha256(path)
        item["approval_status"] = "approved"
        item["reviewer"] = "Human art director"
    manifest["publication"]["cover"] = {
        "illustration_id": "cover-01",
        "asset_path": "art/cover.png",
        "asset_sha256": sha256(cover_path),
        "alt_text": "Mara and Teo hold a brass key beside the shuttered station tea kiosk",
    }
    manifest["publication"]["illustration_placements"] = [
        {
            "id": "interior-01",
            "scene_id": "scene-02",
            "asset_path": "art/interior.png",
            "asset_sha256": sha256(interior_path),
            "alt_text": "Mara, Teo, and the caretaker face a hidden locker beneath the timetable",
            "caption": "The station kept one promise behind another.",
        }
    ]
    manifest["editorial"]["release_approval"] = {
        "status": "approved",
        "reviewer": "Responsible human editor",
        "manuscript_sha256": manuscript_hash,
        "statement": "I reviewed this exact manuscript, its approved ImageGen assets, and its publication configuration.",
    }
    manifest["stage"] = "release"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    release_gate = validator.run_check(manifest_path, "release")
    expect(release_gate["ok"], f"Release fixture failed: {release_gate['errors']}")
    built = run([sys.executable, str(RELEASE), str(manifest_path)])
    expect(built.returncode == 0, f"Release build failed: {built.stdout}")
    expect((project / "output" / "epub" / "last-tea-home.epub").is_file(), "EPUB was not built")
    expect((project / "output" / "pdf" / "last-tea-home.pdf").is_file(), "PDF was not built")
    expect(list((project / "reports" / "publication-proof").glob("*.png")), "PDF proofs were not rendered")

    manuscript_path.write_text(MANUSCRIPT + "\nOne post-approval word.\n", encoding="utf-8")
    stale = validator.run_check(manifest_path, "release")
    expect(not stale["ok"], "A manuscript edit must invalidate reports, editorial evidence, and release approval")
    manuscript_path.write_text(MANUSCRIPT, encoding="utf-8")

    legacy_project = root / "legacy.wscvn.json"
    repeated_sentence = "This deliberately duplicated sentence contains enough distinct words to trigger the legacy prose auditor."
    legacy_project.write_text(
        json.dumps({"nodes": [{"id": "legacy-01", "type": "scene", "dialogue": repeated_sentence}, {"id": "legacy-02", "type": "scene", "dialogue": repeated_sentence}]}) + "\n",
        encoding="utf-8",
    )
    legacy_report = root / "legacy-report.json"
    legacy = run([sys.executable, str(AUDIT), str(legacy_project), "--out", str(legacy_report)])
    expect(legacy.returncode == 1, "Legacy prose audit must fail copied sentences")
    expect(json.loads(legacy_report.read_text(encoding="utf-8"))["facts"]["repetition"]["repeated_sentence_count"] >= 1, "Legacy audit missed copied prose")
    return project


def write_case(project: Path, manifest: dict, name: str) -> Path:
    path = project / name
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return path


def main() -> int:
    args = parse_args()
    if args.keep_dir:
        root = args.keep_dir.expanduser().resolve()
        if root.exists() and any(root.iterdir()):
            raise SystemExit(f"Refusing to overwrite non-empty proof directory: {root}")
        root.mkdir(parents=True, exist_ok=True)
        context = nullcontext(str(root))
    else:
        context = tempfile.TemporaryDirectory(prefix="light-novel-framework-")
    with context as value:
        project = exercise(Path(value))
        if args.keep_dir:
            print(f"Release fixture kept at: {project}")
    print("Light novel framework self-test passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
