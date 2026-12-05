# src/archivia/restoration_ai_kandinsky_runner.py

## Símbolos

- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101]
- src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96]
- src/archivia/restoration_ai_kandinsky_runner.py#mark_stage [src/archivia/restoration_ai_kandinsky_runner.py:L10-L13]
- src/archivia/restoration_ai_kandinsky_runner.py#pipeline_options [src/archivia/restoration_ai_kandinsky_runner.py:L16-L28]

## Relações de saída

- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --calls (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --contains (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --contains (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#mark_stage [src/archivia/restoration_ai_kandinsky_runner.py:L10-L13]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --contains (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#pipeline_options [src/archivia/restoration_ai_kandinsky_runner.py:L16-L28]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> PIL [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> argparse [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> inspect [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> json [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> kandinsky_image_sr [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> os [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> time [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --imports (extracted)--> torch [referência não resolvida]
- src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96] --calls (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#mark_stage [src/archivia/restoration_ai_kandinsky_runner.py:L10-L13]
- src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96] --calls (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#pipeline_options [src/archivia/restoration_ai_kandinsky_runner.py:L16-L28]

## Relações de entrada

- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --calls (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --contains (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --contains (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#mark_stage [src/archivia/restoration_ai_kandinsky_runner.py:L10-L13]
- src/archivia/restoration_ai_kandinsky_runner.py [src/archivia/restoration_ai_kandinsky_runner.py:L1-L101] --contains (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#pipeline_options [src/archivia/restoration_ai_kandinsky_runner.py:L16-L28]
- src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96] --calls (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#mark_stage [src/archivia/restoration_ai_kandinsky_runner.py:L10-L13]
- src/archivia/restoration_ai_kandinsky_runner.py#main [src/archivia/restoration_ai_kandinsky_runner.py:L31-L96] --calls (extracted)--> src/archivia/restoration_ai_kandinsky_runner.py#pipeline_options [src/archivia/restoration_ai_kandinsky_runner.py:L16-L28]
- tests/test_restoration_ai_upscale.py#ContractTests.test_baked_batch_restriction [tests/test_restoration_ai_upscale.py:L36-L38] --calls (inferred)--> src/archivia/restoration_ai_kandinsky_runner.py#pipeline_options [src/archivia/restoration_ai_kandinsky_runner.py:L16-L28]
- tests/test_restoration_ai_upscale.py#ContractTests.test_pipeline_factors_and_options [tests/test_restoration_ai_upscale.py:L31-L34] --calls (inferred)--> src/archivia/restoration_ai_kandinsky_runner.py#pipeline_options [src/archivia/restoration_ai_kandinsky_runner.py:L16-L28]
- tests/test_restoration_ai_upscale.py#ContractTests.test_unsupported_factor [tests/test_restoration_ai_upscale.py:L40-L42] --calls (inferred)--> src/archivia/restoration_ai_kandinsky_runner.py#pipeline_options [src/archivia/restoration_ai_kandinsky_runner.py:L16-L28]
