:layout: book
:title: Notes — Figures 20–27
:canonical_id: III.20–27 (Notes)
:breadcrumb_title: Notes
:order: 2
:type: notes
:excerpt: Equinoctial, horizontal, mural, and chamfered polyhedral sundials calibrated to Nuremberg's 49° latitude (including cancel-slip states of Fig. 26) and equal-visual-angle letter scaling.
:folios: 0100, 0101, 0102, 0103, 0104, 0105, 0106, 0107
:folio: 0100–0107
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_03-sec_02-notes:

Notes — Figures 20–27
=====================

.. rubric:: Nuremberg Sundials (49° Pole) & Optical Tower Inscription Scaling

Gnomonic Trigonometry of the Nuremberg 49° Analemma
---------------------------------------------------

To equip stonemasons, painters, and joiners to lay out accurate twelve-hour sundials without spherical trigonometry, Dürer opens Section 2 (folio ``0100``, Fig. 20) by recapitulating the classical compass-and-straightedge construction of a perpendicular from an external point ``c`` onto a line ``a.b.`` (:ref:`Euclid I.12 <euclid:i.12>`). He then constructs a :math:`90^\circ` master quadrant (Fig. 21, folio ``0101``) subdivided strictly through workshop-friendly integer factors,

.. math::

   90^\circ = 3 \times 3 \times 2 \times 5,

and sets Nuremberg's polar altitude at :math:`\varphi = 49^\circ` (within half a degree of modern Nuremberg's :math:`49^\circ 27'\,\text{N}` and matching contemporary Nuremberg astronomical tables from Regiomontanus and Johannes Werner), leaving co-latitude :math:`90^\circ - \varphi = 41^\circ` for the equinoctial elevation above the horizon.

In the master construction of Figs. 21–23 (folios ``0101``–``0102``), the right triangle :math:`\triangle aed` (with hypotenuse :math:`|ad| = R` along the *axis mundi*, vertical wall-line *muralis* :math:`|de| = R\sin\varphi`, horizontal base :math:`|ae| = R\cos\varphi`, and altitude to the hypotenuse :math:`|ef| = R\sin\varphi\cos\varphi` along the *aequinoctialis*) encodes the exact projective gnomonic laws of classical sundial design (compare :person:`Vitruvius <vitruvius>` :cite:`vitruvius:architectura`, Book IX, *Analemma*):

- **Equinoctial Dial (center ``m``, radius :math:`r_{\text{eq}} = |ef|`)**: Uniform :math:`15^\circ` solar hour rays intersect the parallel tangents ``p.q.`` and ``r.s.`` at horizontal offsets :math:`x_k = |ef|\tan(k \cdot 15^\circ)` for :math:`k = 0, \pm 1, \dots, \pm 5`.
- **Prime-Vertical South Wall Dial (center ``v`` at distance :math:`|vn| = |de|` from tangent ``p.q.``)**: Connecting ``v`` to the same tangent intercepts :math:`x_k` yields wall hour angles satisfying

  .. math::

     \tan H_{\text{south}}(k) = \frac{x_k}{|de|} = \frac{|ef|}{|de|}\tan(k \cdot 15^\circ) = \cos 49^\circ \tan(k \cdot 15^\circ).

- **Horizontal Dial (center ``x`` at distance :math:`|xo| = |ae|` from tangent ``r.s.``)**: Connecting ``x`` to the intercepts along ``r.s.`` yields horizontal hour angles satisfying

  .. math::

     \tan H_{\text{horiz}}(k) = \frac{x_k}{|ae|} = \frac{|ef|}{|ae|}\tan(k \cdot 15^\circ) = \sin 49^\circ \tan(k \cdot 15^\circ).

By inscribing the :math:`49^\circ` world axis and :math:`41^\circ` equinoctial inside a square cube face ``k.l.m.n.`` and slicing along their four perpendicular tangents (Figs. 24–25, folios ``0103``–``0104``), Dürer converts these planar constructions into an eight-faced chamfered polyhedral sundial block whose faces automatically receive horizontal, vertical North/South, polar, equinoctial, and East/West dials simultaneously.

