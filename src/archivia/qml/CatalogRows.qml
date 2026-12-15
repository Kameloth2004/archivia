import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ListView {
    id: list
    required property QtObject paletteModel
    clip: true
    spacing: 3
    ScrollBar.vertical: ScrollBar {}
    delegate: Rectangle {
        required property var modelData
        required property int index
        width: list.width
        height: 43
        radius: 4
        color: index % 2 ? list.paletteModel.raised : list.paletteModel.panel
        RowLayout {
            anchors.fill: parent
            anchors.margins: 7
            IconGlyph { glyph: "doc"; paletteModel: list.paletteModel }
            Label {
                text: modelData.relative_path || modelData.path || ""
                textFormat: Text.PlainText
                color: list.paletteModel.foreground
                elide: Text.ElideRight
                Layout.fillWidth: true
            }
            Label { text: modelData.extension || "—"; color: list.paletteModel.muted; Layout.preferredWidth: 60 }
            Label { text: modelData.size_bytes + " B"; color: list.paletteModel.muted; Layout.preferredWidth: 100; horizontalAlignment: Text.AlignRight }
        }
    }
}
