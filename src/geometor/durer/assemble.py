"""Deterministic source-first Book Codex assembler for Albrecht Dürer's *Underweysung der Messung* (1525).

Compiles 100% of ``docsrc/underweysung/`` strictly from ``resources/underweysung/`` on every
``publish assemble`` invocation:

- All 5 declarative ``.. collection::`` container pages (Book Root + Books I–IV) from
  ``structure_map.json["collections"]`` via ``photon_platform.publish.folio_assemble``
- Scholarly apparatus files (``concordance.rst``, ``glossary.rst``, ``title-de.rst``, and
  ``people/*.rst``) copied verbatim from ``resources/underweysung/apparatus/``
- Book Root summary (``docsrc/underweysung/summary.rst``) and all 4 Book container summaries
  (``docsrc/underweysung/buch_0{1..4}/summary.rst``) wrapped with Book Codex metadata
- All 17 treatise units across 4 synchronized tracks:

  - ``index.rst``: Direct English translation wrapped from ``resources/underweysung/en/<unit>.rst``
  - ``de.rst``: Verbatim 1525 Nuremberg Early New High German compiled directly from
    ``resources/underweysung/folios/<NNNN>.rst`` with cross-folio hyphenation healing (both
    ``-`` and Fraktur ``=``), BSB collation-gap guards, printer signature stripping, and
    ``.. figure::`` conversion with ``:class: archival-plate`` and captions from ``<NNNN>.json``
  - ``summary.rst``: Analytical synopsis wrapped from ``resources/underweysung/summaries/<unit>.rst``
  - ``notes.rst``: Critical notes wrapped from ``resources/underweysung/notes/<unit>.rst`` plus
    a compact ``.. container:: provenance-colophon`` rendered via
    ``photon_platform.publish.folio_assemble.render_provenance_colophon``

- All 196 cropped woodcut graphics (39 plates + 157 geometric diagrams) deterministically
  inverted to crisp dark-mode white-on-black ``archival-plate`` PNGs directly into each unit
  directory while preserving raw un-inverted scan crops untouched under ``resources/underweysung/folios/``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        invert_archival_plate,
        is_blockquote,
        is_structural_block,
        join_across_folio_boundary,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        parse_rst_frontmatter_and_blocks,
        render_provenance_colophon,
        should_merge_folio_boundary,
        sync_collection_containers,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout in monorepo
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        invert_archival_plate,
        is_blockquote,
        is_structural_block,
        join_across_folio_boundary,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        parse_rst_frontmatter_and_blocks,
        render_provenance_colophon,
        should_merge_folio_boundary,
        sync_collection_containers,
    )

EDITION_SLUG = "underweysung"
BOOK_DOCSRC = "underweysung"
GH_ORG = "geometor"
GH_REPO = "durer"
GH_BRANCH = "main"
GITHUB_BLOB_BASE = (
    f"https://github.com/{GH_ORG}/{GH_REPO}/blob/{GH_BRANCH}/resources/{EDITION_SLUG}/folios"
)
BSB_VIEWER_BASE = "https://www.digitale-sammlungen.de/en/view/bsb00084858"

UNIT_TRACKS = "English: index | German: de | Summary: summary | Notes: notes"
ROOT_TRACKS = "English: index | German: title-de | Summary: summary"
BOOK_TRACKS = "English: index | Summary: summary"

PROVENANCE_HEADING = "Archival Folio Provenance"
PROVENANCE_MARKER = ".. container:: provenance-colophon"

# Folios immediately preceding one of the 7 absent leaves in BSB München bsb00084858
# (H, H iij, H iiij, [H vj], M ij, [M v], [P iiij]). Never merge prose across these gaps.
_BSB_COLLATION_GAP_AFTER: frozenset[str] = frozenset(
    {"0088", "0090", "0092", "0131", "0135", "0163"}
)

_QUIRE_SIG_RE = re.compile(r"^[A-Q](?:\s+[ijv]+)?$")
_PICTURE_BLOCK_RE = re.compile(r"^\.\.\s+(?:picture|figure)::\s*(\S+)\s*$")
_GRAPHIC_DIRECTIVE_RE = re.compile(r"^\.\.\s+(?:figure|picture)::\s*(\d{4}\.g\d+\.(?:png|svg))\s*$")
_INLINE_FOLIO_RE = re.compile(r"^\.\.\s+folio::\s*", re.MULTILINE)
_TOCTREE_SPLIT_RE = re.compile(r"\n+\.\.\s+toctree::\b")
_PROVENANCE_SPLIT_RE = re.compile(
    r"\n+(?:Archival Folio Provenance\n-+|Folio Audit Trail & Scholarly Provenance\n-+|\.\.\s+container::\s+provenance-colophon\b)"
)
_FRAKTUR_EQ_HYPHEN_RE = re.compile(r"=\s*$")

__all__ = [
    "BOOK_DOCSRC",
    "BSB_VIEWER_BASE",
    "EDITION_SLUG",
    "GITHUB_BLOB_BASE",
    "PROVENANCE_HEADING",
    "PROVENANCE_MARKER",
    "UNIT_TRACKS",
    "assemble_edition",
    "audit_underweysung_structure",
    "compile_unit_de_rst",
    "main",
]


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    if not src.is_file():
        raise FileNotFoundError(f"Missing source asset: {src}")
    same = dst.is_file() and _sha256_file(src) == _sha256_file(dst)
    if not same and write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return not same


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    """Split optional leading RST ``:key: value`` frontmatter lines from body text."""
    lines = text.splitlines()
    meta: dict[str, str] = {}
    idx = 0
    while idx < len(lines):
        stripped = lines[idx].strip()
        if not stripped:
            idx += 1
            if meta:
                break
            continue
        if stripped.startswith(":") and ":" in stripped[1:]:
            key, val = stripped[1:].split(":", 1)
            meta[key.strip()] = val.strip()
            idx += 1
            continue
        break
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    return meta, "\n".join(lines[idx:]).strip()


def _strip_inline_folios(rst_text: str) -> str:
    """Remove any stray inline ``.. folio::`` directives from a body fragment."""
    if not _INLINE_FOLIO_RE.search(rst_text):
        return rst_text.strip()
    migrated = migrate_inline_folios_to_frontmatter(rst_text)
    _, body = _split_source_meta_and_body(migrated)
    return body.strip()


def _body_has_top_h1(body: str) -> bool:
    """Return True if ``body`` begins (after optional anchor lines) with an ``===`` H1 heading."""
    lines = [ln.rstrip() for ln in body.splitlines()]
    idx = 0
    while idx < len(lines):
        s = lines[idx].strip()
        if not s or s.startswith(".. _"):
            idx += 1
            continue
        break
    if idx + 1 < len(lines):
        nxt = lines[idx + 1].strip()
        if nxt and re.fullmatch(r"={3,}", nxt) and len(nxt) >= len(lines[idx].strip()):
            return True
    if idx + 2 < len(lines):
        top = lines[idx].strip()
        bot = lines[idx + 2].strip()
        if re.fullmatch(r"={3,}", top) and re.fullmatch(r"={3,}", bot):
            return True
    return False


def _inject_anchors_and_title(
    body: str,
    anchors: list[str],
    title: str,
    *,
    rubric: str = "",
) -> str:
    """Ensure canonical Sphinx anchors, top-level ``===`` H1 title, and optional rubric precede ``body``."""
    lines = body.strip().splitlines()
    existing_leading: list[str] = []
    idx = 0
    while idx < len(lines):
        s = lines[idx].strip()
        if not s:
            idx += 1
            continue
        if s.startswith(".. _") and s.endswith(":"):
            existing_leading.append(s)
            idx += 1
            continue
        break
    rest_body = "\n".join(lines[idx:]).strip()

    all_anchors: list[str] = []
    seen: set[str] = set()
    for anc in anchors:
        tag = f".. _{anc}:"
        if tag not in seen and tag not in rest_body:
            seen.add(tag)
            all_anchors.append(tag)
    for tag in existing_leading:
        if tag not in seen:
            seen.add(tag)
            all_anchors.append(tag)

    has_h1 = _body_has_top_h1(rest_body)
    parts: list[str] = []
    if all_anchors:
        parts.append("\n".join(all_anchors))
    if not has_h1 and title:
        parts.append(f"{title}\n{'=' * max(3, len(title))}")
    clean_rubric = rubric.strip()
    if clean_rubric and not rest_body.lstrip().startswith(".. rubric::"):
        parts.append(f".. rubric:: {clean_rubric}")
    if rest_body:
        parts.append(rest_body)
    return "\n\n".join(parts).rstrip()


def _ensure_archival_plate_class(rst_text: str) -> str:
    """Ensure every ``.. figure::`` / ``.. picture::`` referencing ``<NNNN>.g<k>.png`` declares ``:class: archival-plate``."""
    lines = rst_text.splitlines()
    out: list[str] = []
    idx = 0
    while idx < len(lines):
        line = lines[idx]
        if _GRAPHIC_DIRECTIVE_RE.match(line.strip()):
            out.append(line)
            idx += 1
            opt_lines: list[str] = []
            while (
                idx < len(lines)
                and lines[idx].startswith("   ")
                and lines[idx].lstrip().startswith(":")
            ):
                opt_lines.append(lines[idx])
                idx += 1
            has_class = any(ln.lstrip().startswith(":class:") for ln in opt_lines)
            out.extend(opt_lines)
            if not has_class:
                out.append("   :class: archival-plate")
            continue
        out.append(line)
        idx += 1
    return "\n".join(out).rstrip()


def _resolve_track_source(base_dir: Path, unit_path: str) -> Path:
    """Locate ``<base_dir>/<unit_path>.rst`` (with safe fallback to nested ``index.rst``)."""
    direct = base_dir / f"{unit_path}.rst"
    if direct.is_file():
        return direct
    nested = base_dir / unit_path / "index.rst"
    if nested.is_file():
        return nested
    flat = base_dir / (unit_path.replace("/", "__") + ".rst")
    if flat.is_file():
        return flat
    return direct


def _load_folio_json(folios_dir: Path, fid: str) -> dict[str, Any]:
    jpath = folios_dir / f"{fid}.json"
    if not jpath.is_file():
        return {}
    return json.loads(jpath.read_text(encoding="utf-8"))


def _clean_prose_block(block: str) -> str:
    """Normalize accidental single-space continuation indents in wrapped prose paragraphs."""
    if is_structural_block(block) or is_blockquote(block):
        return block
    lines = block.splitlines()
    if len(lines) <= 1:
        return block.strip()
    return "\n".join(ln.lstrip(" ") for ln in lines).strip()


def _convert_graphic_block(
    block: str,
    graphics_by_file: dict[str, dict[str, Any]],
    folios_dir: Path,
) -> tuple[str, str]:
    """Resolve a ``.. picture::`` / ``.. figure::`` block to calibrated ``.svg`` or ``archival-plate`` ``.png``.

    Returns:
        ``(rendered_rst_block, published_filename)``
    """
    lines = block.splitlines()
    m_pic = _PICTURE_BLOCK_RE.match(lines[0].strip())
    if not m_pic:
        return block, ""

    fname = m_pic.group(1).strip()
    alt_parts: list[str] = []
    caption_parts: list[str] = []
    in_alt = False
    in_caption = False
    after_opts = False
    for ln in lines[1:]:
        stripped = ln.strip()
        if not after_opts and stripped.startswith(":alt:"):
            in_alt = True
            in_caption = False
            val = stripped[len(":alt:") :].strip()
            if val:
                alt_parts.append(val)
        elif not after_opts and stripped.startswith(":caption:"):
            in_caption = True
            in_alt = False
            val = stripped[len(":caption:") :].strip()
            if val:
                caption_parts.append(val)
        elif not after_opts and stripped.startswith(":"):
            in_alt = False
            in_caption = False
        elif not after_opts and not stripped:
            in_alt = False
            in_caption = False
            after_opts = True
        elif in_alt and stripped:
            alt_parts.append(stripped)
        elif in_caption and stripped:
            caption_parts.append(stripped)
        elif after_opts and stripped:
            caption_parts.append(stripped)

    gmeta = graphics_by_file.get(fname, {})
    svg_file = str(gmeta.get("svg_file") or "").strip()
    publish_png = bool(gmeta.get("publish_png", True))
    use_vector = bool(svg_file and (folios_dir / svg_file).is_file() and not publish_png)

    caption = " ".join(caption_parts) or " ".join(str(gmeta.get("caption") or "").split())
    alt_text = " ".join(alt_parts) or caption or str(gmeta.get("label") or fname)

    if use_vector:
        pic_lines = [
            f".. picture:: {svg_file}",
            f"   :alt: {alt_text}",
        ]
        if caption:
            pic_lines.append(f"   :caption: {caption}")
        return "\n".join(pic_lines), svg_file

    fig_lines = [
        f".. figure:: {fname}",
        "   :class: archival-plate",
        f"   :alt: {alt_text}",
    ]
    if caption:
        fig_lines.extend(["", f"   {caption}"])
    return "\n".join(fig_lines), fname


def _merge_graphic_caption_blocks(blocks: list[str]) -> list[str]:
    """Attach indented figure-body caption blocks onto their preceding ``.. figure::``/``.. picture::`` block."""
    merged: list[str] = []
    idx = 0
    while idx < len(blocks):
        blk = blocks[idx]
        first = blk.strip().splitlines()[0].strip() if blk.strip() else ""
        if _PICTURE_BLOCK_RE.match(first):
            while idx + 1 < len(blocks):
                nxt = blocks[idx + 1]
                nxt_lines = [ln for ln in nxt.splitlines() if ln.strip()]
                if (
                    nxt_lines
                    and all(ln.startswith(("   ", "\t")) for ln in nxt_lines)
                    and not nxt_lines[0].lstrip().startswith((":", ".. "))
                ):
                    blk = blk.rstrip() + "\n\n" + nxt.strip("\n")
                    idx += 1
                else:
                    break
        merged.append(blk)
        idx += 1
    return merged


def _rewrite_en_vector_figures(
    en_body: str,
    graphics_by_file: dict[str, dict[str, Any]],
    folios_dir: Path,
) -> str:
    """Promote ``.. figure:: <NNNN>.g<k>.png`` blocks in English prose to ``.. picture:: <NNNN>.g<k>.svg`` when vectorized."""
    blocks = _merge_graphic_caption_blocks(re.split(r"\n\s*\n", en_body.strip()))
    out_blocks: list[str] = []
    for blk in blocks:
        first = blk.strip().splitlines()[0].strip() if blk.strip() else ""
        m_pic = _PICTURE_BLOCK_RE.match(first)
        if m_pic and m_pic.group(1).strip() in graphics_by_file:
            converted, _ = _convert_graphic_block(blk, graphics_by_file, folios_dir)
            out_blocks.append(converted)
        else:
            out_blocks.append(blk)
    return "\n\n".join(out_blocks).strip()


def _wrap_long_prose_line(line: str, *, max_len: int = 2000) -> str:
    """Split over-long prose lines at safe whitespace so docutils's 10,000-char limit is never exceeded."""
    if len(line) <= max_len:
        return line
    chunks: list[str] = []
    remaining = line
    while len(remaining) > max_len:
        split_at = -1
        pos = max_len
        while pos > 200:
            cand = remaining.rfind(" ", 0, pos)
            if cand <= 0:
                break
            nxt = remaining[cand + 1 :].lstrip()
            # Avoid starting a wrapped line with an RST list, directive, or field marker
            if (
                nxt
                and not nxt.startswith(("-", "*", "+", ":", "..", "|", "."))
                and not re.match(r"^(?:\d+|[a-zA-Z])[.)]\s", nxt)
            ):
                split_at = cand
                break
            pos = cand
        if split_at <= 0:
            split_at = remaining.rfind(" ", 0, max_len)
        if split_at <= 0:
            break
        chunks.append(remaining[:split_at].rstrip())
        remaining = remaining[split_at + 1 :].lstrip()
    if remaining:
        chunks.append(remaining)
    return "\n".join(chunks)


