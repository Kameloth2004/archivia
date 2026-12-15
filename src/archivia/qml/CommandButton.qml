import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Button {
    id: control
    required property QtObject paletteModel
    property bool highlightedAction: false
    property bool navigation: false
    property bool compact: false
    Accessible.name: text
    ToolTip.visible: compact && hovered
    ToolTip.text: text
    property string glyph: ""
    implicitHeight: navigation ? 39 : 34
    padding: 9
    font.pixelSize: 12
    contentItem: RowLayout {
        spacing: 7
        IconGlyph {
            visible: control.glyph !== ""
            glyph: control.glyph || "doc"
            paletteModel: control.paletteModel
            Layout.preferredWidth: 18
            Layout.preferredHeight: 18
        }
        Text {
            visible: !control.compact
            Layout.fillWidth: true
            text: control.text
            color: control.enabled ? control.paletteModel.foreground : control.paletteModel.muted
            horizontalAlignment: control.navigation ? Text.AlignLeft : Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
            elide: Text.ElideRight
            font: control.font
        }
    }
    background: Rectangle {
        radius: control.paletteModel.corner
        color: control.down || control.hovered || control.highlightedAction
               ? control.paletteModel.selected : control.navigation ? "transparent" : control.paletteModel.raised
        border.color: control.activeFocus || control.highlightedAction
                      ? control.paletteModel.accent : control.navigation ? "transparent" : control.paletteModel.border
        opacity: control.enabled ? 1 : .65
        Rectangle {
            visible: control.navigation && control.highlightedAction
            width: control.paletteModel.cyber ? 4 : 3; height: parent.height - 12; radius: 1
            anchors.left: parent.left; anchors.verticalCenter: parent.verticalCenter
            color: control.paletteModel.accent
        }
    }
}
