import QtQuick

QtObject {
    property string templateId: "graphite"
    readonly property bool light: templateId === "glass"
    readonly property bool cyber: templateId === "cyber"
    readonly property var values: themeTokens[templateId] || themeTokens.graphite
    readonly property color canvas: values.canvas
    readonly property color panel: values.panel
    readonly property color raised: values.raised
    readonly property color border: values.border
    readonly property color accent: values.accent
    readonly property color foreground: values.foreground
    readonly property color muted: values.muted
    readonly property color selected: values.selected
    readonly property color secondary: values.secondary
    readonly property color backdrop: values.backdrop
    readonly property color highlight: values.highlight
    readonly property int corner: values.radius
    readonly property int gap: values.spacing
    readonly property int navigationWidth: values.navigationWidth
    readonly property int tile: values.tile
    readonly property int headerHeight: values.headerHeight
}
