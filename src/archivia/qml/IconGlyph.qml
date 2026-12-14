import QtQuick
Image {
    required property string glyph
    required property QtObject paletteModel
    source: Qt.resolvedUrl("assets/" + glyph + (paletteModel.light ? "-light.svg" : "-dark.svg"))
    sourceSize.width: 48
    sourceSize.height: 48
    fillMode: Image.PreserveAspectFit
    smooth: true
    implicitWidth: 18
    implicitHeight: 18
}
