import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    id: win
    objectName: "archiviaQuick"
    width: 1440
    height: 850
    minimumWidth: 1000
    minimumHeight: 650
    visible: true
    title: "ArchivIA V3 — Protótipo visual"
    color: theme.canvas
    property alias templateId: theme.templateId
    property string currentPage: "Explorador"
    property string selectedName: ""
    property string selectedType: ""
    property string query: ""
    Theme { id: theme }
    function chooseTemplate(value) {
        if (["graphite", "cyber", "glass"].indexOf(value) !== -1)
            win.templateId = value
    }
    onQueryChanged: {
        if (!filteredFiles.some(function(f) { return f.name === win.selectedName })) {
            selectedName = ""
            selectedType = ""
        }
    }
    readonly property var demoFiles: [
        {name:"Relatório anual.pdf",kind:"PDF",tone:"#477fb8"},
        {name:"Inventário.xlsx",kind:"XLSX",tone:"#399b79"},
        {name:"Projeto 2026",kind:"PASTA",tone:"#d8aa55"},
        {name:"Fotografia 01.jpg",kind:"JPG",tone:"#4d899c"},
        {name:"Fotografia 02.png",kind:"PNG",tone:"#7b77ae"},
        {name:"Vídeo de exemplo.mp4",kind:"MP4",tone:"#617ab1"},
        {name:"Gravação.wav",kind:"WAV",tone:"#a77cbd"},
        {name:"Manual técnico.pdf",kind:"PDF",tone:"#477fb8"},
        {name:"Notas.txt",kind:"TXT",tone:"#728c99"},
        {name:"Arquivo.json",kind:"JSON",tone:"#399b79"},
        {name:"Biblioteca",kind:"PASTA",tone:"#d8aa55"},
        {name:"Imagem de referência.webp",kind:"WEBP",tone:"#4d899c"}
    ]
    readonly property var filteredFiles: demoFiles.filter(function(f) {
        return f.name.toLowerCase().indexOf(win.query.toLowerCase()) !== -1
    })
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 12
        spacing: 10
        SectionPanel {
            paletteModel: theme
            Layout.fillWidth: true
            Layout.preferredHeight: 70
            RowLayout {
                anchors.fill: parent
                anchors.margins: 14
                spacing: 16
                Label { text: "◈  ArchivIA"; color: theme.accent; font.pixelSize: 27; font.bold: true }
                Label { text: "V3   /   WORKSPACE"; color: theme.muted; font.pixelSize: 12 }
                Item { Layout.fillWidth: true }
                Label { text: "●  PROTÓTIPO LOCAL"; color: theme.accent; font.pixelSize: 12 }
                ComboBox {
                    objectName: "templateSelector"
                    model: ["Graphite Pro", "Cyber Neon", "Glass Light"]
                    currentIndex: win.templateId === "cyber" ? 1 : win.templateId === "glass" ? 2 : 0
                    onActivated: function(index) { win.chooseTemplate(["graphite","cyber","glass"][index]) }
                    Layout.preferredWidth: 160
                }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 10
            SectionPanel {
                paletteModel: theme
                Layout.preferredWidth: 178
                Layout.fillHeight: true
                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 12
                    spacing: 8
                    Label { text: "ESPAÇO DE TRABALHO"; color: theme.muted; font.pixelSize: 10 }
                    Repeater {
                        model: ["Início","Explorador","Biblioteca","Inventário","Agente IA","Configurações"]
                        delegate: CommandButton {
                            required property string modelData
                            paletteModel: theme
                            text: modelData
                            highlightedAction: win.currentPage === modelData
                            Layout.fillWidth: true
                            onClicked: win.currentPage = modelData
                        }
                    }
                    Item { Layout.fillHeight: true }
                    Label { text: "DADOS SINTÉTICOS"; color: theme.accent; font.pixelSize: 10 }
                    Label { text: "Nenhum acesso a arquivos"; color: theme.muted; wrapMode: Text.WordWrap; Layout.fillWidth: true }
                }
            }
            ColumnLayout {
                Layout.fillWidth: true
                Layout.fillHeight: true
                spacing: 10
                SectionPanel {
                    paletteModel: theme
                    Layout.fillWidth: true
                    Layout.preferredHeight: 86
                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: 12
                        RowLayout {
                            Label { text: win.currentPage; color: theme.foreground; font.pixelSize: 21; font.bold: true }
                            Item { Layout.fillWidth: true }
                            CommandButton { paletteModel: theme; text: "Analisar pasta"; enabled: false }
                            CommandButton { paletteModel: theme; text: "Organizar"; enabled: false }
                        }
                        RowLayout {
                            Label { text: "Acervo  /  Demonstração"; color: theme.muted; font.pixelSize: 12 }
                            Item { Layout.fillWidth: true }
                            TextField {
                                objectName: "searchField"
                                placeholderText: "Buscar arquivos..."
                                text: win.query
                                onTextEdited: win.query = text
                                color: theme.foreground
                                placeholderTextColor: theme.muted
                                background: Rectangle { color: theme.raised; radius: 5; border.color: theme.border }
                                Layout.preferredWidth: 225
                                enabled: win.currentPage === "Explorador"
                            }
                        }
                    }
                }
                SectionPanel {
                    paletteModel: theme
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: 12
                        Label { text: win.currentPage === "Explorador" ? "ARQUIVOS  /  " + win.filteredFiles.length + " ITENS" : "MÓDULO EM PREPARAÇÃO"; color: theme.muted; font.pixelSize: 11 }
                        GridView {
                            objectName: "fileGrid"
                            visible: win.currentPage === "Explorador"
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            clip: true
                            model: win.filteredFiles
                            cellWidth: Math.max(128, Math.floor(width / Math.max(1,Math.floor(width / 148))))
                            cellHeight: 134
                            delegate: Rectangle {
                                required property var modelData
                                width: GridView.view.cellWidth - 8
                                height: 126
                                radius: 7
                                color: win.selectedName === modelData.name ? theme.selected : theme.raised
                                border.color: win.selectedName === modelData.name ? theme.accent : theme.border
                                Column {
                                    anchors.fill: parent
                                    anchors.margins: 9
                                    spacing: 7
                                    Rectangle {
                                        width: parent.width
                                        height: 76
                                        radius: 5
                                        gradient: Gradient {
                                            GradientStop { position: 0; color: modelData.tone }
                                            GradientStop { position: 1; color: theme.panel }
                                        }
                                        Label { anchors.centerIn: parent; text: modelData.kind; color: "#ffffff"; font.bold: true; font.pixelSize: 17 }
                                    }
                                    Label { width: parent.width; text: modelData.name; color: theme.foreground; elide: Text.ElideRight; font.pixelSize: 12 }
                                }
                                TapHandler { onTapped: { win.selectedName = modelData.name; win.selectedType = modelData.kind } }
                            }
                        }
                        ColumnLayout {
                            visible: win.currentPage === "Configurações"
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            Label { text: "Aparência"; color: theme.foreground; font.pixelSize: 22; font.bold: true }
                            Label { text: "Escolha o estilo visual. A preferência é salva automaticamente."; color: theme.muted; wrapMode: Text.WordWrap; Layout.fillWidth: true }
                            Repeater {
                                model: [{id:"graphite",label:"Graphite Pro",description:"Grafite e turquesa — estação de trabalho"},
                                        {id:"cyber",label:"Cyber Neon",description:"Escuro e ciano — visual tecnológico"},
                                        {id:"glass",label:"Glass Light",description:"Claro e azul — visual leve"}]
                                delegate: CommandButton {
                                    required property var modelData
                                    paletteModel: theme
                                    text: modelData.label + "  —  " + modelData.description
                                    highlightedAction: win.templateId === modelData.id
                                    Layout.fillWidth: true
                                    Layout.preferredHeight: 48
                                    onClicked: win.chooseTemplate(modelData.id)
                                }
                            }
                            Item { Layout.fillHeight: true }
                        }
                        Label {
                            visible: win.currentPage !== "Explorador" && win.currentPage !== "Configurações"
                            text: "Esta página ainda não está conectada ao núcleo da V2."
                            color: theme.muted
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            wrapMode: Text.WordWrap
                        }
                    }
                }
            }
            SectionPanel {
                paletteModel: theme
                Layout.preferredWidth: 254
                Layout.fillHeight: true
                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 14
                    Label { text: "Detalhes e metadados"; color: theme.foreground; font.pixelSize: 16; font.bold: true }
                    Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 146
                        radius: 8
                        color: theme.raised
                        border.color: theme.border
                        Label { anchors.centerIn: parent; text: win.selectedType || "◈"; color: theme.accent; font.pixelSize: 32 }
                    }
                    Label { text: win.selectedName || "Selecione um item"; color: theme.foreground; wrapMode: Text.Wrap; Layout.fillWidth: true }
                    Label { text: "Tipo: " + (win.selectedType || "—"); color: theme.muted }
                    Label { text: "Origem: demonstração"; color: theme.muted }
                    CommandButton { paletteModel: theme; text: "Verificar metadados"; enabled: false; Layout.fillWidth: true }
                    Item { Layout.fillHeight: true }
                }
            }
        }
        SectionPanel {
            paletteModel: theme
            Layout.fillWidth: true
            Layout.preferredHeight: 33
            RowLayout {
                anchors.fill: parent
                anchors.margins: 8
                Label { text: "●  Modo visual — operações reais desativadas"; color: theme.accent; font.pixelSize: 11 }
                Item { Layout.fillWidth: true }
                Label { text: "ArchivIA 3.0.0.dev0"; color: theme.muted; font.pixelSize: 11 }
            }
        }
    }
}
