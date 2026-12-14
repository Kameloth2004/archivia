import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: page
    required property string templateId
    signal templateChosen(string value)
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 22
        spacing: 12
        Label { text: "Aparência"; color: page.paletteModel.foreground; font.pixelSize: 24; font.bold: true }
        Label { text: "A preferência é salva automaticamente."; color: page.paletteModel.muted }
        Repeater {
            model: [{id:"graphite",label:"Graphite Pro",desc:"Grafite e turquesa — estação de trabalho",swatch:"#101820"},
                    {id:"cyber",label:"Cyber Neon",desc:"Escuro e ciano — visual tecnológico",swatch:"#06131b"},
                    {id:"glass",label:"Glass Light",desc:"Claro e azul — visual leve",swatch:"#e2edf4"}]
            delegate: CommandButton {
                required property var modelData
                paletteModel: page.paletteModel
                glyph: "grid"
                navigation: true
                text: modelData.label + "   /   " + modelData.desc
                highlightedAction: page.templateId === modelData.id
                Layout.fillWidth: true
                Layout.preferredHeight: 56
                onClicked: page.templateChosen(modelData.id)
            }
        }
        Item { Layout.fillHeight: true }
    }
}
