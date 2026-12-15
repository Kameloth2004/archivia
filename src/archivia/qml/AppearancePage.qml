import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: page
    required property string templateId
    signal templateChosen(string value)
    ScrollView {
        anchors.fill: parent; anchors.margins: 18; clip: true; contentWidth: availableWidth
        ColumnLayout {
            width: page.width - 42; spacing: 14
            Label { text: "Aparência"; color: page.paletteModel.foreground; font.pixelSize: 25; font.bold: true }
            Label { text: "A escolha é salva automaticamente e aplicada às janelas de trabalho."; color: page.paletteModel.muted; wrapMode: Text.Wrap; Layout.fillWidth: true }
            GridLayout {
                Layout.fillWidth: true; columns: width >= 830 ? 3 : width >= 550 ? 2 : 1
                columnSpacing: 12; rowSpacing: 12
                Repeater {
                    model: [{key:"graphite",label:"Graphite Pro",desc:"Estação profissional, compacta e modular."},{key:"cyber",label:"Cyber Neon",desc:"Ciano elétrico, geometria angular e âmbar."},{key:"glass",label:"Glass Light",desc:"Superfícies claras, suaves e espaçadas."}]
                    delegate: SectionPanel {
                        required property var modelData
                        paletteModel: page.paletteModel
                        emphasis: page.templateId === modelData.key
                        Layout.fillWidth: true; Layout.preferredHeight: 228
                        ColumnLayout {
                            anchors.fill: parent; anchors.margins: 10; spacing: 7
                            TemplatePreview { colors: themeTokens[modelData.key]; Layout.fillWidth: true; Layout.preferredHeight: 100 }
                            Label { text: modelData.label; color: page.paletteModel.foreground; font.bold: true; font.pixelSize: 16 }
                            Label { text: modelData.desc; color: page.paletteModel.muted; Layout.fillWidth: true; wrapMode: Text.Wrap; font.pixelSize: 11 }
                            Item { Layout.fillHeight: true }
                            CommandButton { paletteModel: page.paletteModel; text: page.templateId === modelData.key ? "Tema ativo" : "Aplicar tema"; highlightedAction: page.templateId === modelData.key; glyph: page.templateId === modelData.key ? "check" : "grid"; Layout.fillWidth: true; onClicked: page.templateChosen(modelData.key) }
                        }
                    }
                }
            }
            Label { text: "As prévias acima são esquemas do layout, não capturas reais."; color: page.paletteModel.muted; font.pixelSize: 11; wrapMode: Text.Wrap; Layout.fillWidth: true }
        }
    }
}
