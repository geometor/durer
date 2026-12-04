:layout: book
:canonical_id: I.34–42 (Notes)
:breadcrumb_title: Notes
:order: 4
:type: notes
:excerpt: First printed Mongean elevation-and-plan constructions of the ellipse, parabola, burning mirror, and hyperbola alongside Nicomedes's conchoid and articulated linkage machines.
:folios: 0035, 0036, 0037, 0038, 0039, 0040, 0041, 0042, 0043, 0044, 0045
:folio: 0035–0045
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_01-sec_04-notes:

Notes — Two-View Conic Sections, Conchoid & Kinematic Machines (Figs. 34–42)
============================================================================

Birth of Two-View Descriptive Geometry (270 Years Before Monge)
---------------------------------------------------------------

Before :person:`Gaspard Monge's <monge>` *Géométrie descriptive* (:cite:`monge:1799`), stonecutters
and architects knew empirical plan-and-elevation templates, and :person:`Piero della Francesca
<piero>` applied coupled projections to human heads in *De prospectiva pingendi*. Yet Book I,
Figures 34–37 of Dürer's 1525 *Underweysung* (Folios ``0034``–``0039``) represent the **first
printed mathematical application of coupled orthographic elevation (*aufgezogner Grund*) and
circular ground plan (*nidergedruckter Grund*) to determine the true metric locus of curved
three-dimensional conic sections**. Translating :person:`Apollonius of Perga's <apollonius>`
Greek names (:cite:`apollonius:conics`) into vivid workshop German—*Elipsis* → :term:`Eierlini
<eierlini>`, *Parabola* → :term:`Brennspiegellini <brennspiegellini>`, and *Hiperbole* →
:term:`Gabellini <gabellini>`—Dürer turns abstract ancient stereometry into an executable
compass-and-straightedge drafting algorithm.

Exact Algebraic Resolution of Dürer's *Eierlini* Paradox
--------------------------------------------------------

Why did Dürer translate Apollonius's *ellipsis* as :term:`Eierlini <eierlini>` ("egg-line",
*"darumb das sie schyer einem ey gleich ist"*) and draw his 1525 woodcut Fig. 34 (Folio ``0035``)
slightly narrower at the upper end near the cone's apex?

Evaluating **Dürer's own 12-station algorithm** symbolically in ``geometor.durer``
(:func:`~geometor.durer.conics_perspective.construct_durer_conic_sections`), take a right circular
cone of base radius :math:`R = 6` and height :math:`H = 12`, so at height :math:`z \in [0, 12]`
the horizontal circular cross-section has radius

.. math::

   r(z) = \frac{12 - z}{2}.

Slice the cone obliquely along segment :math:`fg` from :math:`F = (-4, 4)` on the left generator
to :math:`G = (2, 8)` on the right generator, divided into 12 equal parts :math:`k = 0, 1, \dots,
12`:

.. math::

   x_k = -4 + \frac{k}{2}, \qquad z_k = 4 + \frac{k}{3}, \qquad r_k = 4 - \frac{k}{6}.

In the circular ground plan (*der grund zum kegell*), the vertical projector at :math:`x_k` cuts
the horizontal section circle :math:`x^2 + y^2 = r_k^2` in a chord of exact half-width :math:`w_k`:

.. math::

   w_k^2 = r_k^2 - x_k^2
   = \left(4 - \frac{k}{6}\right)^2 - \left(-4 + \frac{k}{2}\right)^2
   = \left(16 - \frac{4}{3}k + \frac{k^2}{36}\right) - \left(16 - 4k + \frac{k^2}{4}\right)
   = \frac{2}{9}\,k\,(12 - k).

Hence for every station :math:`k \in \{0, 1, \dots, 12\}`:

.. math::

   w_k = \frac{\sqrt{2\,k\,(12 - k)}}{3} = w_{12 - k}.

**Dürer's geometric construction rule is 100% exact and strictly bilaterally symmetric** under
:math:`k \mapsto 12 - k`. Because :math:`|FG| = \sqrt{6^2 + 4^2} = 2\sqrt{13}`, the curve is a
true Apollonian ellipse with semi-major axis :math:`a = \sqrt{13}`, semi-minor axis
:math:`b = w_6 = 2\sqrt{2}`, focal distance :math:`c = \sqrt{a^2 - b^2} = \sqrt{5}`, and
eccentricity :math:`e = \frac{\sqrt{65}}{13}`.