def _wrap_long_prose_block(block: str, *, max_len: int = 2000) -> str:
    """Wrap any single prose line exceeding ``max_len`` in non-structural blocks."""
    if is_structural_block(block) or is_blockquote(block):
        return block
    if all(len(ln) <= max_len for ln in block.splitlines()):
        return block
    return "\n".join(_wrap_long_prose_line(ln, max_len=max_len) for ln in block.splitlines())


def _should_merge_durer_boundary(prev_block: str, next_block: str, *, prev_fid: str) -> bool:
    """Determine whether ``prev_block`` (end of ``prev_fid``) merges cleanly into ``next_block``."""
    if prev_fid in _BSB_COLLATION_GAP_AFTER:
        return False
    if is_structural_block(prev_block) or is_structural_block(next_block):
        return False
    if is_blockquote(prev_block) != is_blockquote(next_block):
        return False
    if _FRAKTUR_EQ_HYPHEN_RE.search(prev_block):
        return True
    return should_merge_folio_boundary(prev_block, next_block)


def _join_durer_boundary(prev_block: str, next_block: str) -> str:
    """Heal 1525 Fraktur ``=`` hyphens, standard ``-`` hyphens, and mid-sentence folio breaks."""
    if _FRAKTUR_EQ_HYPHEN_RE.search(prev_block):
        return _FRAKTUR_EQ_HYPHEN_RE.sub("", prev_block) + next_block.lstrip()
    return join_across_folio_boundary(prev_block, next_block)


