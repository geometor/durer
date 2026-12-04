:layout: book
:canonical_id: IV.52–62 (Notes)
:breadcrumb_title: Notes
:order: 3
:type: notes
:excerpt: Orthographic shadow projection of a cube, two-view central perspective rays, the glass-pane portrait frame, the three-thread lute drawing machine (1525 AD), and Dürer's colophon.
:folios: 0156, 0157, 0158, 0159, 0160, 0161, 0162, 0163, 0164, 0165, 0166, 0167, 0168
:folio: 0156–0168
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_04-sec_03-notes:

Notes — Cube Sciagraphy, Central Projection Perspective Apparatuses & Colophon (Figs. 52–62)
============================================================================================

Homogeneous Central Projection & Cross-Ratio Invariance
-------------------------------------------------------

In Book IV (folios ``0155``–``0168``, Figs. 52–62 and the two monumental atelier woodcuts), :person:`Albrecht Dürer <durer>` synthesizes two pillars of spatial mathematics: two-view orthographic descriptive geometry—anticipating :person:`Gaspard Monge's <monge>` *Géométrie descriptive* (:cite:`monge:1799`) by 274 years—and :person:`Leon Battista Alberti's <alberti>` theory of perspective as a planar :term:`transparent section <durchsichtige-abschneydung>` (*intersegazione della piramide visiva*, :cite:`alberti:1435`). Dürer articulates the unity of coupled projections with extraordinary conceptual clarity on folio ``0156``: *"suma pede grund vnd pede liecht ist als ein ding / aber zům gebrauch von leychte wegen gespalten"* ("in sum, both plans and both lights are altogether one single thing, split apart solely for ease in practice")—applying the identical split-eye projection principle across the two-page spread of **Fig. 56** (folios ``0161``–``0162``) and recombining vertical and horizontal picture-plane intercepts with two compasses onto the cross-hair reticle (*kreutz lini*) of **Fig. 57** (folio ``0163``).

In :func:`~geometor.durer.conics_perspective.construct_durer_perspective_apparatus` (rendered interactively in ``book4_perspective_cube_apparatus.svg``), let the artist's fixed :term:`eye point <augpunct>` be :math:`E = (-12, 3, 5)` looking orthogonally toward the vertical glass picture frame :math:`x = 0` (principal vanishing point :math:`V_x = (3, 5)` on the glass, focal distance :math:`f = 12`). Every vertex :math:`P = (X, Y, Z) \in \mathbb{Q}^3` projects along rectilinear visual ray :math:`EP` to exact rational picture-plane coordinates:

.. math::

   u(P) = 3 + \frac{12\,(Y - 3)}{X + 12}, \qquad v(P) = 5 + \frac{12\,(Z - 5)}{X + 12}.

For the cube :math:`[4, 8] \times [-2, 2] \times [0, 4]`:

1. **Exact Convergence at the Principal Vanishing Point**: All four receding depth edges :math:`A'E', B'F', C'G', D'H'` intersect on the picture plane at the single point :math:`V_x = (3, 5)`—the projective image of the ideal point at infinity :math:`(1 : 0 : 0 : 0) \in \mathbb{P}^3(\mathbb{Q})`.
2. **Foreshortening & Harmonic Cross-Ratio** (:math:`\operatorname{CR} = -1`): Along the lower-left depth edge from :math:`A = (4, -2, 0)` to :math:`E_{\text{back}} = (8, -2, 0)`, the true 3D midpoint :math:`M = (6, -2, 0)` projects to :math:`M' = \left(-\frac{1}{3},\, \frac{5}{3}\right)`, strictly closer to the back corner :math:`E' = (0, 2)` than to the front corner :math:`A' = \left(-\frac{3}{4},\, \frac{5}{4}\right)`—yet its **projective cross-ratio** with vanishing point :math:`V_x = (3, 5)` (the harmonic conjugate of the midpoint and the point at infinity, cf. :person:`Pappus of Alexandria <pappus>` :cite:`pappus:synagoge`) is preserved with 100% symbolic exactness:

   .. math::

      \operatorname{CR}(A', E';\, M', V_x)
      = \frac{(u_{A'} - u_{M'})\,(u_{E'} - u_{V_x})}{(u_{A'} - u_{V_x})\,(u_{E'} - u_{M'})}
      = \frac{\left(-\frac{3}{4} + \frac{1}{3}\right)(0 - 3)}{\left(-\frac{3}{4} - 3\right)\left(0 + \frac{1}{3}\right)}
      = \frac{\left(-\frac{5}{12}\right)(-3)}{\left(-\frac{15}{4}\right)\left(\frac{1}{3}\right)}
      = -1.

BSB ``bsb00084858`` Collation Gap (Missing Leaf ``[P iiij]``, Figs. 58–60)
--------------------------------------------------------------------------

In the digitized Munich exemplar ``bsb00084858``, leaf ``[P iiij]`` (the fourth and final leaf of gathering ``P``, recto and verso) is **absent/excised** between folio ``0163`` (``[P iij v]``, ending with **Fig. 57**) and folio ``0164`` (``Q``, resuming with **Fig. 61**).

In complete 1525 Nuremberg copies (and corroborated both by Dürer's own cross-reference at the foot of folio ``0163``—*"aber dargegē vber hab jch solichs allein was gesehē wirt aufgerissen"*—and by Erratum #13 on folio ``0169`` correcting line 15 of the verso of the last leaf of gathering ``P``), missing leaf ``[P iiij]`` contains:

- **``[P iiij]`` recto**: **Fig. 58** — the clean shaded perspective cube (*allein was gesehen wirt*) paired opposite Fig. 57's hidden-line wireframe (*plintryssen*), followed by the opening of Dürer's **second, shorter perspective method** (*Ein kürtzer weg* — the direct distance-point construction using the :math:`45^\circ` diagonal of the square ground plane without external plan/elevation sheets).
- **``[P iiij v]`` verso**: **Figs. 59–60** — step-by-step construction of the foreshortened square slab and cube directly upon the drawing sheet using the principal eye point, lateral distance point, and diagonal intersections, leading straight into folio ``0164``'s direct perspective shadow construction (**Fig. 61**).

Mechanical Perspective Apparatuses & Monumental Atelier Woodcuts (Folios ``0165``–``0168``)
-------------------------------------------------------------------------------------------

Dürer concludes the *Underweysung* by translating projective geometry into two physical workshop machines whose woodcut illustrations (*Draftsman Drawing a Seated Portrait*, folio ``0167``, and *Two Draftsmen Drawing a Lute*, signed ``1525 AD``, folio ``0168``) stand among the most iconic scientific prints of the Northern Renaissance (Erwin Panofsky :cite:`panofsky:1943`):

1. **Hinged Glass-Frame Portrait Machine (Folios ``0165``–``0167``, ``0167.g1.png``)**: Realizes :person:`Alberti's <alberti>` transparent picture plane physically as a hinged glass pane folding flat like a backgammon board (*pret spil*) for transport, coupled to a remarkable precision-engineered wooden sighting carriage: a lead-screw horizontal traverse (*schraufen mütterlein*) and a notched cylindrical sight-rod (*gedreter stab* with tooth *zenlein* and ratchet *kerblein*) holding a perforated peephole plate steadily at one eye while the artist traces the sitter's contours (*notstrich*) onto glass with glazier's pigment (*glaser lot*).
2. **Three-Thread Lute Projection Machine (Folios ``0167``–``0168``, ``0168.g1.png``)**: Eliminates optical sighting altogether by physically instantiating each rectilinear visual ray as a taut weighted string passing from a wall-mounted eye-pin (*nadel ör*) through an open upright frame to an assistant's pointer on the lute. Fixing two orthogonal coordinate threads (*kreutzweyß*) against the ray with wax records exact :math:`(u, v)` picture-plane coordinates on the hinged painting door (*thürlein*)—a mechanical three-dimensional ray-tracer executed in wood, lead, wax, and string. In the posthumous 1538 second edition (:cite:`durer:1538`), :person:`Hieronymus Andreae <andreae>` added two further perspective woodcuts (*Draftsman Drawing a Vase* and *Draftsman Drawing a Reclining Nude* through a squared Alberti veil).

Philological Notes & Closing Colophon (Folios ``0155``–``0168``)
----------------------------------------------------------------

- **Folio ``0155`` (``[O iij v]``)**: The optical preface (*"SO jch daforen manicherley corpora..."*) begins on the lower half of folio ``0155`` immediately beneath Fig. 51b (cannonballs) and flows directly into folio ``0156``'s cube sciagraphy; the English track unites the full unbroken perspective treatise here in Section 3.
- **Folio ``0159`` (``[P v]``)**: In the final line, Dürer's text writes *"forē fallen zwey eck. 2. 3. vnd hinden zwey eck. a. d. zůsamē"*, inadvertently naming base rear vertices ``a.d.`` where Fig. 52's upper rear vertices are ``1.4.`` (clarified in brackets in English).
- **Folio ``0160`` (``P ij``)**: Line 8 prints *"den fornen gemelß zů rechtenn angelen"*, which Dürer explicitly corrects in Erratum #12 on folio ``0169`` to *"den ferren genieß"* (i.e., *den Ferren gemäß*, "in accordance with the distances").
- **Folio ``0163`` (``[P iij v]``)**: Preserves compositor slips ``gisetzt`` (*gesetzt*) and dittography ``das ist ist hie``; introduces the vivid workshop term ``plintryssen`` ("blind lines" / hidden wireframe construction edges).
- **Folio ``0164`` (``Q``)**: Preserves the celebrated pasted-on horizontal paper fold-out extension showing a standing Renaissance observer sighting the eye ray in **Fig. 61**. In line 8, Dürer's text prints *"setz jch den puncten.o. auf der lini die vom.o. herab gezogen ist"*—a momentary slip for ground-foot point ``p.``, as confirmed by the immediately following clause (*"ruck jch den puncten.p. dest ferrer herab"*).
- **Folios ``0167``–``0168`` (``[Q ij v]``–``Q iij``)**: Folio ``0167`` contains the dittography ``an der der ram``; folio ``0168`` contains turned-``n`` ``au`` (*an*) and omitted-``i`` ``wrt`` (*wirt*). The tapered pyramidal colophon addresses :person:`Willibald Pirckheimer <pirckheimer>` (*günstiger liber Herr*), promises the forthcoming *Vier Bücher von menschlicher Proportion* (:cite:`durer:1528`), threatens unauthorized reprinters with an enlarged authorial second edition, and concludes with the doxology *Got dem Herren sey lob vnd eer ewigklich.* A later reader added in pale pencil below the colophon: *Gedruckt zů Nůrenberg. Im 1525. Jar.*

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
   * - `0156 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=156>`__
     - ``[O iiij]``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=156>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0156.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0156.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0156.notes.rst>`__
   * - `0157 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=157>`__
     - ``[O iiij v]``
     - ``0157.g1.png`` (Fig. 52)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=157>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0157.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0157.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0157.notes.rst>`__
   * - `0158 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=158>`__
     - ``P``
     - ``0158.g1.png`` (Fig. 53)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=158>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0158.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0158.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0158.notes.rst>`__
   * - `0159 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=159>`__
     - ``[P v]``
     - ``0159.g1.png`` (Fig. 54); ``0159.g2.png`` (Fig. 55)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=159>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0159.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0159.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0159.notes.rst>`__
   * - `0160 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=160>`__
     - ``P ij``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=160>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0160.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0160.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0160.notes.rst>`__
   * - `0161 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=161>`__
     - ``[P ij v]``
     - ``0161.g1.png`` (Fig. 56 (left))
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=161>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0161.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0161.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0161.notes.rst>`__
   * - `0162 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=162>`__
     - ``P iij``
     - ``0162.g1.png`` (Fig. 56 (right))
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=162>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0162.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0162.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0162.notes.rst>`__
   * - `0163 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=163>`__
     - ``[P iij v]``
     - ``0163.g1.png`` (Fig. 57)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=163>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0163.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0163.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0163.notes.rst>`__
   * - `0164 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=164>`__
     - ``Q``
     - ``0164.g1.png`` (Fig. 61)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=164>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0164.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0164.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0164.notes.rst>`__
   * - `0165 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=165>`__
     - ``[Q v]``
     - ``0165.g1.png`` (Fig. 62)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=165>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0165.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0165.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0165.notes.rst>`__
   * - `0166 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=166>`__
     - ``Q ij``
     - —
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=166>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0166.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0166.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0166.notes.rst>`__
   * - `0167 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=167>`__
     - ``[Q ij v]``
     - ``0167.g1.png`` (Plate — Draftsman Drawing a Seated Portrait)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=167>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0167.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0167.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0167.notes.rst>`__
   * - `0168 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=168>`__
     - ``Q iij``
     - ``0168.g1.png`` (Plate — Two Draftsmen Drawing a Lute (1525 AD))
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=168>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0168.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0168.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0168.notes.rst>`__
