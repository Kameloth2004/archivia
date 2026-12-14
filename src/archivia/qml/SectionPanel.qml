import QtQuick

Rectangle {
    required property QtObject paletteModel
    color: paletteModel.panel
    border.color: paletteModel.border
    radius: 9
}
