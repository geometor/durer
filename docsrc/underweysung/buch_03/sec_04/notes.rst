:layout: book
:canonical_id: III.Textura (Notes)
:breadcrumb_title: Notes
:order: 4
:type: notes
:excerpt: Unit-square combinatorial construction of Gothic Textura minuscules (i through s), the freer 3.5-square hand, the full Versalien and minuscule specimen plate, and Book III's colophon.
:folios: 0129, 0130, 0131, 0132
:folio: 0129–0132
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_03-sec_04-notes:

Notes — Modular Gothic Textura Minuscules, Specimen Plate & Book III Colophon
=============================================================================

Combinatorial Proof of Dürer's *Alte Textur* Counter Inequality
---------------------------------------------------------------

On folio ``0129``, Dürer deliberately abandons alphabetical order and opens his Gothic *Textura* construction with minuscule **i** (*"auß vrsach hie zům ersten das .i. für mich nemen zůmachen darumb das schier alle pustaben darauß gemacht mögen werden"*). Stacking three unit squares (*rechte Fierungen*, width :math:`w = 1`) and capping both ends with congruent :math:`45^\circ`-rotated unit squares (*Ort-Fierungen*), he immediately states a striking metric theorem when assembling **n** and **m** (:func:`~geometor.durer.typography.construct_durer_textura_minuscules`): *"so wirt das felt schlemer zwischen den zügen dann ein zug des pustaben preyt ist"* ("thus the interior white space between the strokes becomes narrower than one stroke of the letter is wide").

By the Pythagorean theorem (:ref:`Euclid I.47 <euclid:i.47>`), a :math:`45^\circ`-tilted unit square has horizontal span equal to its exact diagonal :math:`d = \sqrt{2}`. When two **i**-stems are placed so their upper and lower lozenge tips touch corner-to-corner, the center-to-center **stem pitch** is strictly :math:`p = \sqrt{2}`. Subtracting one stem width (:math:`w = 1`) leaves an exact interior white counter of

.. math::

   c_{\text{Textura}} = \sqrt{2} - 1 \approx 0.41421356 < 1,

yielding an exact black-to-white rhythm governed by the **silver ratio** :math:`\delta_S = 1 + \sqrt{2}`:

.. math::

   \frac{w}{c_{\text{Textura}}} = \frac{1}{\sqrt{2} - 1} = \sqrt{2} + 1 = \delta_S \approx 2.4142.

Modular Symmetry Operations and Printmaker's Reversal
-----------------------------------------------------

Every remaining minuscule across folios ``0129``–``0131`` is derived from the unit-square module through elementary discrete operations:

- **Vertical Stacking**: Short x-height letters use 3 upright squares (``i, n, m, r, u, v, w, x, c, e, t, o, a, s``), while ascenders and descenders stack 6 upright squares topped or bottomed by a diagonally mitered 7th square (``b, q, l, ſ, f, p``), or 4–5 squares (``h, y``).
- **Exact :math:`180^\circ` Inversion**: Dürer defines ``q`` in a single sentence as ``b`` turned upside down (*"so du diß .b. vmb kerst das oberst zů vnderst so ist es ein .q."*), forms the front stem of ``p`` as an inverted ``l``, and builds the top of ``o`` as an inverted mirror of its bottom.
- **Long ``ſ`` vs. Short ``s``**: Folio ``0130`` constructs tall medial long s (``.ſ.``) directly from ``l`` (and ``f`` from ``ſ``), reserving folio ``0131`` for the symmetrical double-lozenge construction of terminal short/round ``s`` (*Das kurtz .s.*).
- **Woodblock Reversal Slip in ``k`` (Folio ``0130``)**: When instructing the reader to attach the tilted diamond arm to the tall ``l``-stem of ``k``, Dürer writes *"zur lincken seytē"* ("on the left side"). Because a woodblock cutter carves every letter in mirror image so it prints right-reading on paper, the right side of a printed ``k`` stands on the *left* side of the wooden block—a telling workshop trace of Dürer's own habits as printmaker and designer.

From Medieval *Alte Textur* to Nuremberg *Freye Textur*
--------------------------------------------------------

On folio ``0131``, Dürer concludes Book III's prose by contrasting this dense medieval picket-fence hand with the contemporary *freye Textur* emerging in Nuremberg through his collaborations with master calligrapher :person:`Johann Neudörfer the Elder <neudorfer>` and blockcutter/punchcutter :person:`Hieronymus Andreae <andreae>`. Rather than offsetting the diamond lozenges to outer/inner trisection points, the freer hand centers them squarely atop the upright stem, elongates the stem height to :math:`3\frac{1}{2}` squares (*vierthalbe*), introduces split and flourished terminals (*züglein*, *spaldet sie*), and opens the white counter width to match a full stroke breadth (:math:`c = 1`), accompanied by ornate initial *Versalien* standing one-third taller than the minuscules (folio ``0132``, where ``Q`` is positioned after ``Z`` followed by an eight-petal floral rosette).

Munich BSB ``bsb00084858`` Collation Gap: Missing Leaf ``M ij``
---------------------------------------------------------------

In a complete copy of the 1525 Nuremberg *editio princeps* (:cite:`durer:1525`), leaf ``M ij`` (recto and verso) stands immediately between folio ``0131`` (``[M v]``) and folio ``0132`` (``M iij``), displaying the two full-page woodcut plates of the **old *Textura* minuscules** announced at the foot of folio ``0131`` (*"weyß mit den linien / vnd schwartz in rechter ordnung"*: white outline with modular grid squares and solid black specimens). In the digitized Munich exemplar ``bsb00084858``, **leaf ``M ij`` is wanting**, so scan ``0132`` passes directly to signed leaf ``M iij`` carrying the freer *Textura* & *Versalien* specimen plate (``0132.g1.png``) and Book III's colophon (*Hie endet sich das Dryt büchlein.*). Our exact symbolic diagram ``book3_textura_minuscules.svg`` reconstructs the missing *alte Textur* modular grid geometry directly from Dürer's surviving textual specifications on folio ``0129``.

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
   * - `0129 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=129>`__
     - ``[L vj v]``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=129>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0129.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0129.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0129.notes.rst>`__
   * - `0130 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=130>`__
     - ``M``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=130>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0130.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0130.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0130.notes.rst>`__
   * - `0131 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=131>`__
     - ``[M v]``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=131>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0131.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0131.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0131.notes.rst>`__
   * - `0132 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=132>`__
     - ``M iij``
     - ``0132.g1.png`` (Gothic Textura Specimen Plate)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=132>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0132.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0132.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0132.notes.rst>`__
