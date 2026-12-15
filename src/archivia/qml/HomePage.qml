import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: page
    objectName: "homePage"
    required property QtObject catalog
    required property QtObject library
    required property QtObject organization
    signal navigate(string target)
    signal chooseFolder()
    ScrollView {
        anchors.fill: parent
        anchors.margins: 14
        clip: true
        contentWidth: availableWidth
        ColumnLayout {
            width: page.width - 32
            spacing: page.paletteModel.gap
            SectionPanel {
                paletteModel: page.paletteModel
                emphasis: true
                Layout.fillWidth: true; Layout.preferredHeight: 152
                ColumnLayout {
                    anchors.fill: parent; anchors.margins: 16
                    Label { text: "SEU ACERVO, SOB SEU CONTROLE"; color: page.paletteModel.accent; font.bold: true; font.pixelSize: 10 }
                    Label { text: "Biblioteca digital local"; color: page.paletteModel.foreground; font.pixelSize: 27; font.bold: true; Layout.fillWidth: true; elide: Text.ElideRight }
                    Label { text: "Explore, catalogue, encontre e organize seus arquivos."; color: page.paletteModel.muted; Layout.fillWidth: true; wrapMode: Text.Wrap }
                    Item { Layout.fillHeight: true }
                    RowLayout {
                        CommandButton { paletteModel: page.paletteModel; glyph: "folder"; text: "Escolher pasta"; highlightedAction: true; enabled: !page.catalog.busy && !page.organization.busy; onClicked: page.chooseFolder() }
                        CommandButton { paletteModel: page.paletteModel; glyph: "layers"; text: "Abrir biblioteca"; onClicked: page.navigate("Biblioteca") }
                    }
                }
            }
            GridLayout {
                Layout.fillWidth: true
                columns: width >= 780 ? 3 : 2
                rowSpacing: page.paletteModel.gap; columnSpacing: page.paletteModel.gap
                DashboardTile { paletteModel: page.paletteModel; glyph: "folder"; label: "Pasta ativa"; value: page.catalog.folder ? String(page.catalog.total) : "—"; detail: page.catalog.folder ? "Itens do diretório atual" : "Nenhuma pasta selecionada"; Layout.fillWidth: true }
                DashboardTile { paletteModel: page.paletteModel; glyph: "disk"; label: "Snapshot ativo"; value: page.library.scanId ? "#" + page.library.scanId : "—"; detail: page.library.scanId ? String(page.library.summary.indexed_files) + " arquivos catalogados" : "Selecione na biblioteca"; Layout.fillWidth: true }
                DashboardTile { paletteModel: page.paletteModel; glyph: "spark"; label: "Modelos detectados"; value: page.library.models.length ? String(page.library.models.length) : "—"; detail: "Consultar Ollama na página Agente IA"; Layout.fillWidth: true }
            }
            Label { text: "Acesso rápido"; color: page.paletteModel.foreground; font.pixelSize: 17; font.bold: true }
            GridLayout {
                Layout.fillWidth: true; columns: width >= 760 ? 3 : 2
                rowSpacing: page.paletteModel.gap; columnSpacing: page.paletteModel.gap
                Repeater {
                    model: [{label:"Explorador",icon:"folder"},{label:"Inventário",icon:"chart"},{label:"Análises",icon:"search"},{label:"Organização",icon:"layers"},{label:"Agente IA",icon:"spark"},{label:"Configurações",icon:"settings"}]
                    delegate: CommandButton {
                        required property var modelData
                        paletteModel: page.paletteModel; glyph: modelData.icon
                        text: modelData.label; navigation: true
                        Layout.fillWidth: true; Layout.preferredHeight: 48
                        enabled: !page.organization.busy
                        onClicked: page.navigate(modelData.label)
                    }
                }
            }
            SectionPanel {
                paletteModel: page.paletteModel
                Layout.fillWidth: true; Layout.preferredHeight: 116
                ColumnLayout {
                    anchors.fill: parent; anchors.margins: 12
                    Label { text: "Sessão local"; color: page.paletteModel.foreground; font.bold: true }
                    Label { text: page.catalog.folder || "Modo demonstração — nenhum arquivo pessoal aberto"; textFormat: Text.PlainText; color: page.paletteModel.muted; elide: Text.ElideMiddle; Layout.fillWidth: true }
                    Label { text: page.organization.moving ? "Movimentação autorizada em andamento" : "Movimentações exigem prévia e confirmação explícita."; color: page.paletteModel.accent; wrapMode: Text.Wrap; Layout.fillWidth: true }
                    Item { Layout.fillHeight: true }
                }
            }
        }
    }
}