def compile_unit_de_rst(
    unit: dict[str, Any],
    folios_dir: Path,
) -> tuple[str, list[str]]:
    """Deterministically compile ``de.rst`` for a single unit directly from ``folios/<NNNN>.rst``.

    Returns:
        ``(rendered_rst, referenced_graphic_filenames)`` in canonical folio order.
    """
    book = str(unit["book"])
    section = str(unit["section"])
    order = int(unit["order"])
    canonical_id = str(unit["canonical_id"])
    title_de = str(unit["title_de"])
    subtitle_de = str(unit.get("subtitle_de") or "").strip()
    excerpt_de = str(unit.get("excerpt_de") or "")
    folios: list[str] = [str(f) for f in unit["folios"]]
    folios_csv = ", ".join(folios)
    folio_span = f"{folios[0]}–{folios[-1]}" if len(folios) > 1 else folios[0]

    assembled_blocks: list[str] = []
    referenced_graphics: list[str] = []
    seen_graphics: set[str] = set()
    prev_fid = ""

    for fid in folios:
        rst_path = folios_dir / f"{fid}.rst"
        if not rst_path.is_file():
            raise FileNotFoundError(f"Missing folio transcription: {rst_path}")
        jdata = _load_folio_json(folios_dir, fid)
        graphics_by_file: dict[str, dict[str, Any]] = {}
        for g in jdata.get("graphics") or []:
            gfile = str(g.get("file") or "").strip()
            svg_f = str(g.get("svg_file") or "").strip()
            if gfile:
                graphics_by_file[gfile] = g
            if svg_f:
                graphics_by_file[svg_f] = g

        fm, raw_blocks, fn_blocks = parse_rst_frontmatter_and_blocks(
            rst_path.read_text(encoding="utf-8")
        )
        raw_blocks = _merge_graphic_caption_blocks(raw_blocks)
        sig_label = str(fm.get("signature") or jdata.get("signature") or "").strip()

        clean_blocks: list[str] = []
        for blk in raw_blocks:
            stripped = blk.strip()
            if not stripped:
                continue
            # Drop inline .. folio:: directives if any ever appear
            if _INLINE_FOLIO_RE.match(stripped):
                continue
            # Strip standalone printed quire signature catchlines (e.g. 'G', 'G iiij', 'M', 'M iiij')
            if sig_label and stripped == sig_label and _QUIRE_SIG_RE.fullmatch(stripped):
                continue
            if _PICTURE_BLOCK_RE.match(stripped.splitlines()[0].strip()):
                rendered_blk, pub_file = _convert_graphic_block(blk, graphics_by_file, folios_dir)
                clean_blocks.append(rendered_blk)
                if pub_file and pub_file not in seen_graphics:
                    seen_graphics.add(pub_file)
                    referenced_graphics.append(pub_file)
            else:
                clean_blocks.append(_clean_prose_block(blk))

        if clean_blocks:
            if assembled_blocks and _should_merge_durer_boundary(
                assembled_blocks[-1], clean_blocks[0], prev_fid=prev_fid
            ):
                assembled_blocks[-1] = _join_durer_boundary(assembled_blocks[-1], clean_blocks[0])
                clean_blocks = clean_blocks[1:]
            assembled_blocks.extend(clean_blocks)

        if fn_blocks:
            assembled_blocks.extend(fn_blocks)
        prev_fid = fid

    assembled_blocks = [_wrap_long_prose_block(blk) for blk in assembled_blocks]

    header_lines = [
        ":layout: book",
        f":title: {title_de}",
    ]
    if subtitle_de:
        header_lines.append(f":subtitle: {subtitle_de}")
    header_lines.extend(
        [
            f":canonical_id: {canonical_id}",
            f":breadcrumb_title: {canonical_id}",
            f":order: {order}",
            ":type: section",
            ":language: de",
        ]
    )
    if excerpt_de:
        header_lines.append(f":excerpt: {excerpt_de}")
    header_lines.extend(
        [
            f":folios: {folios_csv}",
            f":folio: {folio_span}",
            f":tracks: {UNIT_TRACKS}",
        ]
    )

    out_parts = [
        "\n".join(header_lines),
        f".. _{book}-{section}-de:",
        f"{title_de}\n{'=' * max(3, len(title_de))}",
        *assembled_blocks,
    ]
    return "\n\n".join(out_parts).rstrip() + "\n", referenced_graphics


