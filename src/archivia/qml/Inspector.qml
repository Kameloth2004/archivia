import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: panel
    property var file: null
    property bool realFolder: false
    property string metadataText: ""
    property bool metadataBusy: false
    property bool scanBusy: false
    property string videoMessage: ""
    signal metadataRequested()
    signal videoRequested()
    signal previewRequested()
    signal restorationRequested()
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 12
        spacing: 7
        RowLayout {
            IconGlyph { glyph: "info"; paletteModel: panel.paletteModel }
            Label { text: "Detalhes e metadados"; color: panel.paletteModel.foreground; font.bold: true; font.pixelSize: 15; Layout.fillWidth: true }
        }
        FileArtwork {
            file: panel.file
            paletteModel: panel.paletteModel
            Layout.fillWidth: true
            Layout.preferredHeight: Math.min(170, Math.max(74, panel.height * .23))
        }
        Label {
            text: panel.file ? panel.file.name : "Selecione um item"
            textFormat: Text.PlainText
            maximumLineCount: 2
            elide: Text.ElideRight
            color: panel.paletteModel.foreground
            font.bold: true
            wrapMode: Text.Wrap
            Layout.fillWidth: true
        }
        Label { text: panel.file ? panel.file.kind + "  ·  " + panel.file.size : "Nenhum arquivo selecionado"; color: panel.paletteModel.muted; Layout.fillWidth: true; wrapMode: Text.Wrap }
        RowLayout {
            visible: panel.realFolder && !!panel.file && panel.file.kind !== "PASTA"
            Layout.fillWidth: true
            CommandButton {
                objectName: "openPreviewButton"
                paletteModel: panel.paletteModel
                text: "Visualizar"
                enabled: !panel.scanBusy
                Layout.fillWidth: true
                onClicked: panel.previewRequested()
            }
            CommandButton {
                objectName: "openRestorationButton"
                paletteModel: panel.paletteModel
                text: "Restaurar"
                visible: !!panel.file && !!panel.file.canRestore
                enabled: !panel.scanBusy
                Layout.fillWidth: true
                onClicked: panel.restorationRequested()
            }
        }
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
        CommandButton {
            paletteModel: panel.paletteModel
            text: "Gerar prévia de vídeo"
            glyph: "video"
            visible: panel.realFolder && !!panel.file && panel.file.category === "Vídeos"
            enabled: visible && !panel.scanBusy
            Layout.fillWidth: true
            onClicked: panel.videoRequested()
        }
        Label { visible: panel.videoMessage !== ""; text: panel.videoMessage; color: panel.paletteModel.muted; wrapMode: Text.WordWrap; Layout.fillWidth: true; font.pixelSize: 10 }
        ScrollView {
            Layout.fillWidth: true
            Layout.fillHeight: true
            clip: true
            TextArea {
                readOnly: true
                selectByMouse: true
                textFormat: TextEdit.PlainText
                wrapMode: TextEdit.Wrap
                font.pixelSize: 11
                color: panel.paletteModel.foreground
                text: panel.metadataText || (panel.realFolder ? "Metadados internos sob demanda. Nenhuma leitura automática de tags." : "Prévia sintética.")
                background: Rectangle { color: panel.paletteModel.canvas; radius: 5 }
            }
        }
        CommandButton {
            paletteModel: panel.paletteModel
            text: panel.metadataBusy ? "Consultando..." : "Verificar metadados"
            glyph: "search"
            enabled: panel.realFolder && !!panel.file && panel.file.kind !== "PASTA" && !panel.metadataBusy && !panel.scanBusy
            Layout.fillWidth: true
            onClicked: panel.metadataRequested()
        }
    }
}
