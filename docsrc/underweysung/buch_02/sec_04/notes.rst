:layout: book
:canonical_id: II.26–36 (Notes)
:breadcrumb_title: Notes
:order: 4
:type: notes
:excerpt: Mean-proportional squaring of rectangles, triangles, and regular polygons, homothetic area scaling, Dürer's 8:10 diagonal circle quadrature, and Book II's closing vesica.
:folios: 0069, 0070, 0071, 0072, 0073, 0074, 0075, 0076
:folio: 0069–0076
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_02-sec_04-notes:

Notes — Euclidean Area Transformations, Squaring Polygons & Circle Quadrature (Figs. 26–36)
===========================================================================================

Fig. 26 Erratum, Polygon Rings, Octagonal Tilings & Star Polygons (Figs. 26–27)
-------------------------------------------------------------------------------

- **1525 Author's Erratum on Fig. 26** (Folio 0069, Sig. ``F iij``): Visual inspection of
  ``0069.g1.png`` resolves one of the most illuminating entries on Dürer's closing Errata leaf
  (folio ``0169``): *"Jm. F. am dritten plat ist die sechs vnd zweyntzigst figur versetzt / soll
  die hinder zů foderst steen"* ("On leaf ``F iij``, the 26th figure is transposed; the rear panel
  should stand in front"). The two top rectangular panels of Fig. 26 illustrate the **two
  regular-heptagon tilings** described on folio ``0068``—not pentagons or decagons—printed right-for-left:
  the top-right panel shows Dürer's *first* vertex-to-vertex heptagon tiling (leaving triangles and
  four-pointed stars), whereas the top-left panel shows his *second* vertically stacked heptagon
  tiling (leaving tilted squares and stars).
- **Geometry of the Heptagon & Pentagon Circular Chains**: Below the two heptagon lattices, Fig. 26
  depicts a chain of **13 regular heptagons** closed by a rectangular keystone gap (bottom left)
  and an open horseshoe of **7 regular pentagons** (bottom right). For exact regular :math:`n`-gons
  joined edge-to-edge with :math:`k` inner edges and :math:`n - k - 2` outer edges between
  consecutive shared sides, the angular turn per polygon is
  :math:`\Delta\theta = 180^\circ - (k + 1)\frac{360^\circ}{n}`. For :math:`n = 7, k = 2` (two
  outer corners projecting, one inner corner projecting),
  :math:`\Delta\theta = \frac{180^\circ}{7} \approx 25.714^\circ`, so **14** exact regular
  heptagons close a full :math:`360^\circ` ring; similarly, for :math:`n = 5, k = 1`,
  :math:`\Delta\theta = 36^\circ` closes at **10** exact pentagons (as later drawn by
  :person:`Kepler <kepler>`, :cite:`kepler:1619`), whereas joining pentagons on adjacent edges
  (:math:`k = 0, \Delta\theta = 108^\circ`) fails to close (:math:`360^\circ / 108^\circ = 10/3`).
  On Dürer's woodblock, slight angular distortion from the *mechanice* heptagon and manual transfer
  caused 13 heptagons to fall short by a narrow non-heptagonal slot, motivating his remark on folio
  ``0068`` (*schliessen aber nit*).
- **Octagonal Lattices & Interpenetrating Star Polygons (Fig. 27 & Folio 0070)**: Figure 27
  illustrates three regular-octagon tilings, the second and third of which realize the Archimedean
  truncated-square tiling (``4.8.8``) in diagonal (*über Ort*) and upright orientations. Beneath
  it, folio ``0070`` exhibits six concentric pairs of rotated regular polygons (``3`` through
  ``8``—hexagram through hexadecagram) accompanied by Dürer's parity rule that concentric nesting
  harmonizes best when even polygons pair with even and odd with odd.

Euclidean Area Equivalence & Homothetic Multiplication (Figs. 28–33, 35)
------------------------------------------------------------------------

Beginning on folio ``0071``, Dürer systematically adapts the exact area theory of
:person:`Euclid's <euclid>` *Elements* (:cite:`euclid:elements`) into compass-and-straightedge
workshop procedures:

