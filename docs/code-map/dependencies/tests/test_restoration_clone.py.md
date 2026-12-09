# tests/test_restoration_clone.py

## Símbolos

- tests/test_restoration_clone.py [tests/test_restoration_clone.py:L1-L59]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58]
- tests/test_restoration_clone.py#CloneTests.setUp [tests/test_restoration_clone.py:L12-L14]
- tests/test_restoration_clone.py#CloneTests.test_continuous_aligned_sampling [tests/test_restoration_clone.py:L27-L29]
- tests/test_restoration_clone.py#CloneTests.test_exact_copy_and_original [tests/test_restoration_clone.py:L16-L21]
- tests/test_restoration_clone.py#CloneTests.test_invalid_parameters [tests/test_restoration_clone.py:L53-L58]
- tests/test_restoration_clone.py#CloneTests.test_opacity_not_accumulated_within_stroke [tests/test_restoration_clone.py:L23-L25]
- tests/test_restoration_clone.py#CloneTests.test_protection_and_alpha [tests/test_restoration_clone.py:L31-L40]
- tests/test_restoration_clone.py#CloneTests.test_soft_edges [tests/test_restoration_clone.py:L47-L51]
- tests/test_restoration_clone.py#CloneTests.test_source_boundary_clipped [tests/test_restoration_clone.py:L42-L45]

## Relações de saída

- tests/test_restoration_clone.py [tests/test_restoration_clone.py:L1-L59] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58]
- tests/test_restoration_clone.py [tests/test_restoration_clone.py:L1-L59] --imports (extracted)--> archivia.restoration_clone [referência não resolvida]
- tests/test_restoration_clone.py [tests/test_restoration_clone.py:L1-L59] --imports (extracted)--> unittest [referência não resolvida]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.setUp [tests/test_restoration_clone.py:L12-L14]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_continuous_aligned_sampling [tests/test_restoration_clone.py:L27-L29]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_exact_copy_and_original [tests/test_restoration_clone.py:L16-L21]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_invalid_parameters [tests/test_restoration_clone.py:L53-L58]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_opacity_not_accumulated_within_stroke [tests/test_restoration_clone.py:L23-L25]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_protection_and_alpha [tests/test_restoration_clone.py:L31-L40]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_soft_edges [tests/test_restoration_clone.py:L47-L51]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_source_boundary_clipped [tests/test_restoration_clone.py:L42-L45]
- tests/test_restoration_clone.py#CloneTests.test_continuous_aligned_sampling [tests/test_restoration_clone.py:L27-L29] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_exact_copy_and_original [tests/test_restoration_clone.py:L16-L21] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_invalid_parameters [tests/test_restoration_clone.py:L53-L58] --calls (inferred)--> src/archivia/restoration_clone.py#CloneStroke [src/archivia/restoration_clone.py:L5-L80]
- tests/test_restoration_clone.py#CloneTests.test_invalid_parameters [tests/test_restoration_clone.py:L53-L58] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_opacity_not_accumulated_within_stroke [tests/test_restoration_clone.py:L23-L25] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_protection_and_alpha [tests/test_restoration_clone.py:L31-L40] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_soft_edges [tests/test_restoration_clone.py:L47-L51] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]
- tests/test_restoration_clone.py#CloneTests.test_source_boundary_clipped [tests/test_restoration_clone.py:L42-L45] --calls (inferred)--> src/archivia/restoration_clone.py#clone_stroke [src/archivia/restoration_clone.py:L83-L94]

## Relações de entrada

- tests/test_restoration_clone.py [tests/test_restoration_clone.py:L1-L59] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.setUp [tests/test_restoration_clone.py:L12-L14]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_continuous_aligned_sampling [tests/test_restoration_clone.py:L27-L29]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_exact_copy_and_original [tests/test_restoration_clone.py:L16-L21]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_invalid_parameters [tests/test_restoration_clone.py:L53-L58]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_opacity_not_accumulated_within_stroke [tests/test_restoration_clone.py:L23-L25]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_protection_and_alpha [tests/test_restoration_clone.py:L31-L40]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_soft_edges [tests/test_restoration_clone.py:L47-L51]
- tests/test_restoration_clone.py#CloneTests [tests/test_restoration_clone.py:L11-L58] --contains (extracted)--> tests/test_restoration_clone.py#CloneTests.test_source_boundary_clipped [tests/test_restoration_clone.py:L42-L45]
