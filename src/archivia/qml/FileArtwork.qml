import QtQuick
import QtQuick.Controls

Item {
    id: art
    required property QtObject paletteModel
    property var file: null
    Rectangle {
        anchors.fill: parent
        radius: 5
        color: art.paletteModel.canvas
        visible: !!art.file && !!art.file.art
        clip: true
        Image {
            anchors.fill: parent
            source: art.file && art.file.art ? Qt.resolvedUrl("assets/" + art.file.art + ".svg") : ""
            fillMode: Image.PreserveAspectCrop
        }
    }
    Rectangle {
        visible: !art.file || !art.file.art
        anchors.centerIn: parent
        width: Math.min(parent.width * .67, parent.height * .78)
        height: Math.min(parent.height * .85, width * 1.22)
        radius: 8
        color: art.file ? art.file.tone : art.paletteModel.raised
        IconGlyph {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -7
            width: parent.width * .48
            height: width
            glyph: art.file ? art.file.icon : "folder"
            paletteModel: art.paletteModel
        }
        Label {
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 5
            anchors.horizontalCenter: parent.horizontalCenter
            text: art.file ? art.file.kind : "—"
            color: "white"
            font.pixelSize: 10
            font.bold: true
        }
    }
}
