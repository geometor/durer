:layout: book
:canonical_id: IV.44–51 (Notes)
:breadcrumb_title: Notes
:order: 2
:type: notes
:excerpt: Neusis cube doubling, tripling, and quadrupling via Sporus, Plato's mechanical square, and Hero of Alexandria's Euclidean proof, culminating in the 1-to-100-pound cannonball gauge.
:folios: 0147, 0148, 0149, 0150, 0151, 0152, 0153, 0154, 0155
:folio: 0147–0155
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_04-sec_02-notes:

Notes — The Delian Altar: Doubling the Cube & Cannonball Scaling (Figs. 44–51b)
===============================================================================

Two Mean Proportionals & Wantzel's Cubic Impossibility
------------------------------------------------------

The classical **Delian Problem** (*Duplicatio Cubi*) asks for the edge length :math:`x` of a cube whose volume is :math:`k` times that of a given cube of edge :math:`g`, namely :math:`x^3 = k\,g^3`. Following Hippocrates of Chios and the tradition transmitted by :person:`Vitruvius <vitruvius>` (:cite:`vitruvius:architectura`), :person:`Pappus <pappus>` (:cite:`pappus:synagoge`), and Eutocius of Ascalon (accessed by Dürer through :person:`Willibald Pirckheimer's <pirckheimer>` Greek-Latin library in Nuremberg), Dürer reduces solid multiplication to inserting **two mean proportionals** :math:`c, d` between two given unequal segments :math:`g` and :math:`e = k\,g`:

.. math::

   \frac{g}{c} = \frac{c}{d} = \frac{d}{e}
   \implies c^2 = gd, \quad d^2 = ce
   \implies c^3 = g^2 e = k\,g^3
   \implies c = g\,\sqrt[3]{k}.

Taking :math:`g = 1` and :math:`e = 2` yields :math:`c = \sqrt[3]{2}` and :math:`d = \sqrt[3]{4}`, so :math:`\operatorname{Vol}(c)/\operatorname{Vol}(g) = c^3/g^3 = 2` identically. Because the minimal polynomial :math:`x^3 - 2` is irreducible over :math:`\mathbb{Q}` of degree :math:`3 \neq 2^m`, :person:`Pierre Laurent Wantzel <wantzel>` (:cite:`wantzel:1837`) and :person:`Felix Klein <klein>` (:cite:`klein:1895`) proved that :math:`\sqrt[3]{2}` cannot lie in any iterated quadratic field tower reachable by unmarked straightedge and compass alone. Accordingly, every single one of Dürer's three Book IV methods necessarily introduces an **extra-Euclidean mechanical or *neusis* step**:

1. **Sporus / Pappus Graduated-Ruler *Neusis* (Figs. 44–46, folios ``0146``–``0149``)**: Setting :math:`k` unit cubes vertically (:math:`a.c = k` with lowest unit :math:`b.c = 1`) as radius of a semicircle of radius :math:`R = k`, chord :math:`e.b.f` cuts the vertical axis at height :math:`1`. Pivoting a symmetrically graduated :term:`straightedge <richtscheyt>` at the left diameter endpoint until the midpoint lies on the vertical axis and :math:`g.h = h.i` solves a cubic *neusis* yielding :math:`h.c = k^{2/3}` (the larger mean proportional for :math:`1` and :math:`k^2`—or equivalently :math:`\sqrt[3]{k^2}` for unit edge :math:`1`). Dürer then extracts the geometric mean :math:`\sqrt{1 \cdot h.c} = k^{1/3}` via a single Euclidean semicircle (:ref:`Euclid VI.13 <euclid:vi.13>`), producing :math:`\sqrt[3]{2}`, :math:`\sqrt[3]{3}`, and :math:`\sqrt[3]{4}` directly!
2. **Plato's Mechanical Carpenter's Square (Fig. 50, folios ``0152``–``0153``)**: Arranging orthogonal legs :math:`g.b = g` and :math:`b.e = e` along perpendicular axes and sliding the slotted :term:`carpenter's square <winckelmess>` ``r.p.q`` and its parallel crossbar ``t.s`` until right triangles :math:`\triangle g.c.d` (right angle at :math:`c`) and :math:`\triangle c.d.e` (right angle at :math:`d`) close simultaneously forces altitude-on-hypotenuse similarity by :ref:`Euclid VI.8 <euclid:vi.8>`, immediately yielding :math:`g.b : c.b = c.b : d.b = d.b : e.b`.
3. **Hero of Alexandria's Rectangular *Neusis* (Fig. 51, folios ``0153``–``0154``)**: Completing rectangle ``a.b.g.d`` on given orthogonal segments ``a.b`` and ``b.g`` with diagonal center ``e``, pivoting a straightedge through corner ``b`` until ``e.h = e.z`` (verified by circular arc around ``e``) yields the two mean proportionals ``a.h`` and ``g.z``. Dürer reproduces Hero's full deductive chain: perpendicular ``e.t`` bisects ``d.g`` via :ref:`Euclid VI.2 <euclid:vi.2>`; adding :math:`t.e^2` to the rectangle-plus-square identity (:ref:`Euclid II.6 <euclid:ii.6>`) equates :math:`d.z \cdot z.g + e.g^2 = e.z^2` and :math:`d.h \cdot h.a + a.e^2 = e.h^2`; equality of radii (:math:`e.h = e.z`, :math:`e.a = e.g`) implies equal rectangle areas :math:`d.z \cdot z.g = d.h \cdot h.a` (which Dürer invites craftsmen to verify concretely by squaring both rectangles using his Book II Fig. 31 mean-proportional construction, :ref:`Euclid II.14 <euclid:ii.14>`); reciprocal sides follow by :ref:`Euclid VI.15 <euclid:vi.15>`, and similar right triangles complete the continual proportion :math:`a.b : a.h = a.h : g.z = g.z : g.b` by :ref:`Euclid VI.4 <euclid:vi.4>`.

Homothetic Charts, Iterative Wedges & Cannonball Calibration (Figs. 47–49, 51b)
-------------------------------------------------------------------------------

Once the base ratios :math:`1 : \sqrt[3]{2} : \sqrt[3]{3} : \sqrt[3]{4}` are constructed once on paper, Dürer eliminates all further *neusis* iteration by introducing two purely linear workshop nomograms:

- **Proportional Scaling Chart (Fig. 47, folios ``0149``–``0150``)**: Nesting the four reference cube faces in a right angle along :term:`diagonal <ortstrich>` ``e.h`` and projecting vertical parallels ``1, 2, 3, 4`` allows any arbitrary given cube edge ``a1`` to be scaled to :math:`2\times, 3\times, 4\times` volume by a single oblique ray ``e.a.b.c.d.g`` via triangle similarity (:ref:`Euclid VI.4 <euclid:vi.4>`).
- **Geometric-Progression Wedges (Figs. 48–49, folios ``0150``–``0152``)**: Placing any two cubes of known volume ratio :math:`1:k` (such as :math:`1:2` in Fig. 48 or :math:`1:3` in Fig. 49) along vertical axis ``a.b`` defines two converging rays ``z.x`` and ``z.r`` through their outer corners; stepping horizontally and vertically between the rays generates an unbounded geometric progression of cube edges :math:`\dots, k^{-1/3}, 1, k^{1/3}, k^{2/3}, k, \dots` upward and downward toward apex ``z``.
- **Artillery & Bell-Foundry Calibration (Fig. 51b, folios ``0154``–``0155``)**: By :ref:`Euclid XII.18 <euclid:xii.18>`, spheres stand to one another in the triplicate ratio of their diameters (:math:`V \propto d^3`), and therefore a sphere inscribed in a cube scaled by volume factor :math:`n` weighs exactly :math:`n` times as much in homogeneous cast iron, lead, or bronze. Dürer's closing example of scaling a one-pound cannonball (*püxen kugel*) up to 100 pounds connects Greek solid geometry directly to sixteenth-century Nuremberg *Büchsenmeister* caliber gauges (*Kaliberstab*) and bell-founding practice.

