:layout: book
:canonical_id: II.9–20 (Notes)
:breadcrumb_title: Notes
:order: 2
:type: notes
:excerpt: Constructions of regular 3- through 16-gons contrasting Ptolemy's exact golden-ratio pentagon with Dürer's fixed-aperture rusty-compass pentagon and workshop heptagon.
:folios: 0057, 0058, 0059, 0060, 0061
:folio: 0057–0061
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_02-sec_02-notes:

Notes — Demonstrative vs. Mechanice Regular Polygons & the Rusty Compass (Figs. 9–20)
=====================================================================================

Epistemological Classification: *Demonstrative* vs. *Mechanice*
---------------------------------------------------------------

Book II, Figs. 9–20 (*Folios 0057–0061*, Sig. ``E iij`` – ``[E v]``) mark a watershed in the
history of practical mathematics: Dürer explicitly separates constructions backed by rigorous
Euclidean proof (:term:`demonstrative <demonstrative>`) from rapid craftsman rules (*mechanice*,
literally "by workshop practice / approximately"). Every *demonstrative* construction in this
section corresponds directly to :person:`Euclid's <euclid>` *Elements* (:cite:`euclid:elements`)
and :person:`Ptolemy's <ptolemy>` *Almagest* I.10:

- **Hexagon & Equilateral Triangle (Figs. 9–10)**: Exact via :ref:`Euclid IV.15 <euclid:iv.15>`,
  exploiting the identity that the chord of :math:`60^\circ` equals the circumradius.
- **Square, Octagon & Hexadecagon (Figs. 13–14)**: Exact via perpendicular diameters
  (:ref:`Euclid IV.6 <euclid:iv.6>`) and successive arc bisections (:ref:`Euclid I.9 <euclid:i.9>`).
- **Pentagon & Decagon (Fig. 15)**: Exact :math:`\mathbb{Q}(\phi)` chord construction after
  :person:`Ptolemy <ptolemy>` (*Almagest* I.10), equivalent to :ref:`Euclid II.11 <euclid:ii.11>`,
  :ref:`Euclid IV.11 <euclid:iv.11>`, and :ref:`Euclid XIII.10 <euclid:xiii.10>`: for unit circle
  radius :math:`R = 1`, midpoint :math:`e = (\frac{1}{2}, 0)` and pole :math:`d = (0, 1)` give
  :math:`|ed| = \frac{\sqrt{5}}{2}`, so swinging arc ``d.f`` onto diameter ``b.c`` yields exact
  decagon side :math:`|fa| = \frac{\sqrt{5}-1}{2} = \phi^{-1}` and exact pentagon side
  :math:`|fd| = \sqrt{1 + \phi^{-2}} = \frac{\sqrt{10 - 2\sqrt{5}}}{2}`.
- **Pentadecagon (Fig. 17)**: Exact via :ref:`Euclid IV.16 <euclid:iv.16>`, bisecting the arc
  difference :math:`\frac{1}{3} - \frac{1}{5} = \frac{2}{15}` to obtain :math:`\frac{1}{15}`.

Exact Radical Audit of Dürer's Rusty-Compass Pentagon (Fig. 16)
---------------------------------------------------------------

Why did :person:`Dürer <durer>` present *two* pentagon constructions back-to-back on folios
``0058``–``0059`` (Figs. 15 and 16)? While Figure 15 gives :person:`Ptolemy's <ptolemy>` exact
golden-ratio chord over :math:`\mathbb{Q}(\phi)`, Figure 16 requires **never changing the compass
opening** (*auß vnuerruckten zirckel*)—a classic medieval stonemasons' and Islamic workshop
protocol tracing back to :person:`Abū al-Wafāʾ <abu-l-wafa>` (:cite:`abulwafa:craftsmen`) and
:person:`Matthäus Roriczer <roritzer>` (:cite:`roritzer:1487`), which Hermann Staigmüller
(:cite:`staigmuller:1891`) and :person:`Émile Lemoine <lemoine>` (:cite:`lemoine:1902`) celebrated
as a milestone of constructive simplicity.

In :func:`~geometor.durer.polygons.construct_durer_vs_euclid_pentagon`, let the given base be
:math:`A = (0, 0)` and :math:`B = (1, 0)` with fixed unit aperture :math:`R = 1`:

- The vesica intersections are :math:`C = \left(\frac{1}{2}, \frac{\sqrt{3}}{2}\right)` and
  :math:`D = \left(\frac{1}{2}, -\frac{\sqrt{3}}{2}\right)`.
- The third unit circle centered at :math:`D` meets :math:`\bigcirc(A, 1)` at
  :math:`E = \left(\frac{1}{2} - \frac{\sqrt{3}}{2},\, \frac{1}{2} - \frac{\sqrt{3}}{2}\right)` and
  meets the vertical axis :math:`CD` at :math:`G = \left(\frac{1}{2},\, 1 - \frac{\sqrt{3}}{2}\right)`.
