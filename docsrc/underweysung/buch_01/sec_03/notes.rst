:layout: book
:canonical_id: I.6–33 (Notes)
:breadcrumb_title: Notes
:order: 3
:type: notes
:excerpt: Archimedean spirals, bishop's crozier volutes, two-view conical and cylindrical helices, egg curves, circular arc centers, and asymptotic eternal spirals.
:folios: 0010, 0011, 0012, 0013, 0014, 0015, 0016, 0017, 0018, 0019, 0020, 0021, 0022, 0023, 0024, 0025, 0026, 0027, 0028, 0029, 0030, 0031, 0032, 0033, 0034
:folio: 0010–0034
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_01-sec_03-notes:

Notes — Planar Spirals, Volutes, Spatial Helices & Graduated Curves (Figs. 6–33)
================================================================================

Exact Polar Stations of the 12-Sector Archimedean Spiral over :math:`\mathbb{Q}(\sqrt{3})`
------------------------------------------------------------------------------------------

Dürer opens Book I's constructive repertoire with a compass-built semicircle volute (*hornaffen*,
Fig. 6, Folio ``0010``—note that woodblock reversal swaps lateral labels ``g`` and ``h`` relative
to the prose) before constructing the uniform twelve-sector :term:`Archimedean spiral
<schneckenlini>` (:person:`Archimedes <archimedes>`, :cite:`archimedes:spirals`, Figs. 7 & 7b,
Folios ``0010``–``0011``). Symbolically modeled in ``geometor.durer``
(:func:`~geometor.durer.conics_perspective.construct_durer_spiral_volute`), because

.. math::

   \cos(k \cdot 30^\circ),\, \sin(k \cdot 30^\circ) \in
   \left\{0,\, \pm\frac{1}{2},\, \pm\frac{\sqrt{3}}{2},\, \pm 1\right\}

for every integer :math:`k`, all 25 stations of Dürer's two-turn twelve-sector spiral

.. math::

   P_k = \left(\frac{k}{2}\cos\frac{k\pi}{6},\, \frac{k}{2}\sin\frac{k\pi}{6}\right)

lie entirely in the quadratic number field :math:`\mathbb{Q}(\sqrt{3})`, requiring zero
floating-point approximation in ``geometor.model``. On Folio ``0023`` (Figs. 19–20), Dürer recasts
the same uniform spiral using purely fixed-center compass stepping across 12 or 6 radial spokes
(*streim linien*), eliminating the revolving graduated straightedge altogether.

Projective Graduation, Gothic Ornament, and Spatial Helices
-----------------------------------------------------------

To overcome the rigid equidistance of the Archimedean spiral (*laufft nit parweis vbereinander*),
Dürer introduces in Fig. 8 (Folio ``0012``) a non-uniform ruler graduation projecting 24 equal
angular subdivisions of circular arc ``a.e`` from pole ``d`` onto vertical segment ``a.b``:

.. math::

   y_k = |ad| \tan(k\,\Delta\theta),

whose intervals expand progressively outward and tighten inward, yielding aesthetically tapered
volutes (Fig. 9), radiating armatures truncated by Gothic vesica-arch leaves (*bletter*, Figs.
10–11), a bishop's crozier (*Bischoffstab*, Figs. 12–13; note the 1525 compositor slip
``.1 / 2. vnd .3 / 5.`` for ``.1 / 3. vnd .3 / 5.`` on Folio ``0015``), and an architectural
foliage crocket (*laubbossen*, Fig. 14).

On Folios ``0017``–``0021`` (Figs. 15–17), Dürer elevates these planar curves into three dimensions
via **coupled orthographic plan and elevation** (:term:`nidergedruckter Grund
<nidergedruckter-grund>` → :term:`aufgezogner Grund <aufgezogner-grund>`), plotting first a rising
conical helix for spire spiral staircases (*schnecken styeg in ein důrn dach*, Figs. 15–16) and
then the cylindrical :term:`screw line <schrauffenlini>` (Fig. 17)—whose orthographic elevation is
the first systematically projected sine wave in print—applied directly to open-well stonemasons'
staircases (*verrückung der grundbretter*) and multi-start mechanical lifting screws. Immediately
afterward, Fig. 18 (Folio ``0022``) projects 12 equal arcs of quadrant ``a.b.c`` orthogonally onto
radius ``c.b`` and transfers those lengths across a 12-spoke semicircle, generating the cosine
spiral :math:`r(\phi) = R\cos(\phi/2)` for :math:`\phi \in [0, \pi]` (note the 1525 slip
``.2 / 5.`` for ``.2 / c.``).

