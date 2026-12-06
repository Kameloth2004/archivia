# src/archivia/gui_restoration_band_map.py

## Símbolos

- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L99]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L85]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.__init__ [src/archivia/gui_restoration_band_map.py:L21-L26]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]

## Relações de saída

- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L99]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --imports (extracted)--> math [referência não resolvida]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L99] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L85]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L99] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L99] --extends (inferred)--> QDialog [referência não resolvida]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L85] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L85] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.__init__ [src/archivia/gui_restoration_band_map.py:L21-L26]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --extends (inferred)--> QWidget [referência não resolvida]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]

## Relações de entrada

- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L99]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L100] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L99] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L85]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L99] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L85] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L85] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L87-L99] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.__init__ [src/archivia/gui_restoration_band_map.py:L21-L26]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