- **Squaring Triangles, Rectangles & Regular Polygons (Figs. 28, 32–33)**: Every polygon is
  reduced first to an equal-area rectangle (using triangle halving and circumscribing rectangles,
  :ref:`Euclid I.41 <euclid:i.41>`, :ref:`Euclid I.45 <euclid:i.45>`), and then to an equal-area
  square via the semicircle mean proportional (:ref:`Euclid II.14 <euclid:ii.14>`, :ref:`Euclid
  VI.13 <euclid:vi.13>`): concatenating sides :math:`a` and :math:`b` along diameter ``e.f.g``
  yields perpendicular altitude :math:`|fi| = \sqrt{ab}`, so :math:`|fi|^2 = ab`. For regular
  :math:`n`-gons (exemplified by the hexagon in Fig. 33), radial triangulation decomposes the
  polygon into :math:`n` congruent isosceles triangles rearranged into a rectangle of half-perimeter
  times apothem, squared by the same semicircle.
- **Workshop Square-to-Equilateral-Triangle Approximation (Fig. 28, Right)**: On folio ``0071``,
  Dürer appends a rapid *behendickeit* rule dividing one side of a square of side :math:`a` into
  two halves (labeled ``1``, ``2`` on Fig. 28) and extending it by one equal half (``3``) to form
  an equilateral triangle of side :math:`t = \frac{3}{2}a` (so the triangle's side exceeds the
  square's side by one-third of :math:`t`). Its exact area is
  :math:`\frac{\sqrt{3}}{4}\left(\frac{3}{2}a\right)^2 = \frac{9\sqrt{3}}{16}a^2 \approx 0.97428\,a^2`,
  agreeing with the square's area :math:`a^2` to within :math:`-2.57\%`.
- **Diagonal Homothety & Exact 2×, 3×, and 7× Area Scaling (Figs. 29–31)**:
  Extending diagonal ``c.b`` (*Ortstrich*) of rectangle ``a.b.c.d`` generates similar rectangles at
  identical aspect ratio (:ref:`Euclid VI.24 <euclid:vi.24>`, Fig. 29). Combining diagonal homothety
  with the semicircle mean proportional on :math:`(1 + m)` concatenated unit lengths yields exact
  linear scale factor :math:`\sqrt{m}` and hence exact area factor :math:`m`—demonstrated for
  :math:`m = 2` (semicircle on 3 lengths, :math:`|bh| = \sqrt{2}\,|dc|`) and :math:`m = 3`
  (semicircle on 4 lengths, :math:`|fn| = \sqrt{3}\,|dc|`) in Fig. 30, and for a :math:`7\times`
  square (semicircle on 8 lengths ``d.e``, :math:`|cg| = \sqrt{7}\,|dc|`) in Fig. 31.
- **Generalized Pythagorean Theorem (Fig. 35)**: Folio ``0075``–``0076`` pairs the classical square
  case (:ref:`Euclid I.47 <euclid:i.47>`, right triangle ``d.e.f``) with its generalization to
  arbitrary similar figures erected on the sides of a right triangle (:ref:`Euclid VI.31
  <euclid:vi.31>`, equilateral triangles on ``a.b.c``).

Circle Quadrature & :math:`\pi_{\text{Dürer}} = \frac{25}{8}` (Fig. 34)
-----------------------------------------------------------------------

For a square of side :math:`a` and area :math:`a^2`, the diagonal (:term:`Ortstrich <ortstrich>`)
has exact length :math:`a\sqrt{2}`. Dürer's *mechanice* rule on folio ``0075`` sets the circle
diameter to :math:`\frac{8}{10}` of the square's diagonal:

.. math::

   d = \frac{8}{10}\,a\sqrt{2} = \frac{4\sqrt{2}}{5}\,a
   \quad\Longrightarrow\quad
   r = \frac{2\sqrt{2}}{5}\,a, \quad r^2 = \frac{8}{25}\,a^2.

Equating :math:`\pi_{\text{Dürer}}\,r^2 = a^2` (comparing circle areas as in :ref:`Euclid XII.2
<euclid:xii.2>`) yields the exact rational approximation

.. math::

   \pi_{\text{Dürer}} = \frac{25}{8} = 3.125,

the classical Roman-Vitruvian value (:math:`3\frac{1}{8}`, relative error :math:`-0.528\%`),
verified symbolically in ``book2_heptagon_and_quadrature.svg``. Crucially, Dürer refuses to pass
this off as *demonstrative* (*soliches ist noch nit von den gelerten demonstrit*), preserving
epistemological honesty three and a half centuries before Ferdinand von Lindemann's 1882 proof of
the transcendence of :math:`\pi` (:person:`Klein <klein>`, :cite:`klein:1895`).

Closing Vesica Circle Chain (Fig. 36) & 1525 Philological Errata
----------------------------------------------------------------

- **Inscribed Tangent Circle Chain (Fig. 36, Folio 0076)**: Book II concludes with an iterative
  proportioning device for Gothic pointed arches and mandorlas: inside a pointed vesica bounded by
  two equal arcs centered at ``c`` and ``d`` passing through apexes ``a`` and ``b``, Dürer inscribes
  pairs of mutually tangent circles above and below the horizontal axis separated by parallel
  tangent chords. In modern inversive geometry, this construction generates a symmetric chain of
  circles tangent to two intersecting boundary circles (a specialized Pappus/Steiner chain) whose
  radii shrink monotonically toward the cusps ``a`` and ``b``.
- **1525 Erratum on Folio 0071** (Sig. ``F iiij``, line 10): In introducing area equivalence, the
  1525 text ended the sentence with *anderen geregulirten corporen* ("other regular solids"). On
  his Errata leaf (folio ``0169``), Dürer explicitly corrected this to plane figures: *"Jm. F. am
  vierten plat an der zeheten zeyl liß für das letzte wort / corporen / figuren."*
- **Minor 1525 Compositor Quirks**: Folio ``0071`` prints ``auß dem .c.`` for ``.e.`` in the
  semicircle of Fig. 28 and ``oben ein mas`` for *eben ein mas*; folio ``0072`` prints
  ``schneydeun`` and ``zůfiinden``; folio ``0073`` prints ``forgemelteu``; folio ``0075`` prints
  transposed ``rcheten`` (*rechten*), ``dtse`` (*dise*), and line-break dittography ``vnd vnd``;
  and folio ``0076`` prints ``Aso`` for *Also*.

Archival Folio Provenance
-------------------------

Primary archival witness: Albrecht Dürer, *Underweysung der Messung, mit dem Zirckel vnd Richtscheyt* (Nürnberg: Hieronymus Andreae, 1525; Bayerische Staatsbibliothek München, MDZ ``bsb00084858``, 176 archival scans).

.. list-table::
   :header-rows: 1
   :widths: 12 14 26 48

   * - Folio
     - Signature
     - Woodcut Graphics
     - Archival Witness & Repository Sources
   * - `0069 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=69>`__
     - ``F iij``
     - ``0069.g1.png`` (Fig. 26)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=69>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0069.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0069.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0069.notes.rst>`__
   * - `0070 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=70>`__
     - ``[F iij v]``
     - ``0070.g1.png`` (Fig. 27); ``0070.g2.png`` (Fig. 27b (Polygons 3–8))
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=70>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0070.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0070.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0070.notes.rst>`__
   * - `0071 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=71>`__
     - ``F iiij``
     - ``0071.g1.png`` (Fig. 28)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=71>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0071.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0071.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0071.notes.rst>`__
   * - `0072 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=72>`__
     - ``[F iiij v]``
     - ``0072.g1.png`` (Fig. 29)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=72>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0072.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0072.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0072.notes.rst>`__
   * - `0073 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=73>`__
     - ``[F v]``
     - ``0073.g1.png`` (Fig. 30); ``0073.g2.png`` (Fig. 31)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=73>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0073.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0073.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0073.notes.rst>`__
   * - `0074 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=74>`__
     - ``[F v v]``
     - ``0074.g1.png`` (Fig. 32)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=74>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0074.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0074.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0074.notes.rst>`__
   * - `0075 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=75>`__
     - ``[F vj]``
     - ``0075.g1.png`` (Fig. 33); ``0075.g2.png`` (Fig. 34)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=75>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0075.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0075.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0075.notes.rst>`__
   * - `0076 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=76>`__
     - ``[F vj v]``
     - ``0076.g1.png`` (Fig. 35); ``0076.g2.png`` (Fig. 36)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=76>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0076.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0076.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0076.notes.rst>`__