Philological & Archival Notes (Folios ``0146``–``0155``)
--------------------------------------------------------

- **Folio ``0146`` (``[N v]`` — Delian Legend & Section Boundary)**: The Delian Altar narrative opens on the lower half of folio ``0146`` immediately beneath Fig. 43 and continues mid-sentence onto folio ``0147``. Notice Dürer's subtle compression of the classical legend: whereas the Greek tradition relates that the Delians either placed a second equal cube atop the first (making a :math:`1 \times 1 \times 2` cuboid, losing cubic shape) or doubled each edge (making an eightfold cube), Dürer blends both motifs (*"legten jn auf den selben... sonder hetten den altar gar vill grösser dann noch einmal gemach"*). Famous 1525 compositor errors on ``0146`` include ``sparch`` (metathesis for *sprach* in *"in Teutscher sparch"*) and ``dnrch`` (inverted ``u`` for *durch*).
- **Folio ``0150`` (``O`` — Fig. 48 Ray Label)**: In line 29, the 1525 compositor inadvertently printed ``an die lini .z.r.`` instead of ``.z.x.`` for the upward vertical step from ``l`` to ``m`` (the outer ray is ``z.r`` and the inner ray is ``z.x``, as confirmed by Fig. 48 and folio ``0151``'s descending step).
- **Folio ``0152`` (``O ij`` — Plato's Proportion)**: Line 21 prints ``daruub`` (for *darumb*) and line 22 prints ``.d.b. zů .c.b.`` where ``.d.b. zů .e.b.`` (or ``.b.e.``) is mathematically required by :ref:`Euclid VI.8 <euclid:vi.8>`.
- **Folios ``0153``–``0154`` (``[O ij v]``–``O iij`` — Hero's Proof)**: Folio ``0153`` prints ``.t.z.`` three times where ``.d.z.`` is required by the rectangle identity (alongside correct ``.d.z.`` in line 26 and ``.d.z.g.`` in line 37), plus inverted-letter ``qnadrangel``; folio ``0154`` prints ``quadrangel hal`` (wrong sort ``l`` for ``t`` in *hat*).
- **Folio ``0155`` (``[O iij v]`` — Boundary with Section 3)**: The top half of folio ``0155`` carries unnumbered **Fig. 51b** (1–4 lb cannonballs inside cubes), while its lower half launches Dürer's treatise on painting solids, light, and shadow (*"SO jch daforen manicherley corpora..."*), which flows seamlessly into Section 3's cube sciagraphy on folio ``0156``.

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
   * - `0147 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=147>`__
     - ``[N v v]``
     - ``0147.g1.png`` (Fig. 44)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=147>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0147.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0147.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0147.notes.rst>`__
   * - `0148 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=148>`__
     - ``[N vj]``
     - ``0148.g1.png`` (Fig. 45)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=148>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0148.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0148.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0148.notes.rst>`__
   * - `0149 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=149>`__
     - ``[N vj v]``
     - ``0149.g1.png`` (Fig. 46)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=149>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0149.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0149.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0149.notes.rst>`__
   * - `0150 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=150>`__
     - ``O``
     - ``0150.g1.png`` (Fig. 47)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=150>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0150.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0150.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0150.notes.rst>`__
   * - `0151 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=151>`__
     - ``[O v]``
     - ``0151.g1.png`` (Fig. 48)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=151>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0151.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0151.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0151.notes.rst>`__
   * - `0152 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=152>`__
     - ``O ij``
     - ``0152.g1.png`` (Fig. 49)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=152>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0152.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0152.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0152.notes.rst>`__
   * - `0153 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=153>`__
     - ``[O ij v]``
     - ``0153.g1.png`` (Fig. 50)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=153>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0153.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0153.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0153.notes.rst>`__
   * - `0154 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=154>`__
     - ``O iij``
     - ``0154.g1.png`` (Fig. 51)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=154>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0154.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0154.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0154.notes.rst>`__
   * - `0155 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=155>`__
     - ``[O iij v]``
     - ``0155.g1.png`` (Fig. 51b)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=155>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0155.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0155.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0155.notes.rst>`__
