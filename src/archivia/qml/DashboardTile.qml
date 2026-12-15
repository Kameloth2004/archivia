import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: tile
    required property string label
    required property string value
    required property string detail
    required property string glyph
    implicitHeight: 112
    ColumnLayout {
        anchors.fill: parent; anchors.margins: 12; spacing: 5
        RowLayout {
            IconGlyph { glyph: tile.glyph; paletteModel: tile.paletteModel }
            Label { text: tile.label; color: tile.paletteModel.muted; font.pixelSize: 11; Layout.fillWidth: true; elide: Text.ElideRight }
        }
        Label { text: tile.value; color: tile.paletteModel.foreground; font.bold: true; font.pixelSize: 24; Layout.fillWidth: true; elide: Text.ElideRight }
        Label { text: tile.detail; color: tile.paletteModel.muted; font.pixelSize: 11; Layout.fillWidth: true; wrapMode: Text.Wrap }
        Item { Layout.fillHeight: true }
    }
}