def _render_unit_provenance(
    folios: list[str],
    folios_dir: Path,
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
) -> str:
    """Render a compact GitHub provenance colophon via ``photon_platform.publish``."""
    records = [
        parse_folio_rst(folios_dir / f"{fid}.rst")
        for fid in folios
        if (folios_dir / f"{fid}.rst").is_file()
    ]
    effective_root = repo_root
    try:
        folios_dir.resolve().relative_to(repo_root.resolve())
    except ValueError:
        resolved_folios = folios_dir.resolve()
        if len(resolved_folios.parents) >= 3:
            effective_root = resolved_folios.parents[2]
    return render_provenance_colophon(
        records,
        repo_root=effective_root,
        gh_org=GH_ORG,
        gh_repo=GH_REPO,
        gh_branch=GH_BRANCH,
        unit_rel_docsrc=unit_rel_docsrc,
    )


def audit_underweysung_structure(
    ed_dir: Path,
    smap: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Audit 176-scan coverage, folio files, and graphic crops for ``resources/underweysung/``."""
    smap_path = ed_dir / "structure_map.json"
    if smap is None:
        smap = json.loads(smap_path.read_text(encoding="utf-8")) if smap_path.is_file() else {}
    folios_dir = ed_dir / "folios"

    disk_scans = sorted(
        p.stem
        for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png")
        if re.fullmatch(r"\d{4}", p.stem)
    )
    disk_scan_set = set(disk_scans)

    ignored_list = [str(f) for f in (smap.get("ignored_folios") or [])]
    ignored_set = set(ignored_list)

    unit_folios_all: list[str] = []
    for u in smap.get("units") or []:
        unit_folios_all.extend(str(f) for f in (u.get("folios") or []))

    seen_unit: set[str] = set()
    duplicate_folios: list[str] = []
    for fid in unit_folios_all:
        if fid in seen_unit:
            duplicate_folios.append(fid)
        seen_unit.add(fid)

    overlap_folios = sorted(ignored_set & seen_unit)
    mapped_all = ignored_set | seen_unit
    unmapped_scans = sorted(disk_scan_set - mapped_all)
    missing_scans = sorted(mapped_all - disk_scan_set)

    missing_rst: list[str] = []
    missing_notes: list[str] = []
    missing_json: list[str] = []
    missing_crops: list[str] = []
    total_graphics = 0

    for fid in sorted(seen_unit):
        rst_p = folios_dir / f"{fid}.rst"
        notes_p = folios_dir / f"{fid}.notes.rst"
        json_p = folios_dir / f"{fid}.json"
        if not rst_p.is_file():
            missing_rst.append(fid)
        if not notes_p.is_file():
            missing_notes.append(fid)
        if not json_p.is_file():
            missing_json.append(fid)
            continue
        jdata = json.loads(json_p.read_text(encoding="utf-8"))
        for g in jdata.get("graphics") or []:
            total_graphics += 1
            gfile = str(g.get("file") or "").strip()
            if not gfile or not (folios_dir / gfile).is_file():
                missing_crops.append(f"{fid}:{gfile}")

    expected_scans = int(smap.get("total_scans") or len(disk_scans))
    scan_count_ok = len(disk_scans) == expected_scans
    audit_ok = (
        smap_path.is_file()
        and scan_count_ok
        and not unmapped_scans
        and not missing_scans
        and not duplicate_folios
        and not overlap_folios
        and not missing_rst
        and not missing_notes
        and not missing_json
        and not missing_crops
    )

    return {
        "edition": EDITION_SLUG,
        "has_structure_map": smap_path.is_file(),
        "total_scans": len(disk_scans),
        "expected_scans": expected_scans,
        "content_folios": len(seen_unit),
        "non_content_folios": len(ignored_set),
        "unmapped_scans": unmapped_scans,
        "missing_scans": missing_scans,
        "duplicate_folios": duplicate_folios,
        "overlap_folios": overlap_folios,
        "missing_rst": missing_rst,
        "missing_notes": missing_notes,
        "missing_json": missing_json,
        "total_graphics": total_graphics,
        "missing_crops": missing_crops,
        "ok": audit_ok,
    }


def _sync_container_summaries(
    ed_dir: Path,
    book_docsrc: Path,
    containers: list[dict[str, Any]],
    *,
    write: bool,
    diffs: list[str],
    expected_files: set[str],
) -> list[str]:
    """Compile root ``summary.rst`` and ``buch_0{1..4}/summary.rst`` from ``resources/underweysung/summaries/``."""
    summaries_dir = ed_dir / "summaries"
    compiled: list[str] = []

    container_by_path: dict[str, dict[str, Any]] = {}
    for cspec in containers:
        cpath = str(cspec.get("path") or "").strip().strip("/")
        if cpath in ("", "index.rst"):
            container_by_path[""] = cspec
        else:
            container_by_path[cpath.removesuffix("/index.rst")] = cspec

    root_spec = container_by_path.get("", {})
    root_title = str(root_spec.get("title") or "Instruction in Measurement")
    specs: list[tuple[str, Path, Path, str, str, str, str]] = [
        (
            "",
            summaries_dir / "index.rst",
            book_docsrc / "summary.rst",
            ROOT_TRACKS,
            "underweysung-summary",
            f"Summary — {root_title}",
            "Underweysung (Summary)",
        ),
    ]
    for b_idx in range(1, 5):
        b_slug = f"buch_0{b_idx}"
        cspec = container_by_path.get(b_slug, {})
        b_meta = cspec.get("meta") if isinstance(cspec.get("meta"), dict) else {}
        b_title = str(cspec.get("title") or f"Book {b_idx}")
        b_cid = str(b_meta.get("canonical_id") or f"Book {b_idx}")
        specs.append(
            (
                b_slug,
                summaries_dir / b_slug / "index.rst",
                book_docsrc / b_slug / "summary.rst",
                BOOK_TRACKS,
                f"{b_slug}-summary",
                f"Summary — {b_title}",
                f"{b_cid} (Summary)",
            )
        )

    for b_slug, src_path, dst_path, tracks_str, anchor, default_title, canon_id in specs:
        if not src_path.is_file():
            raise FileNotFoundError(f"Missing container summary source: {src_path}")
        raw_meta, raw_body = _split_source_meta_and_body(src_path.read_text(encoding="utf-8"))
        clean_body = _strip_inline_folios(raw_body)
        cspec = container_by_path.get(b_slug, {})
        cmeta = cspec.get("meta") if isinstance(cspec.get("meta"), dict) else {}
        excerpt = raw_meta.get("excerpt") or str(cmeta.get("excerpt") or "")
        sum_rubric = str(cspec.get("summary_rubric") or "").strip()

        fm = [
            ":layout: book",
            ":orphan:",
            ":type: summary",
            f":title: {default_title}",
            f":canonical_id: {canon_id}",
            ":breadcrumb_title: Summary",
        ]
        if cmeta.get("order"):
            fm.append(f":order: {cmeta['order']}")
        if excerpt:
            fm.append(f":excerpt: {excerpt}")
        if raw_meta.get("folios"):
            fm.append(f":folios: {raw_meta['folios']}")
        fm.append(f":tracks: {tracks_str}")

        body_with_hdr = _inject_anchors_and_title(
            clean_body,
            [anchor],
            default_title,
            rubric=sum_rubric,
        )
        rendered = "\n".join(fm) + "\n\n" + body_with_hdr + "\n"
        rel_posix = dst_path.relative_to(book_docsrc).as_posix()
        expected_files.add(rel_posix)
        if _write_if_changed(dst_path, rendered, write=write):
            diffs.append(rel_posix)
        compiled.append(rel_posix)

    return compiled


def _sync_apparatus(
    ed_dir: Path,
    book_docsrc: Path,
    *,
    write: bool,
    diffs: list[str],
    expected_files: set[str],
) -> list[str]:
    """Copy ``concordance.rst``, ``glossary.rst``, ``title-de.rst``, and ``people/*.rst``."""
    app_dir = ed_dir / "apparatus"
    synced: list[str] = []

    for fname in ("concordance.rst", "glossary.rst", "title-de.rst"):
        src = app_dir / fname
        dst = book_docsrc / fname
        expected_files.add(fname)
        if _copy_if_changed(src, dst, write=write):
            diffs.append(fname)
        synced.append(fname)

    people_src = app_dir / "people"
    if not people_src.is_dir():
        raise FileNotFoundError(f"Missing apparatus people directory: {people_src}")
    for p_src in sorted(people_src.rglob("*.rst")):
        rel = Path("people") / p_src.relative_to(people_src)
        rel_posix = rel.as_posix()
        expected_files.add(rel_posix)
        if _copy_if_changed(p_src, book_docsrc / rel, write=write):
            diffs.append(rel_posix)
        synced.append(rel_posix)

    return synced


def _invert_plates_batch(
    plate_jobs: list[tuple[Path, Path, str]],
    *,
    write: bool,
) -> list[str]:
    """Deterministically invert all unit woodcut PNGs into ``docsrc/underweysung/`` in parallel.

    Each item in ``plate_jobs`` is ``(src_png, dst_png, rel_posix)``. Returns sorted list of
    ``rel_posix`` paths that differed from disk (or were written).
    """
    if not plate_jobs:
        return []

    max_workers = min(8, max(1, (os.cpu_count() or 4)))
    changed: list[str] = []

    with tempfile.TemporaryDirectory(prefix="durer_plates_") as tmp_str:
        tmp_dir = Path(tmp_str)

        def _process(job: tuple[int, Path, Path, str]) -> tuple[str, bool]:
            idx, src_png, dst_png, rel_posix = job
            if not src_png.is_file():
                raise FileNotFoundError(f"Missing woodcut graphic crop: {src_png}")
            staged = tmp_dir / f"{idx:04d}_{src_png.name}"
            invert_archival_plate(src_png, staged)
            new_bytes = staged.read_bytes()
            same = dst_png.is_file() and _sha256_file(dst_png) == _sha256_bytes(new_bytes)
            if not same and write:
                dst_png.parent.mkdir(parents=True, exist_ok=True)
                dst_png.write_bytes(new_bytes)
            return rel_posix, not same

        indexed_jobs = [
            (idx, src, dst, rel) for idx, (src, dst, rel) in enumerate(plate_jobs)
        ]
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            results = list(pool.map(_process, indexed_jobs))

        for rel_posix, did_change in results:
            if did_change:
                changed.append(rel_posix)

    return changed


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
    notes_only: bool = False,
) -> dict[str, Any]:
    """Deterministically assemble ``docsrc/underweysung/`` from ``resources/underweysung/``.

    Args:
        repo_root: Repository root directory (defaults to package ancestor).
        write: If ``True`` (and ``check`` is ``False``), write synchronized files to disk.
        check: If ``True``, run in non-mutating verification mode and report any diffs.
        notes_only: If ``True``, regenerate/verify only unit ``notes.rst`` files.

    Returns:
        Structured JSON-safe summary dictionary conforming to ``photon_platform.publish``.
    """
    effective_write = bool(write) and not bool(check)
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root is not None
        else Path(__file__).resolve().parents[3]
    )
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    en_dir = ed_dir / "en"
    summaries_dir = ed_dir / "summaries"
    notes_dir = ed_dir / "notes"
    book_docsrc = root / "docsrc" / BOOK_DOCSRC

    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))

    audit = audit_underweysung_structure(ed_dir, smap=smap)
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])
    containers: list[dict[str, Any]] = list(smap.get("collections") or [])

    diffs: list[str] = []
    expected_files: set[str] = set()
    coll_results: list[dict[str, Any]] = []
    apparatus_files: list[str] = []
    container_summaries: list[str] = []

    if not notes_only:
        # 1. Render all 5 declarative .. collection:: containers
        coll_results = sync_collection_containers(book_docsrc, containers, write=effective_write)
        for cr in coll_results:
            rel_c = str(cr.get("path") or "index.rst")
            expected_files.add(rel_c)
            if cr.get("changed"):
                diffs.append(rel_c)

        # 2. Copy apparatus (concordance.rst, glossary.rst, title-de.rst, people/*.rst)
        apparatus_files = _sync_apparatus(
            ed_dir,
            book_docsrc,
            write=effective_write,
            diffs=diffs,
            expected_files=expected_files,
        )

        # 3. Compile book root summary.rst and buch_0{1..4}/summary.rst
        container_summaries = _sync_container_summaries(
            ed_dir,
            book_docsrc,
            containers,
            write=effective_write,
            diffs=diffs,
            expected_files=expected_files,
        )

    # 4. Compile all 17 units (4 tracks each + queued dark-mode woodcut plate inversions)
    plate_jobs: list[tuple[Path, Path, str]] = []
    units_out: list[dict[str, Any]] = []
    graphics_total = 0
    bindings_count = 0

    for unit in smap_units:
        unit_path = str(unit["path"])
        book = str(unit["book"])
        section = str(unit["section"])
        order = int(unit["order"])
        canonical_id = str(unit["canonical_id"])
        title_en = str(unit["title_en"])
        unit_subtitle = str(unit.get("subtitle") or "").strip()
        unit_rubric = str(unit.get("rubric") or "").strip()
        unit_rubric_de = str(unit.get("rubric_de") or "").strip()
        excerpt = str(unit.get("excerpt") or "")
        folios: list[str] = [str(f) for f in unit["folios"]]
        folios_csv = ", ".join(folios)
        folio_span = f"{folios[0]}–{folios[-1]}" if len(folios) > 1 else folios[0]
        symbolic_svgs: list[str] = [str(s) for s in (unit.get("symbolic_svgs") or [])]

        unit_dir = book_docsrc / unit_path
        unit_changed: list[str] = []

        # Collect graphics map across unit folios for EN vector promotion
        unit_graphics_map: dict[str, dict[str, Any]] = {}
        for fid in folios:
            jdata = _load_folio_json(folios_dir, fid)
            for g in jdata.get("graphics") or []:
                gfile = str(g.get("file") or "").strip()
                svg_f = str(g.get("svg_file") or "").strip()
                if gfile:
                    unit_graphics_map[gfile] = g
                if svg_f:
                    unit_graphics_map[svg_f] = g

        # Discover & compile verbatim 1525 German track (and collect ordered unit graphics)
        rendered_de, unit_graphics = compile_unit_de_rst(unit, folios_dir)
        graphics_total += len(unit_graphics)

        if not notes_only:
            # Stage calibrated SVGs directly and queue dark-mode inverted woodcut PNGs
            unit_svgs: list[str] = []
            for gfile in unit_graphics:
                rel_g = f"{unit_path}/{gfile}"
                expected_files.add(rel_g)
                if gfile.endswith(".svg"):
                    unit_svgs.append(gfile)
                    if _copy_if_changed(folios_dir / gfile, unit_dir / gfile, write=effective_write):
                        unit_changed.append(gfile)
                        diffs.append(rel_g)
                else:
                    plate_jobs.append((folios_dir / gfile, unit_dir / gfile, rel_g))

            # Track 2: de.rst
            rel_de = f"{unit_path}/de.rst"
            expected_files.add(rel_de)
            bindings_count += len(re.findall(r":(?:g|eq|just):`[^`]+`", rendered_de))
            if _write_if_changed(unit_dir / "de.rst", rendered_de, write=effective_write):
                unit_changed.append("de.rst")
                diffs.append(rel_de)

            # Track 1: index.rst (English)
            en_src = _resolve_track_source(en_dir, unit_path)
            if not en_src.is_file():
                raise FileNotFoundError(f"Missing English translation source: {en_src}")
            en_meta, en_body_raw = _split_source_meta_and_body(en_src.read_text(encoding="utf-8"))
            en_body = _TOCTREE_SPLIT_RE.split(en_body_raw)[0].strip()
            en_body = _strip_inline_folios(en_body)
            en_body = _rewrite_en_vector_figures(en_body, unit_graphics_map, folios_dir)
            en_body = _ensure_archival_plate_class(en_body)
            en_body = _inject_anchors_and_title(
                en_body,
                [f"{book}-{section}", f"{book}-{section}-en"],
                title_en,
                rubric=unit_rubric_de,
            )

            en_excerpt = excerpt or en_meta.get("excerpt") or ""
            card_image = en_meta.get("card_image") or en_meta.get("featured_image") or ""
            media_style = en_meta.get("media_style") or ""
            if not card_image:
                if unit_svgs:
                    card_image = unit_svgs[0]
                    media_style = media_style or "vector"
                elif symbolic_svgs:
                    card_image = f"/_static/figures/{symbolic_svgs[0]}"
                    media_style = media_style or "vector"
                elif unit_graphics:
                    card_image = unit_graphics[0]
                    media_style = media_style or "dark-plate"

            fm_en = [
                ":layout: book",
                f":title: {title_en}",
            ]
            if unit_subtitle:
                fm_en.append(f":subtitle: {unit_subtitle}")
            fm_en.extend(
                [
                    f":canonical_id: {canonical_id}",
                    f":breadcrumb_title: {canonical_id}",
                    f":order: {order}",
                    ":type: section",
                ]
            )
            if en_excerpt:
                fm_en.append(f":excerpt: {en_excerpt}")
            fm_en.extend(
                [
                    f":folios: {folios_csv}",
                    f":folio: {folio_span}",
                    f":tracks: {UNIT_TRACKS}",
                ]
            )
            if card_image:
                fm_en.append(f":card_image: {card_image}")
                if media_style:
                    fm_en.append(f":media_style: {media_style}")

            toc_block = "\n\n.. toctree::\n   :hidden:\n\n   de\n   summary\n   notes\n"
            rendered_en = "\n".join(fm_en) + "\n\n" + en_body + toc_block
            rel_en = f"{unit_path}/index.rst"
            expected_files.add(rel_en)
            bindings_count += len(re.findall(r":(?:g|eq|just):`[^`]+`", rendered_en))
            if _write_if_changed(unit_dir / "index.rst", rendered_en, write=effective_write):
                unit_changed.append("index.rst")
                diffs.append(rel_en)

            # Track 3: summary.rst
            sum_src = _resolve_track_source(summaries_dir, unit_path)
            if not sum_src.is_file():
                raise FileNotFoundError(f"Missing unit summary source: {sum_src}")
            sum_meta, sum_body_raw = _split_source_meta_and_body(
                sum_src.read_text(encoding="utf-8")
            )
            sum_body = _strip_inline_folios(sum_body_raw)
            sum_title = f"Summary — {title_en}"
            sum_body = _inject_anchors_and_title(
                sum_body,
                [f"{book}-{section}-summary"],
                sum_title,
                rubric=unit_rubric,
            )
            sum_excerpt = excerpt or sum_meta.get("excerpt") or ""
            fm_sum = [
                ":layout: book",
                f":title: {sum_title}",
                f":canonical_id: {canonical_id} (Summary)",
                ":breadcrumb_title: Summary",
                f":order: {order}",
                ":type: summary",
            ]
            if sum_excerpt:
                fm_sum.append(f":excerpt: {sum_excerpt}")
            fm_sum.extend(
                [
                    f":folios: {folios_csv}",
                    f":folio: {folio_span}",
                    f":tracks: {UNIT_TRACKS}",
                ]
            )
            rendered_sum = "\n".join(fm_sum) + "\n\n" + sum_body + "\n"
            rel_sum = f"{unit_path}/summary.rst"
            expected_files.add(rel_sum)
            bindings_count += len(re.findall(r":(?:g|eq|just):`[^`]+`", rendered_sum))
            if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=effective_write):
                unit_changed.append("summary.rst")
                diffs.append(rel_sum)

        # Track 4: notes.rst + Archival Provenance colophon
        notes_src = _resolve_track_source(notes_dir, unit_path)
        if not notes_src.is_file():
            raise FileNotFoundError(f"Missing unit notes source: {notes_src}")
        not_meta, not_body_raw = _split_source_meta_and_body(notes_src.read_text(encoding="utf-8"))
        not_body = _PROVENANCE_SPLIT_RE.split(not_body_raw)[0].strip()
        not_body = _strip_inline_folios(not_body)
        not_title = f"Notes — {title_en}"
        not_body = _inject_anchors_and_title(
            not_body,
            [f"{book}-{section}-notes"],
            not_title,
            rubric=unit_rubric,
        )
        prov_colophon = _render_unit_provenance(
            folios,
            folios_dir,
            repo_root=root,
            unit_rel_docsrc=f"{BOOK_DOCSRC}/{unit_path}",
        )
        not_excerpt = excerpt or not_meta.get("excerpt") or ""
        fm_not = [
            ":layout: book",
            f":title: {not_title}",
            f":canonical_id: {canonical_id} (Notes)",
            ":breadcrumb_title: Notes",
            f":order: {order}",
            ":type: notes",
        ]
        if not_excerpt:
            fm_not.append(f":excerpt: {not_excerpt}")
        fm_not.extend(
            [
                f":folios: {folios_csv}",
                f":folio: {folio_span}",
                f":tracks: {UNIT_TRACKS}",
            ]
        )
        rendered_not = "\n".join(fm_not) + "\n\n" + not_body + "\n\n" + prov_colophon
        rel_not = f"{unit_path}/notes.rst"
        expected_files.add(rel_not)
        bindings_count += len(re.findall(r":(?:g|eq|just):`[^`]+`", rendered_not))
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=effective_write):
            unit_changed.append("notes.rst")
            diffs.append(rel_not)

        units_out.append(
            {
                "unit": unit_path,
                "canonical_id": canonical_id,
                "folios": folios,
                "graphics": len(unit_graphics),
                "changed_files": unit_changed,
            }
        )

    # 5. Execute deterministic dark-mode woodcut plate inversions in parallel
    inverted_diffs: list[str] = []
    if not notes_only:
        inverted_diffs = _invert_plates_batch(plate_jobs, write=effective_write)
        diffs.extend(inverted_diffs)

        # Prune any unexpected stale files left inside docsrc/underweysung/
        if book_docsrc.is_dir():
            for existing_path in sorted(book_docsrc.rglob("*")):
                if not existing_path.is_file():
                    continue
                rel_ex = existing_path.relative_to(book_docsrc).as_posix()
                if rel_ex not in expected_files:
                    diffs.append(f"stale:{rel_ex}")
                    if effective_write:
                        existing_path.unlink()

    diffs.sort()
    audit_ok = bool(audit.get("ok"))
    reported_diffs = [] if effective_write else diffs

    return {
        "edition": EDITION_SLUG,
        "ok": audit_ok and not reported_diffs,
        "audit_ok": audit_ok,
        "mode": "assembled" if effective_write else "check",
        "audit": audit,
        "folios_total": audit["total_scans"],
        "content_folios_total": audit["content_folios"],
        "units_total": len(units_out),
        "graphics_total": graphics_total,
        "bindings_total": bindings_count,
        "collections_total": len(coll_results),
        "collections": coll_results,
        "collections_count": len(coll_results),
        "apparatus_files": apparatus_files,
        "container_summaries": container_summaries,
        "units": units_out,
        "diffs": reported_diffs,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``python -m geometor.durer.assemble``."""
    parser = argparse.ArgumentParser(
        description="Deterministically assemble and verify Albrecht Dürer's Underweysung der Messung (1525)."
    )
    parser.add_argument("--repo", default=None, help="Repository root path")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify deterministic parity without writing any files",
    )
    parser.add_argument(
        "--notes-only",
        action="store_true",
        help="Regenerate or verify only unit notes.rst provenance tables",
    )
    args = parser.parse_args(argv)
    res = assemble_edition(args.repo, write=not args.check, check=args.check, notes_only=args.notes_only)
    summary = {k: v for k, v in res.items() if k not in ("units", "apparatus_files")}
    print(json.dumps(summary, indent=2))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