Euclidean Constructions, Horn-Angle Tangency, and the Eternal Spiral
--------------------------------------------------------------------

Folios ``0024``–``0028`` gather essential straightedge-and-compass primitives:

- **Segment trisection** (Fig. 21, Folio ``0024``–``0025``) via central similarity from pole ``g``
  and via leaning a segment across four parallel lines (cf. :ref:`Euclid VI.9 <euclid:vi.9>` and
  :ref:`VI.10 <euclid:vi.10>`).
- **Perpendicular bisection** of straight segments and convex/concave circular arcs (Fig. 21, cf.
  :ref:`Euclid I.10 <euclid:i.10>` and :ref:`III.30 <euclid:iii.30>`), applied immediately to find
  the center of an arc (Fig. 23, cf. :ref:`Euclid III.1 <euclid:iii.1>` and :ref:`III.25
  <euclid:iii.25>`) and the circumcircle of three non-collinear points (Fig. 24, cf. :ref:`Euclid
  IV.5 <euclid:iv.5>`).
- **Multi-center compass egg curve** (*eyer lini*, Fig. 22, Folios ``0025``–``0026``), joined
  smoothly from circular arcs centered at ``5, a, b, f, g, i``—distinct from the conic *Eierlini*
  (ellipse) of Section 4.
- **Exact horn-angle tangency** (Fig. 25, Folios ``0027``–``0028``): because a very large circle
  and its tangent form an imperceptibly narrow horn angle (:ref:`Euclid III.16 <euclid:iii.16>`),
  Dürer drops perpendicular ``f.g`` to meet the arc at ``i``, draws parallel chord ``i.k``, forms
  rectangle ``h.l.k.i``, and bisects ``h.l`` by ``m.n`` to pin down exact tangency point ``o`` by
  symmetry (:ref:`Euclid III.18 <euclid:iii.18>`).

On Folios ``0028``–``0029``, Dürer enters the terrain of mathematical infinity: Fig. 26 exhibits a
pencil of rays from ``c`` to points ``1, 2, 3, ...`` on parallel ``a.b`` whose acute angle shrinks
forever without reaching zero, while **Fig. 27** defines an **eternal self-similar spiral** (*ein
ewige lini*) halving its turn spacing inward and expanding outward without beginning or end,
grasped solely by the intellect (*das fast allein der verstand*)—anticipating the logarithmic
spiral (:math:`r = a e^{b\theta}`) more than a century before Descartes (1638) and Torricelli.

Parametric Stepped Curves, Pure Projective Scales, and Affine Vault Stretching
------------------------------------------------------------------------------

