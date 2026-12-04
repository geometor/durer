# `geometor-durer` — Agent Context & Architectural Guide

## Purpose

`geometor-durer` (`/home/phi/PROJECTS/geometor/durer`) is the GEOMETOR Digital Scriptorium Book Codex and exact symbolic Python laboratory for **Albrecht Dürer's *Underweysung der Messung, mit dem Zirckel un[d] Richtscheyt, in Linien Ebnen unnd gantzen Corporen*** (Nuremberg, 1525 *editio princeps*; 1538 2nd ed.), collated with **Joachim Camerarius's** 1532 Paris Latin edition (*Institutionum Geometricarum Libri Quatuor*).

## Strict Architectural Mandates

1. **100% Exact Symbolic Precision (`src/geometor/durer/`)**:
   - **Zero `float` or `sp.Float` in `geometor.model.Model`**: Every point, line, circle, segment, and polygon registered in a `Model` uses exact `SymPy` rationals, quadratic radicals, cyclotomic golden-ratio expressions ($\mathbb{Q}(\phi), \mathbb{Q}(\sqrt{5}, \sin 36^\circ)$), or nested radical intersections via `Model(..., logger=False, auto_intersect=False)` and `model.intersect_all(...)`.
   - Floating-point numbers (`evalf`) are permitted strictly at SVG serialization time in `render.py` or human-readable arcminute error reporting.
2. **100% Source-First Deterministic Assembly (`src/geometor/durer/assemble.py`)**:
   - `docsrc/underweysung/` is a **compiled artifact** deterministically assembled from `resources/underweysung/` via `publish assemble` (or `python -m geometor.durer.assemble`).
   - Primary archival witness: **BSB München `bsb00084858`** (176 scans: 165 content folios `0005`–`0169`, 11 non-content scans `0001`–`0004` & `0170`–`0176`, 196 cropped woodcut graphics; exact 7-leaf collation lacuna at `H`, `H iij`, `H iiij`, `[H vj]`, `M ij`, `[M v]`, `[P iiij]` collated with SLUB Dresden `PPN 27778509X`).
   - Never hand-edit compiled pages under `docsrc/underweysung/`—edit canonical sources under `resources/underweysung/{folios,en,summaries,notes,apparatus}/` and `structure_map.json`, then run `publish assemble`.
   - Keep raw un-inverted woodcut crops untouched in `resources/underweysung/folios/<NNNN>.g<k>.png`; `assemble.py` deterministically generates dark-mode inverted `archival-plate` PNGs into `docsrc/underweysung/<unit_path>/`.
3. **Strict Content / Code Separation (`docsrc/underweysung/`)**:
   - **Zero `.. py_file::` and zero inline `.. folio::` directives** inside `docsrc/underweysung/` (source folios live in frontmatter `:folios:` / `:folio:` driving bottom-bar `nav.book-footer-folios` plus `Archival Folio Provenance` tables in `notes.rst`).
   - All executable code lives in `src/geometor/durer/` and `demos/`.
   - All 11 interactive `.euclid-graphic` symbolic SVGs live in `docsrc/_static/figures/` and are regenerable deterministically via `generate_all_codex_figures("docsrc/_static/figures")`.
4. **Copyright & Translation Integrity**:
   - Primary German source: Public-domain 1525 Nuremberg *editio princeps* (`BSB München bsb00084858`, collated with `SLUB Dresden PPN 27778509X`).
   - English track (`resources/underweysung/en/` -> `docsrc/underweysung/<unit>/index.rst`): Freshly translated directly from Dürer's 1525 Early New High German in Dürer's own voice—never copy or paraphrase Walter L. Strauss's 1977 English translation (*The Painter's Manual*).

## Repository Map

- `src/geometor/durer/`:
  - `assemble.py`: Source-first deterministic `publish assemble` Book Codex compiler (`EDITION_SLUG = "underweysung"`, `assemble_edition`, `audit_underweysung_structure`, `compile_unit_de_rst`).
  - `polygons.py`: `construct_durer_vs_euclid_pentagon`, `construct_durer_heptagon_workshop`.
  - `polyhedra.py`: `construct_durer_polyhedral_nets` (Tetrahedron, Cube, Octahedron, Dodecahedron, Icosahedron, Cuboctahedron), `polyhedral_net_to_model`, `DURER_BOOK4_SOLIDS_CATALOG`.
  - `typography.py`: `construct_durer_roman_letter_A`, `construct_durer_roman_letter_O`, `construct_durer_roman_letter_Q`, `construct_durer_textura_minuscules`.
  - `conics_perspective.py`: `construct_durer_spiral_volute`, `construct_durer_conic_sections`, `construct_durer_perspective_apparatus`.
  - `render.py`: Theme-adaptive `.euclid-graphic` SVG renderer (`render_model_svg`, `generate_all_codex_figures`).
  - `concordance.py`: Typed JSON loaders for `resources/underweysung/*.json`.
  - `sphinx_ext.py`: Relabels the `de` track tab to `"German (1525)"` and wires offline local sibling `intersphinx` inventories.
  - `cli.py` & `__main__.py`: CLI entrypoints (`audit`, `nets`, `render`).
- `resources/underweysung/`:
  - `structure_map.json`, `folio_map.json`, `pdf_manifest.json`, `sources_manifest.json`, `concordance.json`, `persons.json`, `citations.json`, `glossary.json`.
  - `folios/`: 176 BSB `bsb00084858` archival scans (`<NNNN>.png`), verbatim 1525 transcriptions (`<NNNN>.rst`), philological audit notes (`<NNNN>.notes.rst`), graphic manifests (`<NNNN>.json`), and 196 raw woodcut crops (`<NNNN>.g<k>.png`).
  - `en/`, `summaries/`, `notes/`, `apparatus/`: Authoritative English translations, container & section summaries, scholarly notes, and apparatus sources for all 17 treatise units.
- `docsrc/underweysung/`: Compiled 4-track Book Codex (`index.rst`, `de.rst`, `summary.rst`, `notes.rst`) across 5 declarative collection containers, 17 units (`buch_01/sec_01..05`, `buch_02/sec_01..04`, `buch_03/sec_01..04`, `buch_04/sec_01..04`), 196 dark-mode inverted woodcut plates, and scholarly apparatus.
- `demos/`: Four standalone runnable scripts auditing Books I–IV.
- `tests/`: `test_durer.py` (exact symbolic geometry & apparatus suite) and `test_assemble.py` (176-scan coverage, zero-diff `--check`, byte-for-byte cold-rebuild parity, and directive audit suite).

## Verification Commands (Offline Sandbox)

```bash
publish assemble --check --repo /home/phi/PROJECTS/geometor/durer
uv run --directory /home/phi/PROJECTS/geometor/durer --no-sync pytest
ruff check --no-cache /home/phi/PROJECTS/geometor/durer/src /home/phi/PROJECTS/geometor/durer/tests
publish build --repo /home/phi/PROJECTS/geometor/durer
```