Archival Audit: The Leaf ``K`` Recto Cancel Slip (*Überklebung*, Folios ``0105``–``0106``)
------------------------------------------------------------------------------------------

A celebrated bibliographic feature of the 1525 Nuremberg *editio princeps* (:cite:`durer:1525`) is preserved in full dual exposure in the Munich BSB exemplar ``bsb00084858`` across scans ``0105`` and ``0106``, both photographing the **same physical leaf ``K`` recto**:

- **Folio ``0105`` (Cancel Slip Closed)**: Displays the contemporary Nuremberg printshop correction flap (*Überklebung*) pasted directly over Fig. 26 (the north-facing under-earth equinoctial dial). The narrower replacement woodcut adds explicit geometric lettering (``a``, ``b``) and two letterpress style instructions beneath it (*".a.b. ist die leng des stils."* / *"a. ist der punct dorin der stil aufgericht sten soll."*), while its upper pasted edge partially covers the middle of letterpress line 2 on the underlying sheet.
- **Folio ``0106`` (Cancel Slip Lifted)**: Captures leaf ``K`` recto with the pasted flap folded open to the right margin, revealing both the original cancelled four-column × two-row grid woodcut of Fig. 26 (``0106.g1.png``) and the full underlying second line of prose (*"des still leng nym auß dem mitlen centro biß an die lini achte vnd viere"*).

Both woodcut states are presented in the English track alongside Fig. 27 (declining and inclining wall dials). In the closing remark of leaf ``K`` recto, where Dürer notes that sundials are merely an incidental addition (*ein Zufall*) rather than his primary theme, the 1525 compositor set ``die weyß`` in error for *die weyl* / *dieweil* ("because").

Projective Collineation in Optical Tower Inscription Scaling (Folio ``0107``)
-----------------------------------------------------------------------------

Folio ``0107`` (``[K v]``) forms the conceptual hinge between architecture, gnomonics, and typography. Setting observer eye point ``c`` opposite vertical tower wall ``a.b.`` and dividing circular arc ``b.e.`` into equal angular increments :math:`\Delta\theta`, Dürer projects sight-rays onto the wall at monotonically growing elevations

.. math::

   h_k = D \tan(\theta_0 + k\,\Delta\theta),

so that every ascending band of lettering—or every tier of architectural sculpture (*Bildwercken*)—subtends an identical visual angle at eye ``c`` and reads with uniform apparent height from ground level. Cutting the same pencil of rays with any parallel vertical rod ``f.g.`` transfers the exact proportional division across arbitrary scales via :ref:`Euclid VI.2 <euclid:vi.2>` and :ref:`VI.10 <euclid:vi.10>`—a purely geometric construction that Dürer emphasizes works *"auch in den teylen die man nit nennen kan"* ("even in incommensurable parts that cannot be named numerically"). Both the ray-pencil collineation and this proportional scaling directly anticipate the central-projection perspective theory of Book IV and later inspired :person:`D'Arcy Wentworth Thompson's <thompson>` biological coordinate grids (:cite:`thompson:1942`).

Finally, Dürer's choice of sample inscription on folio ``0107``—*DAS · W · GOTES BLEIBT EWIGLICH / DIS · WORT IST · CRISTVS ALLER · CRIST GLAVBIGEN HEIL* ("The Word of God endures forever; this Word is Christ, the salvation of all Christian believers", paraphrasing Isaiah 40:8 and 1 Peter 1:25)—quietly embeds Nuremberg's 1525 Evangelical Reformation motto inside a technical diagram of projective optics. On the woodblock ``0107.g1.png``, the cutter carved dotted capitals ``İ`` throughout the motto and inadvertently engraved ``b`` twice at the lower left/bottom (where the text distinguishes ``b`` and ``e``).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0100``–``0107`` · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/durer/tree/main/resources/underweysung/folios>`_ · `Edit this unit <https://github.com/geometor/durer/tree/main/docsrc/underweysung/buch_03/sec_02>`_.
