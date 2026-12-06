# src/archivia/gui_restoration_band_profile.py

## Símbolos

- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91]
- src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38]
- src/archivia/gui_restoration_band_profile.py#ProfileChart.__init__ [src/archivia/gui_restoration_band_profile.py:L18-L21]
- src/archivia/gui_restoration_band_profile.py#ProfileChart.paintEvent [src/archivia/gui_restoration_band_profile.py:L23-L38]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog._refresh [src/archivia/gui_restoration_band_profile.py:L79-L90]
- src/archivia/gui_restoration_band_profile.py#eligible_profiles [src/archivia/gui_restoration_band_profile.py:L8-L14]

## Relações de saída

- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38]
- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90]
- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#eligible_profiles [src/archivia/gui_restoration_band_profile.py:L8-L14]
- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --imports (extracted)--> PySide6.QtCore [referência não resolvida]
- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --imports (extracted)--> PySide6.QtGui [referência não resolvida]
- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --imports (extracted)--> PySide6.QtWidgets [referência não resolvida]
- src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileChart.__init__ [src/archivia/gui_restoration_band_profile.py:L18-L21]
- src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileChart.paintEvent [src/archivia/gui_restoration_band_profile.py:L23-L38]
- src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38] --extends (inferred)--> QWidget [referência não resolvida]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog._refresh [src/archivia/gui_restoration_band_profile.py:L79-L90]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90] --extends (inferred)--> QDialog [referência não resolvida]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77] --calls (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77] --calls (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog._refresh [src/archivia/gui_restoration_band_profile.py:L79-L90]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77] --calls (extracted)--> src/archivia/gui_restoration_band_profile.py#eligible_profiles [src/archivia/gui_restoration_band_profile.py:L8-L14]

## Relações de entrada

- src/archivia/gui_restoration.py#RestorationDialog._profile_entries [src/archivia/gui_restoration.py:L1546-L1550] --calls (inferred)--> src/archivia/gui_restoration_band_profile.py#eligible_profiles [src/archivia/gui_restoration_band_profile.py:L8-L14]
- src/archivia/gui_restoration.py#RestorationDialog._review_regional_profile [src/archivia/gui_restoration.py:L1601-L1619] --calls (inferred)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90]
- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38]
- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90]
- src/archivia/gui_restoration_band_profile.py [src/archivia/gui_restoration_band_profile.py:L1-L91] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#eligible_profiles [src/archivia/gui_restoration_band_profile.py:L8-L14]
- src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileChart.__init__ [src/archivia/gui_restoration_band_profile.py:L18-L21]
- src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileChart.paintEvent [src/archivia/gui_restoration_band_profile.py:L23-L38]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog [src/archivia/gui_restoration_band_profile.py:L41-L90] --contains (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog._refresh [src/archivia/gui_restoration_band_profile.py:L79-L90]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77] --calls (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileChart [src/archivia/gui_restoration_band_profile.py:L17-L38]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77] --calls (extracted)--> src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog._refresh [src/archivia/gui_restoration_band_profile.py:L79-L90]
- src/archivia/gui_restoration_band_profile.py#ProfileReviewDialog.__init__ [src/archivia/gui_restoration_band_profile.py:L42-L77] --calls (extracted)--> src/archivia/gui_restoration_band_profile.py#eligible_profiles [src/archivia/gui_restoration_band_profile.py:L8-L14]
