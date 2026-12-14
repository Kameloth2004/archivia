import QtQuick
Rectangle {
    required property QtObject paletteModel
    color: paletteModel.panel
    border.color: paletteModel.border
    radius: paletteModel.light ? 12 : 7
    gradient: Gradient {
        GradientStop { position: 0; color: Qt.lighter(paletteModel.panel, paletteModel.light ? 1.025 : 1.055) }
        GradientStop { position: 1; color: paletteModel.panel }
    }
}