Folios ``0029``–``0034`` systematically deform stepped arch profiles (Figs. 28–32) by progressively
shortening the ruler via an obtuse arc-triangle (Figs. 29–30; Folio ``0031`` has compositor slip
``aufs b.`` for ``aufs e.``) and then replacing the circular arc with a **pure straight-line
perspectivity** inside a 5:6 right triangle (Fig. 31) to produce a self-tapering curved tower roof
(*thuren dach*, Fig. 32). Section 3 closes on Folios ``0033``–``0034`` with **Fig. 33**, the
stonemasons' exact horizontal **affine elongation** :math:`(x, y) \mapsto (\lambda x, y)` mapping
a semicircle across 12 strips into a true semi-ellipse for stone vaulting (*gewelb*)—anticipating
the coordinate transformations later celebrated by :person:`D'Arcy Wentworth Thompson <thompson>`
(:cite:`thompson:1942`) and immediately preceding the three-dimensional conic sections of Section 4.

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
   * - `0010 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=10>`__
     - ``[A iij v]``
     - ``0010.g1.png`` (Fig. 6)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=10>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0010.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0010.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0010.notes.rst>`__
   * - `0011 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=11>`__
     - ``A iiij``
     - ``0011.g1.png`` (Fig. 7); ``0011.g2.png`` (Fig. 7b)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=11>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0011.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0011.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0011.notes.rst>`__
   * - `0012 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=12>`__
     - ``[A iiij v]``
     - ``0012.g1.png`` (Fig. 8)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=12>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0012.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0012.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0012.notes.rst>`__
   * - `0013 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=13>`__
     - ``[A v]``
     - ``0013.g1.png`` (Fig. 9); ``0013.g2.png`` (Fig. 10)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=13>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0013.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0013.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0013.notes.rst>`__
   * - `0014 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=14>`__
     - ``[A v v]``
     - ``0014.g1.png`` (Fig. 11)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=14>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0014.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0014.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0014.notes.rst>`__
   * - `0015 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=15>`__
     - ``[A vj]``
     - ``0015.g1.png`` (Fig. 12)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=15>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0015.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0015.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0015.notes.rst>`__
   * - `0016 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=16>`__
     - ``[A vj v]``
     - ``0016.g1.png`` (Fig. 13); ``0016.g2.png`` (Fig. 14)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=16>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0016.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0016.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0016.notes.rst>`__
   * - `0017 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=17>`__
     - ``B``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=17>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0017.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0017.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0017.notes.rst>`__
   * - `0018 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=18>`__
     - ``[B v]``
     - ``0018.g1.png`` (Fig. 15)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=18>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0018.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0018.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0018.notes.rst>`__
   * - `0019 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=19>`__
     - ``B ij``
     - ``0019.g1.png`` (Fig. 16)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=19>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0019.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0019.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0019.notes.rst>`__
   * - `0020 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=20>`__
     - ``[B ij v]``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=20>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0020.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0020.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0020.notes.rst>`__
   * - `0021 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=21>`__
     - ``B iij``
     - ``0021.g1.png`` (Fig. 17)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=21>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0021.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0021.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0021.notes.rst>`__
   * - `0022 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=22>`__
     - ``[B iij v]``
     - ``0022.g1.png`` (Fig. 18)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=22>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0022.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0022.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0022.notes.rst>`__
   * - `0023 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=23>`__
     - ``B iiij``
     - ``0023.g1.png`` (Fig. 19)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=23>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0023.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0023.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0023.notes.rst>`__
   * - `0024 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=24>`__
     - ``[B iiij v]``
     - ``0024.g1.png`` (Fig. 20)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=24>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0024.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0024.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0024.notes.rst>`__
   * - `0025 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=25>`__
     - ``[B v]``
     - ``0025.g1.png`` (Fig. 21)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=25>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0025.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0025.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0025.notes.rst>`__
   * - `0026 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=26>`__
     - ``[B v v]``
     - ``0026.g1.png`` (Fig. 22); ``0026.g2.png`` (Fig. 23)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=26>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0026.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0026.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0026.notes.rst>`__
   * - `0027 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=27>`__
     - ``[B vj]``
     - ``0027.g1.png`` (Fig. 24)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=27>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0027.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0027.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0027.notes.rst>`__
   * - `0028 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=28>`__
     - ``[B vj v]``
     - ``0028.g1.png`` (Fig. 25)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=28>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0028.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0028.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0028.notes.rst>`__
   * - `0029 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=29>`__
     - ``C``
     - ``0029.g1.png`` (Fig. 26); ``0029.g2.png`` (Fig. 27)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=29>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0029.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0029.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0029.notes.rst>`__
   * - `0030 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=30>`__
     - ``[C v]``
     - ``0030.g1.png`` (Fig. 28)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=30>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0030.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0030.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0030.notes.rst>`__
   * - `0031 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=31>`__
     - ``C ij``
     - ``0031.g1.png`` (Fig. 29); ``0031.g2.png`` (Fig. 30)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=31>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0031.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0031.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0031.notes.rst>`__
   * - `0032 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=32>`__
     - ``[C ij v]``
     - ``0032.g1.png`` (Fig. 31)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=32>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0032.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0032.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0032.notes.rst>`__
   * - `0033 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=33>`__
     - ``C iij``
     - ``0033.g1.png`` (Fig. 32)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=33>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0033.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0033.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0033.notes.rst>`__
   * - `0034 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=34>`__
     - ``[C iij v]``
     - ``0034.g1.png`` (Fig. 33)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=34>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0034.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0034.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0034.notes.rst>`__
