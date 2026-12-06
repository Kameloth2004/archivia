# src/archivia/restoration_ai_trace.py

## Símbolos

- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80]
- src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51]
- src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py#AiRunTrace.snapshot [src/archivia/restoration_ai_trace.py:L77-L80]
- src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]

## Relações de saída

- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --contains (extracted)--> src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --imports (extracted)--> datetime [referência não resolvida]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --imports (extracted)--> json [referência não resolvida]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --imports (extracted)--> os [referência não resolvida]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --imports (extracted)--> pathlib [referência não resolvida]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --imports (extracted)--> threading [referência não resolvida]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --imports (extracted)--> time [referência não resolvida]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.snapshot [src/archivia/restoration_ai_trace.py:L77-L80]
- src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51] --calls (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51] --calls (extracted)--> src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._accept_upscale_result [src/archivia/gui_restoration.py:L1056-L1062] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/gui_restoration.py#RestorationDialog._cancel_ai [src/archivia/gui_restoration.py:L773-L780] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/gui_restoration.py#RestorationDialog._finished [src/archivia/gui_restoration.py:L2188-L2213] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/gui_restoration.py#RestorationDialog._finished [src/archivia/gui_restoration.py:L2188-L2213] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.snapshot [src/archivia/restoration_ai_trace.py:L77-L80]
- src/archivia/gui_restoration.py#RestorationDialog._open_upscale_result [src/archivia/gui_restoration.py:L1064-L1078] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/gui_restoration.py#RestorationDialog._refresh_ai_trace [src/archivia/gui_restoration.py:L1041-L1054] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.snapshot [src/archivia/restoration_ai_trace.py:L77-L80]
- src/archivia/gui_restoration.py#RestorationDialog._run_kandinsky [src/archivia/gui_restoration.py:L980-L1039] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80]
- src/archivia/gui_restoration.py#RestorationDialog._run_lama [src/archivia/gui_restoration.py:L914-L978] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80]
- src/archivia/gui_restoration.py#RestorationDialog._run_lama [src/archivia/gui_restoration.py:L914-L978] --calls (inferred)--> src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]
- src/archivia/gui_restoration.py#RestorationDialog._worker_failed [src/archivia/gui_restoration.py:L2175-L2186] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --contains (extracted)--> src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.snapshot [src/archivia/restoration_ai_trace.py:L77-L80]
- src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51] --calls (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51] --calls (extracted)--> src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]