- Since :math:`\Delta x = x_G - x_E = \frac{\sqrt{3}}{2}` and :math:`\Delta y = y_G - y_E = \frac{1}{2}`,
  ray :math:`EG` makes an exact :math:`30^\circ` angle with the horizontal. Intersecting ray
  :math:`EG` with :math:`\bigcirc(B, 1)` yields the closed-form nested quadratic coordinates of
  vertex :math:`H_{\text{Dürer}}`:

.. math::

   H_{\text{Dürer}} = \left(\frac{5}{8} + \frac{\sqrt{3}\,\sqrt{6\sqrt{3} - 4}}{8},\;
   \frac{7}{8} - \frac{\sqrt{3}}{2} + \frac{\sqrt{6\sqrt{3} - 4}}{8}\right),

and by bilateral reflection :math:`I_{\text{Dürer}} = (1 - x_H, y_H)`. Stepping unit circles from
:math:`I_{\text{Dürer}}` and :math:`H_{\text{Dürer}}` closes at apex
:math:`K_{\text{Dürer}} = \left(\frac{1}{2}, y_K\right)`.

Symbolic verification in ``geometor.durer`` proves:

1. **Exact Equilateral Side Quadrances**: Every edge
   :math:`AB, BH_{\text{Dürer}}, H_{\text{Dürer}}K_{\text{Dürer}}, K_{\text{Dürer}}I_{\text{Dürer}}, I_{\text{Dürer}}A`
   has exact quadrance :math:`Q = 1`.
2. **Non-Equiangularity (+21.97 Arcminutes)**: Whereas Euclid's :math:`\mathbb{Q}(\phi)` pentagon
   has all five interior angles equal to :math:`108^\circ` (interior line spread
   :math:`s = \frac{5 + \sqrt{5}}{8}`), Dürer's pentagon has interior angles:

   - At base vertices :math:`A, B`: :math:`108.36612^\circ` (:math:`+0.36612^\circ = +21.97'` too wide),
   - At shoulder vertices :math:`I_{\text{Dürer}}, H_{\text{Dürer}}`: :math:`107.03899^\circ` (:math:`-57.66'`),
   - At apex :math:`K_{\text{Dürer}}`: :math:`109.18978^\circ` (:math:`+1^\circ 11.39'`).

Within twenty-five years of Dürer's book, :person:`Lodovico Ferrari <ferrari>` and
:person:`Gerolamo Cardano <cardano>` proved that even the exact :math:`\mathbb{Q}(\phi)` pentagon
can be constructed with straightedge and a single fixed compass opening, albeit requiring far more
circles than Dürer's five-circle workshop layout.

Gauss–Wantzel Audit of the Heptagon, Nonagon, 11-gon, 13-gon & Arc Trisection
-----------------------------------------------------------------------------

None of the regular 7-, 9-, 11-, or 13-gons—nor general angle trisection—can be constructed by
unmarked straightedge and compass, because :math:`\varphi(n)` is not a power of :math:`2`
(:person:`Gauss <gauss>` :cite:`gauss:1801`; :person:`Wantzel <wantzel>` :cite:`wantzel:1837`;
:person:`Klein <klein>` :cite:`klein:1895`). Dürer's explicit *mechanice* classifications are
completely vindicated by exact algebraic auditing:

- **Workshop Heptagon (Figs. 11 & 15)**: For a regular heptagon inscribed in the unit circle
  :math:`R = 1`, setting :math:`\theta = \frac{2\pi}{7}` gives chord quadrance
  :math:`q = 4\sin^2\frac{\pi}{7} = 2 - 2\cos\frac{2\pi}{7}`. Substituting :math:`t = 2 - q` into
  :math:`t^3 + t^2 - 2t - 1 = 0` yields the minimal polynomial of the heptagon's side quadrance
  (:func:`~geometor.durer.polygons.construct_durer_heptagon_workshop`):

  .. math::

     P_7(q) = q^3 - 7q^2 + 14q - 7 = 0.

  By **Eisenstein's criterion** at :math:`p = 7`, :math:`P_7(q)` is irreducible over
  :math:`\mathbb{Q}` of degree :math:`3 \neq 2^k`. Evaluating :math:`P_7` at Dürer's
  half-equilateral quadrance :math:`Q_{\text{Dürer}} = \left(\frac{\sqrt{3}}{2}\right)^2 = \frac{3}{4}`
  yields the remarkably small exact rational residual

  .. math::

     P_7\!\left(\frac{3}{4}\right) = \frac{27}{64} - \frac{63}{16} + \frac{21}{2} - 7 = -\frac{1}{64},

  corresponding to a relative chord error of :math:`-0.2008\%` (less than :math:`0.2\text{ mm}` on
  a :math:`100\text{ mm}` radius circle).
