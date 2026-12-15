import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: tree
    required property string activeCategory
    property bool realFolder: false
    property var directories: []
    signal categoryChosen(string category)
    signal folderChosen(string name)
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 5
        Label { text: "Pastas"; color: tree.paletteModel.foreground; font.bold: true; font.pixelSize: 14 }
        Label { text: tree.realFolder ? "PASTA LOCAL" : "ACERVO DEMONSTRATIVO"; color: tree.paletteModel.muted; font.pixelSize: 9 }
        CommandButton { paletteModel: tree.paletteModel; glyph: "disk"; text: "Biblioteca local"; navigation: true; highlightedAction: tree.activeCategory === "Tudo"; Layout.fillWidth: true; onClicked: tree.categoryChosen("Tudo") }
        Repeater {
            model: ["Documentos", "Imagens", "Vídeos", "Áudios", "Pastas", "Outros"]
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
        Label { visible: tree.realFolder; text: "SUBPASTAS"; color: tree.paletteModel.muted; font.pixelSize: 10 }
        ListView {
            visible: tree.realFolder
            Layout.fillWidth: true
            Layout.fillHeight: true
            clip: true
            model: tree.directories
            delegate: CommandButton {
                required property string modelData
                paletteModel: tree.paletteModel
                glyph: "folder"; text: modelData; navigation: true
                width: ListView.view.width
                onClicked: tree.folderChosen(modelData)
            }
            ScrollBar.vertical: ScrollBar {}
        }
        Item { visible: !tree.realFolder; Layout.fillHeight: true }
        Label { text: tree.realFolder ? "Pasta atual" : "Categorias virtuais"; color: tree.paletteModel.muted; font.pixelSize: 10 }
    }
}
