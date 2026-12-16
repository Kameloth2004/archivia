import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Button {
    id: card
    required property var file
    required property QtObject paletteModel
    property bool chosen: false
    property bool listMode: false
    property bool canEditImage: false
    signal contextRequested()
    signal editRequested()
    Accessible.name: file.name
    padding: 6
    background: Rectangle {
        radius: card.paletteModel.corner
        color: card.chosen ? card.paletteModel.selected : card.hovered || card.paletteModel.light ? card.paletteModel.raised : "transparent"
        border.color: card.chosen || card.activeFocus ? card.paletteModel.accent : card.hovered || card.paletteModel.light ? card.paletteModel.border : "transparent"
    }
    contentItem: GridLayout {
        columns: card.listMode ? 3 : 1
        rows: card.listMode ? 1 : 3
        rowSpacing: 4; columnSpacing: 10
        FileArtwork {
            file: card.file
            paletteModel: card.paletteModel
            Layout.fillWidth: !card.listMode
            Layout.preferredWidth: card.listMode ? 54 : -1
            Layout.fillHeight: true
        }
        Label {
            text: card.file.name
            textFormat: Text.PlainText
            color: card.paletteModel.foreground
            Layout.fillWidth: true
            elide: Text.ElideRight
            font.pixelSize: 12
            horizontalAlignment: card.listMode ? Text.AlignLeft : Text.AlignHCenter
        }
        Label {
            text: card.file.kind + "  ·  " + card.file.size
            textFormat: Text.PlainText
            color: card.paletteModel.muted
            Layout.fillWidth: !card.listMode
            Layout.preferredWidth: card.listMode ? 110 : -1
            elide: Text.ElideRight
            font.pixelSize: 10
            horizontalAlignment: card.listMode ? Text.AlignRight : Text.AlignHCenter
        }
    }
    MouseArea {
        anchors.fill: parent
        acceptedButtons: Qt.RightButton
        enabled: card.canEditImage
        onClicked: function(mouse) {
            card.contextRequested()
            imageMenu.popup(mouse.x, mouse.y)
        }
    }
    Menu {
        id: imageMenu
        objectName: "imageContextMenu"
        MenuItem {
            objectName: "editImageMenuItem"
            text: "Editar imagem"
            enabled: card.canEditImage
            onTriggered: card.editRequested()
        }
    }
    ToolTip.visible: hovered
    ToolTip.text: file.name
    Rectangle {
        visible: card.chosen
        width: 17; height: 17; radius: 8
        color: card.paletteModel.accent
        anchors.top: parent.top; anchors.right: parent.right; anchors.margins: 4
        Label { anchors.centerIn: parent; text: "✓"; color: card.paletteModel.light ? "white" : "#06232b"; font.bold: true; font.pixelSize: 11 }
    }
}
