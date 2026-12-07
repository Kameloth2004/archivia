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

- src/archivia/gui_restoration.py#RestorationDialog._accept_upscale_result [src/archivia/gui_restoration.py:L1093-L1099] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/gui_restoration.py#RestorationDialog._cancel_ai [src/archivia/gui_restoration.py:L810-L817] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/gui_restoration.py#RestorationDialog._finished [src/archivia/gui_restoration.py:L2400-L2425] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/gui_restoration.py#RestorationDialog._finished [src/archivia/gui_restoration.py:L2400-L2425] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.snapshot [src/archivia/restoration_ai_trace.py:L77-L80]
- src/archivia/gui_restoration.py#RestorationDialog._open_upscale_result [src/archivia/gui_restoration.py:L1101-L1115] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/gui_restoration.py#RestorationDialog._refresh_ai_trace [src/archivia/gui_restoration.py:L1078-L1091] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.snapshot [src/archivia/restoration_ai_trace.py:L77-L80]
- src/archivia/gui_restoration.py#RestorationDialog._run_kandinsky [src/archivia/gui_restoration.py:L1017-L1076] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80]
- src/archivia/gui_restoration.py#RestorationDialog._run_lama [src/archivia/gui_restoration.py:L951-L1015] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80]
- src/archivia/gui_restoration.py#RestorationDialog._run_lama [src/archivia/gui_restoration.py:L951-L1015] --calls (inferred)--> src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]
- src/archivia/gui_restoration.py#RestorationDialog._worker_failed [src/archivia/gui_restoration.py:L2387-L2398] --calls (inferred)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80]
- src/archivia/restoration_ai_trace.py [src/archivia/restoration_ai_trace.py:L1-L81] --contains (extracted)--> src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py#AiRunTrace [src/archivia/restoration_ai_trace.py:L36-L80] --contains (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.snapshot [src/archivia/restoration_ai_trace.py:L77-L80]
- src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51] --calls (extracted)--> src/archivia/restoration_ai_trace.py#AiRunTrace.mark [src/archivia/restoration_ai_trace.py:L53-L75]
- src/archivia/restoration_ai_trace.py#AiRunTrace.__init__ [src/archivia/restoration_ai_trace.py:L38-L51] --calls (extracted)--> src/archivia/restoration_ai_trace.py#last_trace_path [src/archivia/restoration_ai_trace.py:L31-L33]
