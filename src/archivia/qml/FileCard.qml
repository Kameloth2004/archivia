import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Button {
    id: card
    required property var file
    required property QtObject paletteModel
    property bool chosen: false
    Accessible.name: file.name
    padding: 6
    background: Rectangle {
        radius: 6
        color: card.chosen ? card.paletteModel.selected : card.hovered ? card.paletteModel.raised : "transparent"
        border.color: card.chosen || card.activeFocus ? card.paletteModel.accent : card.hovered ? card.paletteModel.border : "transparent"
    }
    contentItem: ColumnLayout {
        spacing: 4
        FileArtwork {
            file: card.file
            paletteModel: card.paletteModel
            Layout.fillWidth: true
            Layout.fillHeight: true
        }
        Label {
            text: card.file.name
            color: card.paletteModel.foreground
            Layout.fillWidth: true
            elide: Text.ElideRight
            font.pixelSize: 11
            horizontalAlignment: Text.AlignHCenter
        }
        Label {
            text: card.file.kind + "  ·  " + card.file.size
            color: card.paletteModel.muted
            Layout.fillWidth: true
            elide: Text.ElideRight
            font.pixelSize: 10
            horizontalAlignment: Text.AlignHCenter
        }
    }
    ToolTip.visible: hovered
    ToolTip.text: file.name
    Rectangle {
        visible: card.chosen
        width: 17; height: 17; radius: 8
        color: card.paletteModel.accent
        anchors.top: parent.top; anchors.right: parent.right; anchors.margins: 4
        Label { anchors.centerIn: parent; text: "✓"; color: "#06232b"; font.bold: true; font.pixelSize: 11 }
    }
}
