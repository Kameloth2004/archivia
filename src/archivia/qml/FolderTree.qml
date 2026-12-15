import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: tree
    required property string activeCategory
    property bool realFolder: false
    signal categoryChosen(string category)
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 5
        Label { text: "Pastas"; color: tree.paletteModel.foreground; font.bold: true; font.pixelSize: 14 }
        Label { text: tree.realFolder ? "PASTA LOCAL" : "ACERVO DEMONSTRATIVO"; color: tree.paletteModel.muted; font.pixelSize: 9 }
        CommandButton { paletteModel: tree.paletteModel; glyph: "disk"; text: "Biblioteca local"; navigation: true; highlightedAction: tree.activeCategory === "Tudo"; Layout.fillWidth: true; onClicked: tree.categoryChosen("Tudo") }
        Repeater {
            model: tree.realFolder ? ["Documentos", "Imagens", "Vídeos", "Áudios", "Outros"] : ["Documentos", "Imagens", "Vídeos", "Áudios", "Pastas", "Outros"]
            delegate: CommandButton {
                required property string modelData
                paletteModel: tree.paletteModel
                glyph: "folder"
                text: modelData
                navigation: true
                highlightedAction: tree.activeCategory === modelData
                Layout.fillWidth: true
                Layout.leftMargin: 9
                onClicked: tree.categoryChosen(modelData)
            }
        }
        Item { Layout.fillHeight: true }
        Label { text: "Categorias, não subpastas"; color: tree.paletteModel.muted; font.pixelSize: 10 }
    }
}
