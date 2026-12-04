:layout: book
:canonical_id: IV.29–43 (Notes)
:breadcrumb_title: Notes
:order: 1
:type: notes
:excerpt: Opening of Book IV presenting planar fold-out paper nets for the regular Platonic solids, the 16-gore sphere, and seven Archimedean and non-Platonic polyhedra.
:folios: 0133, 0134, 0135, 0136, 0137, 0138, 0139, 0140, 0141, 0142, 0143, 0144, 0145, 0146
:folio: 0133–0146
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _buch_04-sec_01-notes:

Notes — First Printed Planar Fold-Out Nets for Platonic & Archimedean Solids (Figs. 29–43)
==========================================================================================

Exact Algebraic & Topological Audit of Dürer's Polyhedral Nets
--------------------------------------------------------------

Book IV (folios ``0133``–``0146``, Figs. 29–43) marks a watershed between :person:`Luca Pacioli's <pacioli>` *Divina Proportione* (:cite:`pacioli:1509`)—where :person:`Leonardo da Vinci <leonardo>` rendered the Platonic and Archimedean solids as perspective skeletal wooden frames—and :person:`Johannes Kepler's <kepler>` *Harmonices Mundi* Book II (:cite:`kepler:1619`), which completed the systematic enumeration of all thirteen semi-regular solids preserved by :person:`Pappus of Alexandria <pappus>` (:cite:`pappus:synagoge`) from :person:`Archimedes <archimedes>`. Building directly upon :person:`Euclid's <euclid>` construction and exhaustion proof of the five :term:`corpora regularia <corpora-regularia>` (:ref:`Euclid Book XIII <euclid:book-xiii>`, specifically :ref:`XIII.13 <euclid:xiii.13>`–:ref:`XIII.18 <euclid:xiii.18>`, :cite:`euclid:elements`, alongside :person:`Plato's <plato>` *Timaeus* :cite:`plato:timaeus`), Dürer invents the **planar fold-out polyhedral net** (*gantz offen aufgerissen*), pairing each Platonic net with coupled orthographic :term:`ground plan <nidergedruckter-grund>` (*nidergedruckter Grund*) and :term:`elevation <aufgezogner-grund>` (*aufgezogner Grund*) views inscribed in their circumspheres.

In ``geometor.durer`` (:func:`~geometor.durer.polyhedra.construct_durer_polyhedral_nets`), every unfolded planar net is modeled as a connected spanning tree of exact regular polygons with **unit edge quadrance** :math:`Q = 1` across three nested algebraic number fields:

- **Cube / Hexahedron** (:math:`F = 6, E = 12, V = 8`, Fig. 32): pure rational lattice :math:`\mathbb{Q}`, comprising :math:`5` interior fold hinges and :math:`14` open cut boundary edges (:math:`5 + \frac{14}{2} = 12` edges in 3D).
- **Tetrahedron** (:math:`4, 6, 4`, Fig. 29), **Octahedron** (:math:`8, 12, 6`, Fig. 30), **Icosahedron** (:math:`20, 30, 12`, Fig. 31), and **Archimedean Cuboctahedron** (:math:`14, 24, 12`, Fig. 37): quadratic field :math:`\mathbb{Q}(\sqrt{3})`, verified to possess pairwise disjoint face interiors (``non_overlapping_verified = True``, zero self-overlap—an early constructive witness to **Dürer's Conjecture** that every convex polyhedron admits a simple non-overlapping edge unfolding).
- **Regular Dodecahedron** (:math:`12, 30, 20`, Fig. 33): cyclotomic golden-ratio field :math:`\mathbb{Q}(\sqrt{5}, \sin 36^\circ) = \mathbb{Q}\!\left(\sqrt{5},\, \frac{\sqrt{10 - 2\sqrt{5}}}{4}\right)`, unfolded into two joined six-pentagon rosettes across a single shared hinge (:math:`11` interior fold hinges and :math:`38` open cut edges, giving :math:`11 + \frac{38}{2} = 30` edges and Euler characteristic :math:`\chi = V - E + F = 20 - 30 + 12 = 2`).

BSB ``bsb00084858`` Collation Gap (Missing Leaf ``[M v]``, Figs. 32–33)
-----------------------------------------------------------------------

In the digitized Munich witness (*Bayerische Staatsbibliothek*, ``bsb00084858``), the inner conjugate bifolium ``M ij / [M v]`` of the six-leaf gathering ``M`` is wanting: leaf ``M ij`` is absent near the close of Book III (between folios ``0131`` and ``0132``), and its conjugate leaf ``[M v]`` is correspondingly absent between folio ``0135`` (``[M iiij v]``) and folio ``0136`` (``[M vj]``).

In a complete 1525 Nuremberg exemplar (such as SLUB Dresden ``PPN 27778509X``), missing leaf ``[M v]`` carries:

- **``[M v]`` recto**: **Fig. 32** (three-part Cube / Hexahedron net, ground plan, and elevation introduced at the foot of folio ``0135``) followed by Dürer's descriptive paragraph for the fifth Platonic solid, the regular **Dodecahedron** (*zwelf ebner fünffecketter felder*, :math:`V = 20, E = 30`).
- **``[M v v]`` verso**: **Fig. 33** (Dürer's celebrated double six-pentagon rosette net and circumscribed projections for the regular **Dodecahedron**) followed by his introductory paragraph for the unfolded meridian-gore **Sphere** (*ein gestal eins kams*, "the shape of a comb"), whose woodcut **Fig. 34** opens folio ``0136`` (``[M vj]``).

To preserve mathematical continuity across this archival lacuna without fabricating primary German folio scans, the English track embeds our exact symbolic reconstructions ``book4_platonic_nets.svg`` (supplying Fig. 32's Cube net alongside Figs. 29–30) and ``book4_dodecahedron_net.svg`` (reconstructing Fig. 33's double-rosette Dodecahedron net in :math:`\mathbb{Q}(\sqrt{5}, \sin 36^\circ)`).

Compound Interpenetration, Stellation & Laminated-Paper Workshop Practice
-------------------------------------------------------------------------

Folio ``0137`` (``[M vj v]``) contains three remarkable polyhedral insights often overlooked in abridged summaries:

1. **Dual Compound Interpenetration**: Dürer explicitly suggests passing two congruent regular solids through one another so that every vertex of each pierces the face plane of the other (*"von einer groß zwifach durch einander reyssen / also das alweg das ein eck durch des anderen planum sticht"*)—anticipating :person:`Johannes Kepler's <kepler>` *stella octangula* (the compound of two regular tetrahedra) by nearly a century.
2. **Pyramidal Face Augmentation (Kleetopes)**: Immediately thereafter, he instructs erecting a pyramid of arbitrary altitude upon every polygonal face of any regular or semi-regular solid (*"auf einen yeden plano einen spitzen punct setzen / nider oder hoch erhaben"*), directly paralleling the *elevati* plates in :person:`Luca Pacioli's <pacioli>` *Divina Proportione* (:cite:`pacioli:1509`).
3. **Double-Ply Paper Scoring (*zwifach gepabt papier*)**: Introducing the semi-regular solids, Dürer codifies the first printed papercraft engineering specification—enlarging each net onto two glued sheets, half-cutting along the interior hinge lines through only the upper ply with a sharp knife, trimming the outer perimeter free, and folding cleanly along the scored hinges.

Inventory of the Nine Non-Platonic Nets (Figs. 35–43)
-----------------------------------------------------

.. list-table:: Book IV Semi-Regular & Non-Uniform Polyhedra (Folios ``0138``–``0146``)
   :header-rows: 1
   :widths: 10 10 26 24 14 16

   * - Fig.
     - Folio
     - Solid Name
     - Face Composition
     - :math:`(V, E, F)`
     - Classification
   * - 35
     - ``0138``
     - Truncated Tetrahedron ``[3.6.6]``
     - 4 hexagons, 4 triangles (text slip: *drey*)
     - ``(12, 18, 8)``
     - Archimedean
   * - 36
     - ``0139``
     - Truncated Cube ``[3.8.8]``
     - 6 octagons, 8 triangles
     - ``(24, 36, 14)``
     - Archimedean
   * - 37
     - ``0140``
     - Cuboctahedron ``[3.4.3.4]``
     - 6 squares, 8 triangles
     - ``(12, 24, 14)``
     - Archimedean
   * - 38
     - ``0141``
     - Truncated Octahedron ``[4.6.6]``
     - 8 hexagons, 6 squares
     - ``(24, 36, 14)``
     - Archimedean
   * - 39
     - ``0142``
     - Rhombicuboctahedron ``[3.4.4.4]``
     - 18 squares, 8 triangles
     - ``(24, 48, 26)``
     - Archimedean
   * - 40
     - ``0143``
     - Snub Cube ``[3.3.3.3.4]``
     - 6 squares, 32 triangles
     - ``(24, 60, 38)``
     - Archimedean (chiral)
   * - 41
     - ``0144``
     - Truncated Cuboctahedron ``[4.6.8]``
     - 6 octagons, 8 hexagons, 12 squares
     - ``(48, 72, 26)``
     - Archimedean
   * - 42
     - ``0145``
     - Hexa-Dodecagonal 38-hedron
     - 6 dodecagons, 32 isosceles triangles
     - ``(48, 84, 38)``
     - Non-uniform
   * - 43
     - ``0146``
     - Elongated Hexagonal Bipyramid
     - 6 squares, 12 tall isosceles triangles
     - ``(14, 30, 18)``
     - Non-uniform

Philological & Editorial Notes (Folios ``0133``–``0146``)
---------------------------------------------------------

- **Folio ``0133`` (``[M iij v]``)**: Book IV opens with a famous compositor blunder—a 5-line ornamental woodcut initial **``F``** set in place of **``V``** (``FNder maß`` for *Vnder maß*). At the foot of the same page, the opening description of the regular Octahedron suffers an eyeskip omission (*"vnd hat gleych wincklen"*, dropping *"acht ebne dryeckete felder von"*), supplied in brackets in the English translation.
- **Folio ``0138`` (``N`` — Fig. 35 Truncated Tetrahedron)**: Dürer's 1525 prose inadvertently prints *"vier sechs ecketter vnd **drey** dryangletter ebner felder"* (*three* triangular faces), even though he immediately states the true 3D counts (*zwelf eck vnnd achtzehen scharpfer seyten*: :math:`V = 12, E = 18 \implies F = 2 - 12 + 18 = 8`) and his woodcut Fig. 35 accurately draws **four** hexagons and **four** triangles. :person:`Joachim Camerarius <camerarius>` silently restored *quatuor triangulis* in the 1532 Latin edition (:cite:`durer:1532:camerarius`), and the posthumous 1538 edition (:cite:`durer:1538`) added two further Archimedean solids (the truncated icosahedron and truncated dodecahedron), raising Dürer's corpus to nine of Archimedes's thirteen solids.
- **Folio ``0146`` (``[N v]`` — Fig. 43 & Section Boundary)**: Woodcut Fig. 43 carries the transposed printed numeral ``34`` (corrected in early ink on this copy and explicitly flagged by Dürer in Erratum #11 on folio ``0169``), while the truncation paragraph beneath it prints ``manicherley``, which Dürer's Erratum #10 corrects to ``vierley`` (*fourfold*). Because the lower half of folio ``0146`` immediately launches the Delian Altar narrative and the opening sentence of :person:`Sporus's <sporus>` cube-doubling construction (breaking mid-sentence into folio ``0147``), the English track places the complete unbroken Delian treatise at the opening of Section 2 while retaining Fig. 43 and Dürer's closing polyhedral remarks here in Section 1.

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
   * - `0133 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=133>`__
     - ``[M iij v]``
     - ``0133.g1.png`` (Fig. 29)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=133>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0133.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0133.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0133.notes.rst>`__
   * - `0134 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=134>`__
     - ``M iiij``
     - ``0134.g1.png`` (Fig. 30)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=134>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0134.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0134.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0134.notes.rst>`__
   * - `0135 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=135>`__
     - ``[M iiij v]``
     - ``0135.g1.png`` (Fig. 31)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=135>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0135.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0135.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0135.notes.rst>`__
   * - `0136 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=136>`__
     - ``[M vj]``
     - ``0136.g1.png`` (Fig. 34)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=136>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0136.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0136.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0136.notes.rst>`__
   * - `0137 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=137>`__
     - ``[M vj v]``
     - ``0137.g1.png`` (Fig. 34 (upper)); ``0137.g2.png`` (Fig. 34 (lower))
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=137>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0137.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0137.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0137.notes.rst>`__
   * - `0138 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=138>`__
     - ``N``
     - ``0138.g1.png`` (Fig. 35)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=138>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0138.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0138.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0138.notes.rst>`__
   * - `0139 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=139>`__
     - ``[N v]``
     - ``0139.g1.png`` (Fig. 36)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=139>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0139.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0139.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0139.notes.rst>`__
   * - `0140 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=140>`__
     - ``N ij``
     - ``0140.g1.png`` (Fig. 37)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=140>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0140.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0140.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0140.notes.rst>`__
   * - `0141 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=141>`__
     - ``[N ij v]``
     - ``0141.g1.png`` (Fig. 38)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=141>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0141.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0141.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0141.notes.rst>`__
   * - `0142 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=142>`__
     - ``N iij``
     - ``0142.g1.png`` (Fig. 39)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=142>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0142.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0142.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0142.notes.rst>`__
   * - `0143 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=143>`__
     - ``[N iij v]``
     - ``0143.g1.png`` (Fig. 40)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=143>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0143.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0143.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0143.notes.rst>`__
   * - `0144 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=144>`__
     - ``N iiij``
     - ``0144.g1.png`` (Fig. 41)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=144>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0144.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0144.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0144.notes.rst>`__
   * - `0145 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=145>`__
     - ``[N iiij v]``
     - ``0145.g1.png`` (Fig. 42)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=145>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0145.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0145.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0145.notes.rst>`__
   * - `0146 <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=146>`__
     - ``[N v]``
     - ``0146.g1.png`` (Fig. 43)
     - `BSB Viewer <https://www.digitale-sammlungen.de/en/view/bsb00084858?page=146>`__ · `Scan (.png) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0146.png>`__ · `Transcription (.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0146.rst>`__ · `Folio Notes (.notes.rst) <https://github.com/geometor/durer/blob/main/resources/underweysung/folios/0146.notes.rst>`__