Why then did Dürer suspect asymmetry? In the ground plan, the upper half of the cutting plane
(:math:`k = 7, \dots, 12`) crosses directly over the cone's apex projection :math:`O_{\text{plan}}
= (0, 0)` at :math:`k = 8` (:math:`x_8 = 0`), crowding the upper concentric circles tightly around
the center, whereas near :math:`k = 1, 2, 3` the arcs sweep broadly near the rim. A slight
compass transfer error on the crowded upper circles immediately pinches the top of the plotted
curve into an egg contour—an optical and draftsmanship trap definitively resolved by
:person:`Johannes Kepler <kepler>` in Chapter IV of *Ad Vitellionem Paralipomena*
(:cite:`kepler:1604`).

Catoptrics and the Parabolic Burning Mirror (Fig. 36)
-----------------------------------------------------

Immediately following the parabola (Fig. 35, Folio ``0036``), Folios ``0037``–``0038`` apply the
equilateral-cone parabola to construct a concave **burning mirror** (*anzünd spiegel*), coupling
it with a lucid catoptric diagram (Fig. 36) of a standing observer (*mändlein*, eye ``d``) viewing
a light source ``c`` in a plane mirror ``a.b``: Dürer tests equal angles of incidence and
reflection around normal ``e`` with a compass semicircle and locates virtual image ``f`` at the
intersection of the extended sight ray and the perpendicular dropped from ``c``. For the deeper
proof of parabolic focal convergence he defers explicitly to *"the mathematicians"* (*die
Mathematici*—Anthemius of Tralles, Diocles, and Alhazen / Witelo).

Conchoid (*Muschellini*), Epicyclic *Spinnenlini*, and :math:`1:\sqrt{2}` Spatial Linkage
-----------------------------------------------------------------------------------------

Folios ``0039``–``0045`` showcase three kinematic curves and instruments (:cite:`staigmuller:1891`):

- **Dürer's Shell Curve (*Muschellini*, Figs. 38–39)**: Inspired by :person:`Nicomedes's
  <nicomedes>` classical conchoid (:math:`r = b + a\sec\theta`), Dürer's variant slides a fixed
  straightedge of length ``a.b`` so that its tail advances linearly along horizontal axis ``a.b``
  while its body passes through equally advancing heights ``1..16`` on the upright at station
  ``13``—tracing a quartic algebraic curve known today as **Dürer's conchoid**, mechanized in
  Fig. 39 by a grooved wooden beam (*niet*), rolling wheel (*redlein*), and twin guides.
- **Spider Line (*Spinnenlini*, Fig. 40)**: Synchronizing equal angular steps of primary crank
  ``a.b`` and attached arm ``b.c`` traces a **limaçon / epitrochoid** (a Pascal limaçon with inner
  loop when :math:`|bc| > |ab|` or cardioid at equality) a century before Étienne Pascal.
- **Four-Disk Spatial Serpentine Instrument (Figs. 41a, 41, 42)**: Dürer proportions the four
  graduated circular joints (*scheiben*) by nested 45°-rotated half-area squares (area ratio
  :math:`2:1`, linear diameter and rod-length ratio :math:`1:\sqrt{2}`) while preserving exact
  :math:`1:17` width-to-length similarity across all four telescoping fluted shafts—an early
  renaissance kinematic robot arm for plotting three-dimensional space curves.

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
   * - `0035 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=35>`__
     - ``C iiij``
     - ``0035.g1.png`` (Fig. 34)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=35>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0035.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0035.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0035.notes.rst>`__
   * - `0036 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=36>`__
     - ``[C iiij v]``
     - ``0036.g1.png`` (Fig. 35)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=36>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0036.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0036.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0036.notes.rst>`__
   * - `0037 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=37>`__
     - ``[C v]``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=37>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0037.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0037.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0037.notes.rst>`__
   * - `0038 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=38>`__
     - ``[C v v]``
     - ``0038.g1.png`` (Fig. 36)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=38>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0038.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0038.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0038.notes.rst>`__
   * - `0039 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=39>`__
     - ``[C vj]``
     - ``0039.g1.png`` (Fig. 37)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=39>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0039.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0039.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0039.notes.rst>`__
   * - `0040 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=40>`__
     - ``[C vj v]``
     - ``0040.g1.png`` (Fig. 38)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=40>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0040.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0040.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0040.notes.rst>`__
   * - `0041 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=41>`__
     - ``D``
     - ``0041.g1.png`` (Fig. 39)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=41>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0041.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0041.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0041.notes.rst>`__
   * - `0042 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=42>`__
     - ``[D v]``
     - ``0042.g1.png`` (Fig. 40)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=42>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0042.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0042.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0042.notes.rst>`__
   * - `0043 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=43>`__
     - ``D ij``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=43>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0043.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0043.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0043.notes.rst>`__
   * - `0044 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=44>`__
     - ``[D ij v]``
     - ``0044.g1.png`` (Fig. 41a); ``0044.g2.png`` (Fig. 41)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=44>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0044.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0044.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0044.notes.rst>`__
   * - `0045 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=45>`__
     - ``D iij``
     - ``0045.g1.png`` (Fig. 42)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=45>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0045.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0045.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0045.notes.rst>`__
