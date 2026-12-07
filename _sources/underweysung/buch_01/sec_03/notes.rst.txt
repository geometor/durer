:layout: book
:title: Notes — Figures 6–33
:canonical_id: I.6–33 (Notes)
:breadcrumb_title: Notes
:order: 3
:type: notes
:excerpt: Archimedean spirals, bishop's crozier volutes, two-view conical and cylindrical helices, egg curves, circular arc centers, and asymptotic eternal spirals.
:folios: 0010, 0011, 0012, 0013, 0014, 0015, 0016, 0017, 0018, 0019, 0020, 0021, 0022, 0023, 0024, 0025, 0026, 0027, 0028, 0029, 0030, 0031, 0032, 0033, 0034
:folio: 0010–0034
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_01-sec_03-notes:

Notes — Figures 6–33
====================

.. rubric:: Planar Spirals, Volutes, Spatial Helices & Graduated Curves

Exact Polar Stations of the 12-Sector Archimedean Spiral over Q(√3)
-------------------------------------------------------------------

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

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0010``–``0034`` · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/durer/tree/main/resources/underweysung/folios>`_ · `Edit this unit <https://github.com/geometor/durer/tree/main/docsrc/underweysung/buch_01/sec_03>`_.
