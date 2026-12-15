import QtQuick

Item {
    id: glyphItem
    required property string glyph
    required property QtObject paletteModel
    implicitWidth: 18
    implicitHeight: 18
    Image {
        anchors.fill: parent
        source: Qt.resolvedUrl("assets/" + glyphItem.glyph + (glyphItem.paletteModel.light ? "-light.svg" : "-dark.svg"))
        sourceSize.width: 48
        sourceSize.height: 48
        fillMode: Image.PreserveAspectFit
        smooth: true
    }
}
