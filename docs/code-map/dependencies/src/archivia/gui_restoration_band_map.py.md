# src/archivia/gui_restoration_band_map.py

## Símbolos

- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L90]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.__init__ [src/archivia/gui_restoration_band_map.py:L21-L26]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]

## Relações de saída

- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --imports (extracted)--> math [referência não resolvida]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L90]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104] --extends (inferred)--> QDialog [referência não resolvida]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L90] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L90] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.__init__ [src/archivia/gui_restoration_band_map.py:L21-L26]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --extends (inferred)--> QWidget [referência não resolvida]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._residual_eligible_count [src/archivia/gui_restoration.py:L1368-L1375] --calls (inferred)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration.py#RestorationDialog._review_regional_residual [src/archivia/gui_restoration.py:L1414-L1434] --calls (inferred)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py [src/archivia/gui_restoration_band_map.py:L1-L105] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L90]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog [src/archivia/gui_restoration_band_map.py:L61-L104] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L90] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog.__init__ [src/archivia/gui_restoration_band_map.py:L62-L90] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#ResidualMapDialog._refresh [src/archivia/gui_restoration_band_map.py:L92-L104] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.__init__ [src/archivia/gui_restoration_band_map.py:L21-L26]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget [src/archivia/gui_restoration_band_map.py:L20-L58] --contains (extracted)--> src/archivia/gui_restoration_band_map.py#ResidualMapWidget.set_channel [src/archivia/gui_restoration_band_map.py:L28-L30]
- src/archivia/gui_restoration_band_map.py#ResidualMapWidget.paintEvent [src/archivia/gui_restoration_band_map.py:L32-L58] --calls (extracted)--> src/archivia/gui_restoration_band_map.py#cell_value [src/archivia/gui_restoration_band_map.py:L7-L17]
