# src/archivia/restoration_clone.py

## Símbolos

- src/archivia/restoration_clone.py [src/archivia/restoration_clone.py:L1-L95]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80]
- src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41]
- src/archivia/restoration_clone.py#CloneStroke.__init__.point [src/archivia/restoration_clone.py:L17-L21]
- src/archivia/restoration_clone.py#CloneStroke._stamp [src/archivia/restoration_clone.py:L43-L62]
- src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77]
- src/archivia/restoration_clone.py#CloneStroke.break_segment [src/archivia/restoration_clone.py:L79-L80]
- src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]

## Relações de saída

- src/archivia/restoration_clone.py [src/archivia/restoration_clone.py:L1-L95] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80]
- src/archivia/restoration_clone.py [src/archivia/restoration_clone.py:L1-L95] --contains (extracted)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- src/archivia/restoration_clone.py [src/archivia/restoration_clone.py:L1-L95] --imports (extracted)--> math [referência não resolvida]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke._stamp [src/archivia/restoration_clone.py:L43-L62]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke.break_segment [src/archivia/restoration_clone.py:L79-L80]
- src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke.__init__.point [src/archivia/restoration_clone.py:L17-L21]
- src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77]
- src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke.__init__.point [src/archivia/restoration_clone.py:L17-L21]
- src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke._stamp [src/archivia/restoration_clone.py:L43-L62]
- src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80]
- src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._begin_clone [src/archivia/gui_restoration.py:L1714-L1724] --calls (inferred)--> src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80]
- src/archivia/gui_restoration.py#RestorationDialog._edit_mask_segment [src/archivia/gui_restoration.py:L1835-L1872] --calls (inferred)--> src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77]
- src/archivia/gui_restoration.py#RestorationDialog._edit_mask_segment [src/archivia/gui_restoration.py:L1835-L1872] --calls (inferred)--> src/archivia/restoration_clone.py#CloneStroke.break_segment [src/archivia/restoration_clone.py:L79-L80]
- src/archivia/restoration_clone.py [src/archivia/restoration_clone.py:L1-L95] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80]
- src/archivia/restoration_clone.py [src/archivia/restoration_clone.py:L1-L95] --contains (extracted)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke._stamp [src/archivia/restoration_clone.py:L43-L62]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77]
- src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke.break_segment [src/archivia/restoration_clone.py:L79-L80]
- src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke.__init__.point [src/archivia/restoration_clone.py:L17-L21]
- src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77]
- src/archivia/restoration_clone.py#CloneStroke.__init__ [src/archivia/restoration_clone.py:L6-L41] --contains (extracted)--> src/archivia/restoration_clone.py#CloneStroke.__init__.point [src/archivia/restoration_clone.py:L17-L21]
- src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke._stamp [src/archivia/restoration_clone.py:L43-L62]
- src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80]
- src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94] --calls (extracted)--> src/archivia/restoration_clone.py#CloneStroke.add_point [src/archivia/restoration_clone.py:L64-L77]
- tests/test_restoration_clone.py#CloneTests.test_continuous_aligned_sampling [tests/test_restoration_clone.py:L27-L29] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_exact_copy_and_original [tests/test_restoration_clone.py:L16-L21] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_invalid_parameters [tests/test_restoration_clone.py:L53-L58] --calls (inferred)--> src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80]
- tests/test_restoration_clone.py#CloneTests.test_invalid_parameters [tests/test_restoration_clone.py:L53-L58] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_opacity_not_accumulated_within_stroke [tests/test_restoration_clone.py:L23-L25] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_protection_and_alpha [tests/test_restoration_clone.py:L31-L40] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_soft_edges [tests/test_restoration_clone.py:L47-L51] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_source_boundary_clipped [tests/test_restoration_clone.py:L42-L45] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
