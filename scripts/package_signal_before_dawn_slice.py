#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT
ASSET_ROOT = ROOT / "assets" / "signal-before-dawn-slice"
AUDIO_ROOT = ROOT / "audio" / "signal-before-dawn-slice"
PROJECT = ROOT / "projects" / "signal-before-dawn-slice.wscvn.json"
SKILL_MIRROR = ROOT / "skills" / "build-wonderswan-vn"
README = ROOT / "README.md"
SPRITE_ART_DIRECTION = ROOT / "docs" / "sprite-art-direction.md"
REUSABLE_SPRITE_WORKFLOW = ROOT / "docs" / "reusable-wonderswan-sprite-workflow.md"
CROSS_CONSOLE_TEXT_RESEARCH = ROOT / "docs" / "cross-console-text-tooling-research.md"
RUNTIME_AUDIO_TIMING = ROOT / "docs" / "runtime-audio-timing.md"
RUNTIME_PATCH = ROOT / "runtime-patches" / "visual-novel-creator-lab-runtime.patch"
RELEASE_ROOT = ROOT / "releases" / "signal-before-dawn-slice"
RELEASE_REPORT = ASSET_ROOT / "release-report.json"
ART_ASSET_SECTIONS = ("backgrounds", "characters", "sources")

AUDITION_EVIDENCE = [
    "lune_base_approval.json",
    "lune_base_audition.json",
    "lune_base_audition.png",
    "lune_expression_approval.json",
    "lune_expression_audition.json",
    "lune_expression_audition.png",
    "lune_radio_pose_approval.json",
    "lune_radio_pose_audition.json",
    "lune_radio_pose_audition.png",
    "mira_action_pose_approval.json",
    "mira_action_pose_audition.json",
    "mira_action_pose_audition.png",
    "mira_base_approval.json",
    "mira_base_audition.json",
    "mira_base_audition.png",
    "mira_expression_approval.json",
    "mira_expression_audition.json",
    "mira_expression_audition.png",
]

REPORTS = {
    "reports/qa-report.json": ASSET_ROOT / "qa-report.json",
    "reports/emulator-smoke-report.json": ASSET_ROOT / "emulator-smoke-report.json",
    "reports/emulator-audio-proof-report.json": ASSET_ROOT / "emulator-audio-proof-report.json",
    "reports/soundtrack-preview-report.json": ASSET_ROOT / "soundtrack-preview-report.json",
    "reports/build-report.json": ASSET_ROOT / "build-report.json",
    "reports/system-audit-report.json": ASSET_ROOT / "system-audit-report.json",
    "reports/audit-guard-report.json": ASSET_ROOT / "audit-guard-report.json",
    "reports/graphics-contract-report.json": ASSET_ROOT / "graphics-contract-report.json",
    "reports/graphics-contract-guard-report.json": ASSET_ROOT / "graphics-contract-guard-report.json",
    "reports/visual-contract-report.json": ASSET_ROOT / "visual-contract-report.json",
    "reports/visual-contract-guard-report.json": ASSET_ROOT / "visual-contract-guard-report.json",
    "reports/visual-review-report.json": ASSET_ROOT / "visual-review-report.json",
    "reports/visual-review-guard-report.json": ASSET_ROOT / "visual-review-guard-report.json",
    "reports/light-novel-readiness-report.json": ASSET_ROOT / "light-novel-readiness-report.json",
    "reports/light-novel-readiness-guard-report.json": ASSET_ROOT / "light-novel-readiness-guard-report.json",
    "reports/text-contract-report.json": ASSET_ROOT / "text-contract-report.json",
    "reports/text-contract-guard-report.json": ASSET_ROOT / "text-contract-guard-report.json",
    "reports/polish-report.json": ASSET_ROOT / "polish-report.json",
    "reports/asset-provenance.json": ASSET_ROOT / "asset-provenance.json",
    "reports/source-tree-report.json": ASSET_ROOT / "source-tree-report.json",
    "reports/source-tree-guard-report.json": ASSET_ROOT / "source-tree-guard-report.json",
    "reports/sprite-approval-guard-report.json": ASSET_ROOT / "sprite-approval-guard-report.json",
    "reports/skill-mirror-report.json": ASSET_ROOT / "skill-mirror-report.json",
    "reports/skill-mirror-guard-report.json": ASSET_ROOT / "skill-mirror-guard-report.json",
    "reports/signal-ship-gate-guard-report.json": ASSET_ROOT / "signal-ship-gate-guard-report.json",
    "reports/repro-report.json": ASSET_ROOT / "repro-report.json",
}