- **Three-Vesica Nonagon** (*Fischblosen*, Fig. 18): In the outer unit circle centered at
  :math:`a = (0, 0)` with upper vertex :math:`b = (0, 1)`, the unchanged-compass vesica arcs have
  centers at :math:`\left(\pm\frac{\sqrt{3}}{2}, \frac{1}{2}\right)`. Cutting the upper lens at
  trisection point ``2`` (:math:`y = \frac{1}{3}`) yields
  :math:`x_f = \frac{\sqrt{35} - 3\sqrt{3}}{6} \approx 0.11999`, inner circle radius
  :math:`r = \sqrt{x_f^2 + \frac{1}{9}} \approx 0.35427`, and chord-to-radius ratio
  :math:`\frac{2x_f}{r} \approx 0.67738` versus the exact :math:`2\sin 20^\circ \approx 0.68404`
  (central angle :math:`39.594^\circ` vs. :math:`40^\circ`, error :math:`-24.36'`, or
  :math:`-0.974\%`).
- **Hendecagon & Tridecagon (Fig. 19)**: Taking :math:`\frac{1}{4}(2R) \cdot \frac{9}{8} = \frac{9}{16}R = 0.5625\,R`
  approximates the 11-gon chord :math:`2\sin\frac{\pi}{11} \approx 0.56347\,R` within
  :math:`-0.1713\%`. Taking half the radius :math:`\frac{1}{2}R` for the 13-gon approximates
  :math:`2\sin\frac{\pi}{13} \approx 0.47863\,R` to :math:`+4.46\%`—the coarsest workshop rule in
  Book II, which Dürer candidly labels *mechanice vnd nit demonstratiue*.
- **Arc Trisection (Fig. 20)**: Dürer's two-stage chord-trisection refinement avoids cubic neusis
  and yields a practical workshop subdivision of moderate arcs, closing with the explicit warning
  *"wer es will geneuer haben / der such es demonstratiue"* ("whoever wishes it more exact, let him
  seek it *demonstrative*").

Philological Notes & 1525 Author's Errata (Folio 0169)
------------------------------------------------------

Two of Dürer's thirteen printed errata on folio ``0169`` directly address Sig. ``[E iiij]`` (folio
``0059``):

1. **Fig. 15 Missing Segment** (``d.e.``): On folio ``0058``, the 1525 text mentions drawing line
   ``e.d.`` two sentences *before* defining ``e`` as the midpoint of ``a.c.``, and the blockcutter
   omitted ``d.e.`` on folio ``0059``. Dürer corrected this on folio ``0169``: *"Jm. E. am vierten
   plat in der fünftzeheten figur im ersten cirkel soll. d. e. mit einer lini zůsamen gezogen
   werden."*
2. **Fig. 16 Missing Letter Labels**: Immediately below on folio ``0169``, Dürer notes that the
   woodblock of Fig. 16 (folio ``0059``) lacks several letters cited in the prose: *"Es sollen auch
   im obgemelten plat die pustaben in der sechtzeheten figur die jr schrift anzeyget hinzů gesetzt
   werden."*
3. **Minor Compositor Quirks**: Folio ``0057`` sets ``eim`` (*ein*), turned-``u`` ``anch`` (*auch*)
   and ``fignr`` (*figur*); folio ``0058`` runs together ``eyne,`` (*eyn e,*); and folio ``0061``
   omits ``n`` in ``puckten.d.``.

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
   * - `0057 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=57>`__
     - ``E iij``
     - ``0057.g1.png`` (Fig. 9); ``0057.g2.png`` (Fig. 10); ``0057.g3.png`` (Fig. 11); ``0057.g4.png`` (Fig. 12)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=57>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0057.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0057.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0057.notes.rst>`__
   * - `0058 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=58>`__
     - ``[E iij v]``
     - ``0058.g1.png`` (Fig. 13); ``0058.g2.png`` (Fig. 14)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=58>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0058.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0058.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0058.notes.rst>`__
   * - `0059 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=59>`__
     - ``[E iiij]``
     - ``0059.g1.png`` (Fig. 15); ``0059.g2.png`` (Fig. 16)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=59>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0059.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0059.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0059.notes.rst>`__
   * - `0060 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=60>`__
     - ``[E iiij v]``
     - ``0060.g1.png`` (Fig. 17); ``0060.g2.png`` (Fig. 18)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=60>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0060.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0060.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0060.notes.rst>`__
   * - `0061 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=61>`__
     - ``[E v]``
     - ``0061.g1.png`` (Fig. 19); ``0061.g2.png`` (Fig. 20)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=61>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0061.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0061.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0061.notes.rst>`__
