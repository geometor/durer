"""Deterministic assembly, scan-coverage, and cold-rebuild parity tests for Dürer (1525)."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from PIL import Image

from geometor.durer.assemble import (
    BSB_VIEWER_BASE,
    EDITION_SLUG,
    PROVENANCE_MARKER,
    assemble_edition,
    audit_underweysung_structure,
    compile_unit_de_rst,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
RESOURCES_DIR = REPO_ROOT / "resources" / EDITION_SLUG
DOCSRC_CODEX = REPO_ROOT / "docsrc" / EDITION_SLUG


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _border_luma_median(png_path: Path) -> float:
    """Compute median grayscale luminance across the outer border strip of a PNG image."""
    with Image.open(png_path) as im:
        gray = im.convert("L")
        w, h = gray.size
        bw = max(1, min(16, w // 12))
        bh = max(1, min(16, h // 12))
        strips = (
            gray.crop((0, 0, w, bh)),
            gray.crop((0, h - bh, w, h)),
            gray.crop((0, 0, bw, h)),
            gray.crop((w - bw, 0, w, h)),
        )
        hist = [0] * 256
        for strip in strips:
            sh = strip.histogram()
            for idx in range(256):
                hist[idx] += sh[idx]
        target = max(1, sum(hist) // 2)
        acc = 0
        for level, count in enumerate(hist):
            acc += count
            if acc >= target:
                return float(level)
        return 255.0


def test_structure_map_covers_all_176_scans_without_gaps_or_overlaps() -> None:
    smap = json.loads((RESOURCES_DIR / "structure_map.json").read_text(encoding="utf-8"))
    folios_dir = RESOURCES_DIR / "folios"
    disk_scans = sorted(
        p.stem
        for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png")
        if re.fullmatch(r"\d{4}", p.stem)
    )

    assert smap["edition"] == EDITION_SLUG
    assert smap["total_scans"] == 176
    assert len(disk_scans) == 176
    assert disk_scans[0] == "0001"
    assert disk_scans[-1] == "0176"

    ignored = list(smap["ignored_folios"])
    assert len(ignored) == 11
    assert len(set(ignored)) == len(ignored)

    units = list(smap["units"])
    assert len(units) == 17
    unit_folios = [fid for u in units for fid in u["folios"]]
    assert len(unit_folios) == 165
    assert len(set(unit_folios)) == 165, "Duplicate folio assignment across structure_map units"
    assert set(ignored).isdisjoint(set(unit_folios)), "Overlap between ignored_folios and units"
    assert sorted(set(ignored) | set(unit_folios)) == disk_scans

    audit = audit_underweysung_structure(RESOURCES_DIR, smap=smap)
    assert audit["ok"] is True, f"Structure audit failed: {audit}"
    assert audit["total_scans"] == 176
    assert audit["content_folios"] == 165
    assert audit["non_content_folios"] == 11
    assert audit["total_graphics"] == 196
    assert audit["unmapped_scans"] == []
    assert audit["missing_scans"] == []
    assert audit["missing_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["missing_json"] == []
    assert audit["missing_crops"] == []


def test_folio_map_resolves_all_176_bsb_scans() -> None:
    fmap = json.loads((RESOURCES_DIR / "folio_map.json").read_text(encoding="utf-8"))
    entries = fmap["folios"]
    for scan_num in range(1, 177):
        fid = f"{scan_num:04d}"
        assert fid in entries, f"Missing folio_map entry for {fid}"
        url = str(entries[fid].get("url") or "")
        assert url.startswith(BSB_VIEWER_BASE), f"Unexpected BSB URL for {fid}: {url}"


def test_compile_unit_de_rst_depagination_and_figures() -> None:
    smap = json.loads((RESOURCES_DIR / "structure_map.json").read_text(encoding="utf-8"))
    folios_dir = RESOURCES_DIR / "folios"

    total_graphics = 0
    compiled_by_path: dict[str, str] = {}
    for unit in smap["units"]:
        rst, graphics = compile_unit_de_rst(unit, folios_dir)
        compiled_by_path[unit["path"]] = rst
        total_graphics += len(graphics)

        assert ".. folio::" not in rst
        assert ".. py_file::" not in rst
        assert f":folios: {', '.join(unit['folios'])}" in rst
        for gfile in graphics:
            if gfile.endswith(".svg"):
                assert f".. picture:: {gfile}" in rst
            else:
                assert f".. figure:: {gfile}" in rst
                assert "   :class: archival-plate" in rst
        for line in rst.splitlines():
            assert len(line) < 10_000, f"Line exceeds docutils limit in {unit['path']}"

    assert total_graphics == 196
    # Verify 1525 Fraktur '=' and '-' cross-folio hyphen healing
    assert "aufrechten lini" in compiled_by_path["buch_01/sec_03"]
    assert "zirckellinien" in compiled_by_path["buch_02/sec_01"]
    assert "so lang der forder ist" in compiled_by_path["buch_03/sec_04"]
    assert "viereckete eck" in compiled_by_path["buch_04/sec_01"]
    # Verify missing-leaf BSB collation gap (0092 -> 0093, leaf [H vj] absent) is never glued
    assert (
        "an der vndersten staffel mach\n\nWElicher ein victoria"
        in compiled_by_path["buch_03/sec_01"]
    )


def test_assemble_check_mode_reports_zero_diffs() -> None:
    res = assemble_edition(REPO_ROOT, write=False)
    assert res["edition"] == EDITION_SLUG
    assert res["audit_ok"] is True
    assert res["ok"] is True
    assert res["diffs"] == [], f"Unexpected assembly drift: {res['diffs'][:10]}"
    assert res["folios_total"] == 176
    assert res["content_folios_total"] == 165
    assert res["units_total"] == 17
    assert res["graphics_total"] == 196
    assert res["collections_total"] == 9

    res_check = assemble_edition(REPO_ROOT, check=True)
    assert res_check["audit_ok"] is True
    assert res_check["ok"] is True
    assert res_check["diffs"] == []


def test_cold_rebuild_from_resources_matches_committed_docsrc_byte_for_byte(
    tmp_path: Path,
) -> None:
    """Rebuilding ``docsrc/underweysung/`` from scratch matches committed files 100% byte-for-byte."""
    (tmp_path / "resources").symlink_to(REPO_ROOT / "resources", target_is_directory=True)
    (tmp_path / "docsrc").mkdir()

    res = assemble_edition(tmp_path, write=True)
    assert res["audit_ok"] is True
    assert res["ok"] is True
    assert res["diffs"] == []
    assert res["folios_total"] == 176
    assert res["units_total"] == 17
    assert res["graphics_total"] == 196
    assert res["collections_total"] == 9

    rebuilt_codex = tmp_path / "docsrc" / EDITION_SLUG
    assert rebuilt_codex.is_dir()

    rebuilt_files = sorted(
        p.relative_to(rebuilt_codex).as_posix() for p in rebuilt_codex.rglob("*") if p.is_file()
    )
    committed_files = sorted(
        p.relative_to(DOCSRC_CODEX).as_posix() for p in DOCSRC_CODEX.rglob("*") if p.is_file()
    )
    assert rebuilt_files == committed_files, (
        f"File inventory mismatch: "
        f"only_rebuilt={sorted(set(rebuilt_files) - set(committed_files))[:10]}, "
        f"only_committed={sorted(set(committed_files) - set(rebuilt_files))[:10]}"
    )

    mismatches: list[str] = []
    for rel in rebuilt_files:
        if _sha256_file(rebuilt_codex / rel) != _sha256_file(DOCSRC_CODEX / rel):
            mismatches.append(rel)
    assert mismatches == [], f"Byte-level mismatches after cold rebuild: {mismatches[:10]}"

    # Idempotency check on freshly rebuilt tree
    check_res = assemble_edition(tmp_path, write=False)
    assert check_res["audit_ok"] is True
    assert check_res["ok"] is True
    assert check_res["diffs"] == []


def test_compiled_codex_forbids_py_file_and_inline_folio_directives() -> None:
    smap = json.loads((RESOURCES_DIR / "structure_map.json").read_text(encoding="utf-8"))
    rst_files = sorted(DOCSRC_CODEX.rglob("*.rst"))
    assert len(rst_files) >= 100

    for rst_path in rst_files:
        content = rst_path.read_text(encoding="utf-8")
        assert ".. py_file::" not in content, f"Forbidden .. py_file:: in {rst_path}"
        assert ".. folio::" not in content, f"Forbidden inline .. folio:: in {rst_path}"

    # Verify container summaries & apparatus exist
    assert (DOCSRC_CODEX / "index.rst").is_file()
    assert (DOCSRC_CODEX / "summary.rst").is_file()
    assert (DOCSRC_CODEX / "title-de.rst").is_file()
    assert (DOCSRC_CODEX / "concordance.rst").is_file()
    assert (DOCSRC_CODEX / "glossary.rst").is_file()
    assert (DOCSRC_CODEX / "people" / "index.rst").is_file()
    for b_idx in range(1, 5):
        assert (DOCSRC_CODEX / f"buch_0{b_idx}" / "index.rst").is_file()
        assert (DOCSRC_CODEX / f"buch_0{b_idx}" / "de.rst").is_file()
        assert (DOCSRC_CODEX / f"buch_0{b_idx}" / "summary.rst").is_file()

    # Verify every unit's 4 tracks, frontmatter folios, provenance table, and published graphics
    compiled_pngs = sorted(DOCSRC_CODEX.rglob("*.g*.png"))
    compiled_svgs = sorted(p for p in DOCSRC_CODEX.rglob("*.g*.svg") if p.parent != DOCSRC_CODEX)
    assert len(compiled_pngs) + len(compiled_svgs) == 196

    for unit in smap["units"]:
        u_dir = DOCSRC_CODEX / unit["path"]
        folios_csv = ", ".join(unit["folios"])
        for track in ("index.rst", "de.rst", "summary.rst", "notes.rst"):
            t_path = u_dir / track
            assert t_path.is_file(), f"Missing {t_path}"
            txt = t_path.read_text(encoding="utf-8")
            assert f":folios: {folios_csv}" in txt
            assert ":tracks:" in txt

        notes_txt = (u_dir / "notes.rst").read_text(encoding="utf-8")
        assert PROVENANCE_MARKER in notes_txt
        assert "**Archival Provenance:**" in notes_txt
        assert "Inspect witness scans & transcriptions on GitHub" in notes_txt
        assert f"docsrc/{EDITION_SLUG}/{unit['path']}" in notes_txt
        assert f"``{unit['folios'][0]}``" in notes_txt
        assert f"``{unit['folios'][-1]}``" in notes_txt

    # Confirm docsrc/sources/_stats.rst.inc is never re-emitted
    assert not (REPO_ROOT / "docsrc" / "sources" / "_stats.rst.inc").exists()

    # Spot-check dark-mode inversion parity (pure-dark ground in docsrc vs bright paper in resources)
    sample_dst = DOCSRC_CODEX / "buch_01" / "sec_01" / "0005.g1.png"
    sample_src = RESOURCES_DIR / "folios" / "0005.g1.png"
    assert sample_dst.is_file()
    assert _border_luma_median(sample_dst) < 30.0
    assert _border_luma_median(sample_src) > 120.0


def _extract_meta_and_h1(rst_path: Path) -> tuple[dict[str, str], str]:
    """Return ``(frontmatter_dict, top_h1_title)`` for a compiled codex RST file."""
    lines = rst_path.read_text(encoding="utf-8").splitlines()
    meta: dict[str, str] = {}
    for ln in lines:
        s = ln.strip()
        if not s:
            if meta:
                break
            continue
        if s.startswith(":") and ":" in s[1:]:
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
        else:
            break

    h1 = ""
    for i, ln in enumerate(lines[:-1]):
        s = ln.strip()
        nxt = lines[i + 1].strip()
        if s and not s.startswith((":", "..")) and nxt and len(nxt) >= 3 and set(nxt) == {"="}:
            h1 = s
            break
    return meta, h1


def test_primary_source_title_and_track_language_parity() -> None:
    """Enforce 1525 primary-source title parity, track-language purity, rubrics, and heading hygiene."""
    smap = json.loads((RESOURCES_DIR / "structure_map.json").read_text(encoding="utf-8"))

    # 1. Book Root & German Title Page
    root_meta, root_h1 = _extract_meta_and_h1(DOCSRC_CODEX / "index.rst")
    assert root_h1 == "Instruction in Measurement"
    assert root_meta.get("title") == root_h1
    assert root_meta.get("book_title") == root_h1

    title_de_txt = (DOCSRC_CODEX / "title-de.rst").read_text(encoding="utf-8")
    tde_meta, tde_h1 = _extract_meta_and_h1(DOCSRC_CODEX / "title-de.rst")
    assert tde_h1 == "Underweysung der Messung"
    assert tde_meta.get("language") == "de"
    assert tde_meta.get("title") == "Underweysung der Messung"
    assert ".. collection::" in title_de_txt
    for b_idx, authentic_book_hdr in enumerate(
        (
            "Das erst büchlein",
            "Das ander büchlein von den ebnen felderen",
            "Das dryt büchlein, von den Corperlichen dingen",
            "Das Viert büchlein",
        ),
        start=1,
    ):
        _, de_book_h1 = _extract_meta_and_h1(DOCSRC_CODEX / f"buch_0{b_idx}" / "de.rst")
        assert de_book_h1 == authentic_book_hdr

    root_sum_meta, root_sum_h1 = _extract_meta_and_h1(DOCSRC_CODEX / "summary.rst")
    assert root_sum_h1 == "Summary — Instruction in Measurement"
    assert root_sum_meta.get("title") == root_sum_h1
    assert ".. rubric::" in (DOCSRC_CODEX / "summary.rst").read_text(encoding="utf-8")

    # 2. Book Containers (buch_01..buch_04): clean Book I..IV H1, zero modern subtitles bolted onto H1
    expected_books = {
        "buch_01": "Book I",
        "buch_02": "Book II",
        "buch_03": "Book III",
        "buch_04": "Book IV",
    }
    for slug, expected_title in expected_books.items():
        b_meta, b_h1 = _extract_meta_and_h1(DOCSRC_CODEX / slug / "index.rst")
        assert b_h1 == expected_title, f"Unexpected container H1 in {slug}: {b_h1!r}"
        assert b_meta.get("title") == expected_title
        assert b_meta.get("breadcrumb_title") == expected_title
        assert b_meta.get("excerpt"), f"Missing card excerpt in {slug}/index.rst"
        assert ":" not in b_h1

        bs_txt = (DOCSRC_CODEX / slug / "summary.rst").read_text(encoding="utf-8")
        bs_meta, bs_h1 = _extract_meta_and_h1(DOCSRC_CODEX / slug / "summary.rst")
        assert bs_h1 == f"Summary — {expected_title}"
        assert bs_meta.get("title") == bs_h1
        assert ".. rubric::" in bs_txt

    # 3. All 17 Leaf Units: authentic figure-range / 1525 structural titles, zero invented subtitles
    forbidden_title_tokens = (
        "(1525)",
        "(Nürnberg 1525)",
        "(Deutsch",
        ":math:",
        "Conic",
        "Spiral",
        "Volute",
        "Helix",
        "Polygon",
        "Rosette",
        "Tiling",
        "Quadrature",
        "Architecture",
        "Gnomonics",
        "Sundial",
        "Antiqua",
        "Polyhedral",
        "Platonic",
        "Archimedean",
        "Delian",
        "Cannonball",
        "Sciagraphy",
        "Perspective",
        "Kinematic",
        "Colophon",
        "Corrigenda",
        "Kegelschnitte",
        "Schneckenlinien",
        "Sonnenuhren",
        "Duplicatio",
        "Druckfehlerverzeichnis",
    )
    english_leak_tokens = (
        "Figures",
        "Title",
        "Dedication",
        "Latin",
        "Alphabet",
        "Errata",
        "Imperial",
        "Privilege",
    )

    for unit in smap["units"]:
        u_dir = DOCSRC_CODEX / unit["path"]
        en_meta, en_h1 = _extract_meta_and_h1(u_dir / "index.rst")
        de_meta, de_h1 = _extract_meta_and_h1(u_dir / "de.rst")
        sum_meta, sum_h1 = _extract_meta_and_h1(u_dir / "summary.rst")
        not_meta, not_h1 = _extract_meta_and_h1(u_dir / "notes.rst")

        assert en_h1 == unit["title_en"]
        assert en_meta.get("title") == unit["title_en"]
        assert en_meta.get("subtitle") == unit["subtitle"]
        assert en_meta.get("excerpt"), f"Missing :excerpt: in {unit['path']}/index.rst"

        assert de_h1 == unit["title_de"]
        assert de_meta.get("title") == unit["title_de"]
        assert de_meta.get("subtitle") == unit["subtitle_de"]
        assert de_meta.get("language") == "de"
        assert "excerpt" not in de_meta, f"English :excerpt: leaked onto {unit['path']}/de.rst"

        assert sum_h1 == f"Summary — {unit['title_en']}"
        assert sum_meta.get("title") == sum_h1
        assert not_h1 == f"Notes — {unit['title_en']}"
        assert not_meta.get("title") == not_h1

        rubric = str(unit.get("rubric") or "").strip()
        assert rubric, f"Missing topic rubric in structure_map for {unit['path']}"
        assert f".. rubric:: {rubric}" in (u_dir / "summary.rst").read_text(encoding="utf-8")
        assert f".. rubric:: {rubric}" in (u_dir / "notes.rst").read_text(encoding="utf-8")

        for field_val in (
            en_h1,
            de_h1,
            en_meta.get("breadcrumb_title", ""),
            de_meta.get("breadcrumb_title", ""),
        ):
            for bad in forbidden_title_tokens:
                assert bad not in field_val, f"Forbidden token {bad!r} in {unit['path']}: {field_val!r}"
        for eng in english_leak_tokens:
            assert eng not in de_h1, f"English token {eng!r} leaked onto {unit['path']}/de.rst: {de_h1!r}"

    # 4. Universal heading hygiene across compiled codex (underline lengths, zero :math:, zero ALL-CAPS)
    for rst_path in sorted(DOCSRC_CODEX.rglob("*.rst")):
        lines = rst_path.read_text(encoding="utf-8").splitlines()
        for i, ln in enumerate(lines[:-1]):
            s = ln.strip()
            nxt = lines[i + 1].strip()
            if (
                s
                and not s.startswith((":", "..", "|", "*", "-", " "))
                and nxt
                and len(nxt) >= 3
                and set(nxt) <= {"=", "-", "~", "^"}
            ):
                assert len(nxt) >= len(s), f"Short heading underline in {rst_path}:{i + 1}: {s!r}"
                assert ":math:" not in s, f":math: role in heading in {rst_path}:{i + 1}: {s!r}"
                assert not (s.isupper() and len(s) > 4), f"ALL-CAPS heading in {rst_path}:{i + 1}: {s!r}"
