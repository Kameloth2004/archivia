import QtQuick

Rectangle {
    id: surface
    required property QtObject paletteModel
    property bool emphasis: false
    color: paletteModel.panel
    border.color: emphasis ? paletteModel.accent : paletteModel.border
    radius: paletteModel.corner
    gradient: Gradient {
        GradientStop { position: 0; color: surface.paletteModel.light ? surface.paletteModel.highlight : Qt.lighter(surface.paletteModel.panel, surface.paletteModel.cyber ? 1.12 : 1.035) }
        GradientStop { position: 1; color: surface.paletteModel.panel }
    }
    Rectangle {
        visible: surface.paletteModel.cyber && surface.emphasis
        width: 38; height: 2
        anchors.top: parent.top; anchors.left: parent.left; anchors.margins: 5
        color: surface.paletteModel.secondary
    }
    Rectangle {
        visible: surface.paletteModel.light
        anchors.left: parent.left; anchors.right: parent.right
        anchors.bottom: parent.bottom; anchors.margins: 5
        height: 1; color: surface.paletteModel.border; opacity: .5
    }
}
