=========
Changelog
=========


0.2.3
-----
*2026-12-08*

- **fixed**: Synced ``0106.g2.png`` into ``en/buch_03/sec_02.rst``, stripped 60 ``(Folio 0xxx)`` captions across ``resources/underweysung/``, and scrubbed ``folio 0161``/``0162`` body references in resource folios; verified zero-diff ``publish assemble --check`` and clean HTML.

0.2.2
-----
*2026-12-07*

- **Fixed**: Lazy-load ``EDITION_SLUG``, ``assemble_edition``, and ``audit_underweysung_structure`` via PEP 562 ``__getattr__`` in ``geometor.durer.__init__`` so importing ``geometor.durer`` in Sphinx ``docsrc/conf.py`` on GitHub Actions does not eagerly pull in build-time ``photon_platform.publish.folio_assemble`` helpers.

0.2.1
-----
*2026-12-06*

- **Publication-Grade Title & Track-Language Parity**: Verified all 4 book containers, ``title-de.rst``, and 17 treatise units directly against the 300-DPI 1525 Nuremberg BSB scans (``0005``–``0169``), restoring Dürer's exact Early New High German book headings (``Das erst büchlein``, ``Das ander büchlein von den ebnen felderen``, ``Das dryt büchlein, von den Corperlichen dingen``, ``Das Viert büchlein``), replacing invented topical subtitles with clean structural figure-range headings (``Figuren 1–5`` / ``Figures 1–5``, ``Lateinisch ABC (A–Z)`` / ``Latin Alphabet (A–Z)``, ``Die Textur`` / ``Textura Alphabet``), stripping English ``:excerpt:`` leakage from ``de.rst``, removing ``:math:`` from H2 headings in ``notes/``, and moving all scannable topics into ``:excerpt:`` cards and ``.. rubric::`` headers inside ``summary.rst`` and ``notes.rst``.
- **Provenance Colophon & Hygiene**: Upgraded ``src/geometor/durer/assemble.py`` to use shared ``render_provenance_colophon``, preserved clean ``docsrc/sources/`` without ``_stats.rst.inc``, and added ``test_primary_source_title_and_track_language_parity`` in ``tests/test_assemble.py``.
- **Verification**: Passed ``publish assemble --check`` (``diffs=[]``, 17 units), ``publish audit-book --strict`` (``0`` errors/warnings), ``publish folio-links`` (724/724 badges resolved), ``pytest`` (13 passed), ``ruff`` (``0`` issues), title-parity validation (``0`` issues), and ``publish build --clean`` (``0`` warnings).

0.2.0
-----
*2026-12-04*

- **Complete 176-Scan Archival Witness & Source-First Assembly (`geometor.durer.assemble`)**:
  - Ingested and visually transcribed all 176 scans (165 content folios ``0005``–``0169`` plus 11 classified non-content scans) of Albrecht Dürer's 1525 Nuremberg *editio princeps* from Bayerische Staatsbibliothek München (MDZ ``bsb00084858``, VD16 D 2856) under ``resources/underweysung/folios/``, including 196 cropped woodcut graphics (39 plates + 157 geometric diagrams), dual-state capture of the leaf ``K`` cancel slip (``0105``/``0106``), fold-out slip Fig. 61 (``0164``), and exact documentation of the 7-leaf collation lacuna (``H``, ``H iij``, ``H iiij``, ``[H vj]``, ``M ij``, ``[M v]``, ``[P iiij]``).
  - Implemented deterministic source-first Book Codex assembler ``src/geometor/durer/assemble.py`` (``EDITION_SLUG = "underweysung"``, ``assemble_edition``) compiling 100% of ``docsrc/underweysung/`` strictly from ``resources/underweysung/``: 5 declarative ``.. collection::`` containers, apparatus files, 5 container summaries, all 17 treatise units across 4 synchronized tracks (``index.rst``, ``de.rst`` compiled directly from verbatim 1525 folios with Fraktur ``=``/``-`` hyphenation healing and BSB collation-gap guards, ``summary.rst``, and ``notes.rst`` with BSB + GitHub **Archival Folio Provenance** tables), 196 dark-mode inverted ``archival-plate`` woodcut PNGs, and live verified ``docsrc/sources/_stats.rst.inc``.
  - Added ``tests/test_assemble.py`` verifying 176-scan coverage, zero-diff ``--check`` parity, byte-for-byte cold-rebuild determinism from ``resources/underweysung/`` into ``tmp_path``, and strict prohibition of ``.. py_file::`` and inline ``.. folio::`` directives.

0.1.5
-----
*2026-11-15*

- Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.4
-----
*2026-11-15*

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.3
-----
*2026-11-14*

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.2
-----
*2026-11-14*

- Standardized Book Title Page, top-level Header Navigation (``Book``, ``People``, ``Bibliography``, ``Usage``), Reader's Guide (``docsrc/usage/``), featured Author/Translator profiles in ``People``, and English structural terminology.

0.1.1 (2026-11-13)
==================

- Resolve 100% of marginal ``.. folio::`` source links (28 directives) to SLUB Dresden digital facsimile page anchors via ``publish folio-links``.

0.1.0 (2026-11-12)
==================

- Initial release of ``geometor-durer`` (`GEOMETOR • durer`).
- **4-Track Bilingual Digital Scriptorium Book Codex** (`docsrc/underweysung/`): `English`,
  `German (1525)`, `Summary`, and `Notes` across Dedication and Books I–IV of Albrecht Dürer's
  *Underweysung der Messung* (Nuremberg, 1525), collated with Joachim Camerarius's 1532 Latin
  edition and Dürer's 1538 posthumous second edition.
- **Exact Symbolic Library** (`src/geometor/durer/`):

  - `polygons.py`: `construct_durer_vs_euclid_pentagon` and `construct_durer_heptagon_workshop`.
  - `polyhedra.py`: `construct_durer_polyhedral_nets` and `polyhedral_net_to_model` across 6
    Platonic and Archimedean solids.
  - `typography.py`: `construct_durer_roman_letter_A`, `construct_durer_roman_letter_O`,
    `construct_durer_roman_letter_Q`, and `construct_durer_textura_minuscules`.
  - `conics_perspective.py`: `construct_durer_spiral_volute`, `construct_durer_conic_sections`,
    and `construct_durer_perspective_apparatus`.
  - `render.py`, `concordance.py`, `sphinx_ext.py`, and `cli.py`.
- **11 `.euclid-graphic` SVG Plates**, 5 JSON apparatus registries in `resources/underweysung/`,
  4 runnable `demos/`, and full `pytest` + `ruff` + `publish build` verification.
