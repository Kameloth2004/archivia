import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: panel
    property var file: null
    property bool realFolder: false
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 12
        spacing: 10
        RowLayout {
            IconGlyph { glyph: "info"; paletteModel: panel.paletteModel }
            Label { text: "Detalhes e metadados"; color: panel.paletteModel.foreground; font.bold: true; font.pixelSize: 15; Layout.fillWidth: true }
        }
        FileArtwork {
            file: panel.file
            paletteModel: panel.paletteModel
            Layout.fillWidth: true
            Layout.preferredHeight: 160
        }
        Label {
            text: panel.file ? panel.file.name : "Selecione um item"
            color: panel.paletteModel.foreground
            font.bold: true
            wrapMode: Text.Wrap
            Layout.fillWidth: true
        }
        Label { text: panel.file ? panel.file.kind + "  ·  " + panel.file.size : "Nenhum arquivo selecionado"; color: panel.paletteModel.muted; Layout.fillWidth: true; wrapMode: Text.Wrap }
        Rectangle { Layout.fillWidth: true; height: 1; color: panel.paletteModel.border }
        Label { text: "INFORMAÇÕES GERAIS"; color: panel.paletteModel.accent; font.bold: true; font.pixelSize: 10 }
        Repeater {
            model: [{label:"Origem",value:panel.realFolder ? "Pasta local" : "Demonstração"},{label:"Categoria",value:panel.file ? panel.file.category : "—"},{label:"Formato",value:panel.file ? panel.file.kind : "—"},{label:"Tamanho",value:panel.file ? panel.file.size : "—"}]
            delegate: RowLayout {
                required property var modelData
                Layout.fillWidth: true
                Label { text: modelData.label; color: panel.paletteModel.muted; font.pixelSize: 11 }
                Item { Layout.fillWidth: true }
                Label { text: modelData.value; color: panel.paletteModel.foreground; font.pixelSize: 11 }
            }
        }
        Rectangle { Layout.fillWidth: true; height: 1; color: panel.paletteModel.border }
        Label { text: "METADADOS"; color: panel.paletteModel.accent; font.bold: true; font.pixelSize: 10 }
        Label { text: panel.realFolder ? "Apenas nome, tamanho e formato. Conteúdo e metadados internos não consultados." : "Prévia sintética. Nenhum arquivo real foi consultado."; color: panel.paletteModel.muted; wrapMode: Text.WordWrap; Layout.fillWidth: true }
        Item { Layout.fillHeight: true }
        CommandButton { paletteModel: panel.paletteModel; text: "Verificar metadados"; glyph: "search"; enabled: false; Layout.fillWidth: true }
    }
}
