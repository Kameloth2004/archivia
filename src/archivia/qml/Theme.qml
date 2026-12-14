import QtQuick

QtObject {
    property string templateId: "graphite"
    readonly property bool light: templateId === "glass"
    readonly property bool cyber: templateId === "cyber"
    readonly property color canvas: light ? "#e2edf4" : cyber ? "#06131b" : "#101820"
    readonly property color panel: light ? "#f4f9fc" : cyber ? "#0b222d" : "#17242f"
    readonly property color raised: light ? "#e4eff4" : cyber ? "#102d39" : "#203440"
    readonly property color border: light ? "#b4cbd7" : cyber ? "#176371" : "#304653"
    readonly property color accent: light ? "#007d87" : cyber ? "#38f6ed" : "#42d7cb"
    readonly property color foreground: light ? "#18313e" : "#e5eff4"
    readonly property color muted: light ? "#486574" : "#9db3c0"
    readonly property color selected: light ? "#c1e4e7" : "#17434b"
}
