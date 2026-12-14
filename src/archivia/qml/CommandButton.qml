import QtQuick
import QtQuick.Controls

Button {
    id: control
    required property QtObject paletteModel
    property bool highlightedAction: false
    implicitHeight: 34
    padding: 10
    font.pixelSize: 12
    contentItem: Text {
        text: control.text
        color: control.enabled ? control.paletteModel.foreground : control.paletteModel.muted
        horizontalAlignment: Text.AlignHCenter
        verticalAlignment: Text.AlignVCenter
        elide: Text.ElideRight
        font: control.font
    }
    background: Rectangle {
        radius: 6
        color: control.down || control.hovered || control.highlightedAction
               ? control.paletteModel.selected : control.paletteModel.raised
        border.color: control.activeFocus || control.highlightedAction
                      ? control.paletteModel.accent : control.paletteModel.border
    }
}