SKILL_FILES = [
    "SKILL.md",
    "agents/openai.yaml",
    "references/graphics-quality.md",
    "references/audio-quality.md",
    "references/local-workflow.md",
    "references/visual-contract-template.json",
]

AUDIO_EVIDENCE = [
    "README.md",
    "00-dead_air-emulator-proof.wav",
    "01-dead_air.wav",
    "02-three_notes.wav",
    "03-below_the_light.wav",
    "04-answer_together.wav",
    "05-blue_lens.wav",
    "06-hidden_room.wav",
    "07-far_reply.wav",
    "08-first_gull.wav",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def require_report_ok(path: Path, errors: list[str]) -> dict[str, Any]:
    if not path.exists():
        errors.append(f"Missing report: {path}")
        return {}
    data = read_json(path)
    if data.get("ok") is not True:
        errors.append(f"Report is not ok: {path}")
    if data.get("errors"):
        errors.append(f"Report has errors: {path}")
    if data.get("warnings"):
        errors.append(f"Report has warnings: {path}")
    return data


def run_doctor() -> dict[str, Any]:
    # Final packaging must not rebuild after emulator evidence has been bound.
    cmd = [sys.executable, str(ROOT / "scripts" / "doctor_signal_before_dawn_slice.py"), "--skip-release"]
    print("+ " + " ".join(cmd), flush=True)
    result = subprocess.run(
        cmd,
        cwd=str(REPO_ROOT),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    return {
        "cmd": cmd,
        "returncode": result.returncode,
        "output": result.stdout.strip(),
        "deep": False,
    }


def validate_media_evidence(build: dict[str, Any], errors: list[str]) -> None:
    project_sha = (build.get("project") or {}).get("sha256")
    rom_sha = (build.get("rom") or {}).get("sha256")
    audio_proof_path = ASSET_ROOT / "emulator-audio-proof-report.json"
    preview_path = ASSET_ROOT / "soundtrack-preview-report.json"
    audio_proof = read_json(audio_proof_path) if audio_proof_path.exists() else {}
    preview = read_json(preview_path) if preview_path.exists() else {}

    proof_facts = audio_proof.get("facts") or {}
    if ((proof_facts.get("project") or {}).get("sha256")) != project_sha:
        errors.append("Emulator audio proof project sha256 does not match the full build")
    if ((proof_facts.get("rom") or {}).get("sha256")) != rom_sha:
        errors.append("Emulator audio proof ROM sha256 does not match the full build")
    proof_audio = proof_facts.get("audio") or {}
    proof_wav = AUDIO_ROOT / "00-dead_air-emulator-proof.wav"
    if not proof_wav.exists():
        errors.append(f"Missing emulator audio proof WAV: {proof_wav}")
    elif proof_audio.get("sha256") != sha256(proof_wav):
        errors.append("Emulator audio proof WAV sha256 is stale")

    if ((preview.get("project") or {}).get("sha256")) != project_sha:
        errors.append("Soundtrack preview project sha256 does not match the full build")
    preview_tracks = preview.get("tracks") or []
    if len(preview_tracks) != 8:
        errors.append(f"Soundtrack preview records {len(preview_tracks)} tracks; expected 8")
    for track in preview_tracks:
        wav = AUDIO_ROOT / Path(str(track.get("path") or "")).name
        if not wav.exists():
            errors.append(f"Missing soundtrack audition WAV: {wav}")
        elif track.get("sha256") != sha256(wav):
            errors.append(f"Soundtrack audition WAV sha256 is stale: {wav.name}")


def art_asset_files() -> dict[str, Path]:
    files: dict[str, Path] = {}
    for section in ART_ASSET_SECTIONS:
        section_root = ASSET_ROOT / section
        paths = sorted(
            (path for path in section_root.rglob("*.png") if path.is_file()),
            key=lambda path: path.relative_to(section_root).as_posix(),
        )
        for path in paths:
            rel = path.relative_to(section_root).as_posix()
            files[f"assets/{section}/{rel}"] = path
    return files


def copy_release_files(release_dir: Path, build: dict[str, Any]) -> list[Path]:
    rom_path = Path(str((build.get("rom") or {}).get("path") or ""))
    files = {
        "rom/signal-before-dawn-slice.wsc": rom_path,
        "project/signal-before-dawn-slice.wscvn.json": PROJECT,
        "preview/contact_sheet.png": ASSET_ROOT / "contact_sheet.png",
        "preview/expression_audition_sheet.png": ASSET_ROOT / "expression_audition_sheet.png",
        "preview/scene_preview_sheet.png": ASSET_ROOT / "scene_preview_sheet.png",
        "preview/storyboard_sheet.png": ASSET_ROOT / "storyboard_sheet.png",
        "preview/font-proof-sheet.png": ASSET_ROOT / "font-proof-sheet.png",
        "preview/text-preview-sheet.png": ASSET_ROOT / "text-preview-sheet.png",
        "preview/emulator-beacon-payoff-v1.png": ASSET_ROOT / "emulator-beacon-payoff-v1.png",
        "preview/emulator-hatch-payoff-v1.png": ASSET_ROOT / "emulator-hatch-payoff-v1.png",
        "preview/emulator-opening-scene-v1.png": ASSET_ROOT / "emulator-opening-scene-v1.png",
        "preview/emulator-radio-payoff-v1.png": ASSET_ROOT / "emulator-radio-payoff-v1.png",
        "preview/emulator-sunrise-payoff-v1.png": ASSET_ROOT / "emulator-sunrise-payoff-v1.png",
        "preview/emulator-title-screen-v1.png": ASSET_ROOT / "emulator-title-screen-v1.png",
        "preview/emulator-title-screen-v2.png": ASSET_ROOT / "emulator-title-screen-v2.png",
        **art_asset_files(),
        "project/visual-contract.json": ASSET_ROOT / "visual-contract.json",
        "docs/README.md": README,
        "docs/sprite-art-direction.md": SPRITE_ART_DIRECTION,
        "docs/reusable-wonderswan-sprite-workflow.md": REUSABLE_SPRITE_WORKFLOW,
        "docs/cross-console-text-tooling-research.md": CROSS_CONSOLE_TEXT_RESEARCH,
        "docs/runtime-audio-timing.md": RUNTIME_AUDIO_TIMING,
        "runtime-patches/visual-novel-creator-lab-runtime.patch": RUNTIME_PATCH,
        **{f"skill/build-wonderswan-vn/{name}": SKILL_MIRROR / name for name in SKILL_FILES},
        **{f"auditions/{name}": ASSET_ROOT / "auditions" / name for name in AUDITION_EVIDENCE},
        **{f"audio/{name}": AUDIO_ROOT / name for name in AUDIO_EVIDENCE},
        **REPORTS,
    }
    copied: list[Path] = []
    for rel in sorted(files):
        src = files[rel]
        if not src.exists():
            raise FileNotFoundError(f"Package source missing: {src}")
        dst = release_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied.append(dst)
    return copied


def manifest_for_files(release_dir: Path, files: list[Path], build: dict[str, Any]) -> dict[str, Any]:
    smoke = read_json(ASSET_ROOT / "emulator-smoke-report.json")
    entries = []
    for path in sorted(files, key=lambda item: item.relative_to(release_dir).as_posix()):
        entries.append(
            {
                "path": path.relative_to(release_dir).as_posix(),
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
            }
        )
    return {
        "schema_version": 1,
        "title": "Signal Before Dawn: Vertical Slice",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "release_dir": str(release_dir),
        "build_mode": build.get("build_mode"),
        "rom": {
            "sha256": (build.get("rom") or {}).get("sha256"),
            "md5": (smoke.get("facts") or {}).get("rom_md5"),
            "checksum": (smoke.get("facts") or {}).get("real_checksum"),
        },
        "files": entries,
    }


def verify_manifest(release_dir: Path, manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for entry in manifest.get("files") or []:
        path = release_dir / entry["path"]
        if not path.exists():
            errors.append(f"Manifest file missing: {entry['path']}")
            continue
        if path.stat().st_size != entry.get("bytes"):
            errors.append(f"Manifest byte count mismatch: {entry['path']}")
        if sha256(path) != entry.get("sha256"):
            errors.append(f"Manifest sha256 mismatch: {entry['path']}")
    return errors


def write_zip(release_dir: Path, zip_path: Path) -> None:
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(p for p in release_dir.rglob("*") if p.is_file()):
            zf.write(path, path.relative_to(release_dir).as_posix())


def verify_zip(release_dir: Path, zip_path: Path) -> list[str]:
    errors: list[str] = []
    expected = sorted(path.relative_to(release_dir).as_posix() for path in release_dir.rglob("*") if path.is_file())
    if not zip_path.exists():
        return [f"Zip was not created: {zip_path}"]
    with zipfile.ZipFile(zip_path) as zf:
        bad_member = zf.testzip()
        if bad_member:
            errors.append(f"Zip member failed CRC check: {bad_member}")
        actual = sorted(zf.namelist())
    if actual != expected:
        errors.append("Zip contents do not match release directory")
    return errors


def write_report(payload: dict[str, Any]) -> None:
    RELEASE_REPORT.parent.mkdir(parents=True, exist_ok=True)
    RELEASE_REPORT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    if len(sys.argv) > 1:
        print("Usage: package_signal_before_dawn_slice.py", file=sys.stderr)
        return 2

    errors: list[str] = []
    doctor_result = run_doctor()
    if doctor_result["returncode"] != 0:
        errors.append("Doctor failed before packaging")

    build = require_report_ok(ASSET_ROOT / "build-report.json", errors)
    for path in REPORTS.values():
        require_report_ok(path, errors)
    if build.get("build_mode") != "full":
        errors.append(f"Build mode is {build.get('build_mode')!r}; expected 'full'")
    rom_sha = (build.get("rom") or {}).get("sha256")
    if not rom_sha:
        errors.append("Build report does not include ROM sha256")
    validate_media_evidence(build, errors)

    if errors:
        payload = {
            "ok": False,
            "errors": errors,
            "doctor": doctor_result,
        }
        write_report(payload)
        for error in errors:
            print(f"[x] {error}")
        return 1

    release_id = f"{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}-{str(rom_sha)[:12]}"
    release_dir = RELEASE_ROOT / release_id
    release_dir.mkdir(parents=True, exist_ok=False)
    copied = copy_release_files(release_dir, build)
    manifest = manifest_for_files(release_dir, copied, build)
    manifest_path = release_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    manifest_errors = verify_manifest(release_dir, manifest)
    zip_path = RELEASE_ROOT / f"{release_id}.zip"
    zip_errors: list[str] = []
    if not manifest_errors:
        write_zip(release_dir, zip_path)
        zip_errors = verify_zip(release_dir, zip_path)
    errors = manifest_errors + zip_errors

    payload = {
        "ok": not errors,
        "errors": errors,
        "release_id": release_id,
        "release_dir": str(release_dir),
        "zip": {
            "path": str(zip_path),
            "bytes": zip_path.stat().st_size if zip_path.exists() else None,
            "sha256": sha256(zip_path) if zip_path.exists() else None,
        },
        "manifest": {
            "path": str(manifest_path),
            "sha256": sha256(manifest_path),
            "files": len(manifest.get("files") or []),
        },
        "rom_sha256": rom_sha,
        "doctor": doctor_result,
    }
    write_report(payload)
    print(f"Release report: {RELEASE_REPORT}")
    if errors:
        for error in errors:
            print(f"[x] {error}")
        return 1
    print(f"Release package: {zip_path}")
    print("Release packaging passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
