import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: page
    required property QtObject controller
    ColumnLayout {
        anchors.fill: parent; anchors.margins: 14; spacing: 8
        Label { text: "Origens e duplicidades"; color: page.paletteModel.foreground; font.bold: true; font.pixelSize: 22 }
        RowLayout {
            CommandButton { paletteModel: page.paletteModel; text: "Resumo das origens"; enabled: !page.controller.busy; onClicked: page.controller.loadOrigins() }
            Label { text: page.controller.scanId ? "Snapshot #" + page.controller.scanId : "Selecione snapshot na Biblioteca"; color: page.paletteModel.muted; Layout.fillWidth: true }
        }
        Label { text: "SHA-256: somente leitura, candidatos de mesmo tamanho no snapshot inteiro."; color: page.paletteModel.muted; wrapMode: Text.Wrap; Layout.fillWidth: true }
        RowLayout {
            ComboBox { id: category; model: page.controller.categories; textRole: "label"; valueRole: "key" }
            Label { text: "Candidatos"; color: page.paletteModel.muted }
            SpinBox { id: candidates; from: 1; to: 5000; value: 1000; editable: true }
            Label { text: "MiB/arquivo"; color: page.paletteModel.muted }
            SpinBox { id: fileLimit; from: 1; to: 16; value: 16; editable: true }
            Label { text: "MiB total"; color: page.paletteModel.muted }
            SpinBox { id: totalLimit; from: 1; to: 256; value: 64; editable: true }
        }
        CommandButton { paletteModel: page.paletteModel; text: "Verificar duplicidades"; enabled: page.controller.scanId > 0 && !page.controller.busy; onClicked: page.controller.findDuplicates(category.currentValue || "", candidates.value, fileLimit.value, totalLimit.value) }
        Label { text: page.controller.message; textFormat: Text.PlainText; color: page.paletteModel.accent; wrapMode: Text.Wrap; Layout.fillWidth: true }
        ScrollView {
            Layout.fillWidth: true; Layout.fillHeight: true; clip: true
            TextArea { readOnly: true; selectByMouse: true; textFormat: TextEdit.PlainText; wrapMode: TextEdit.Wrap; color: page.paletteModel.foreground
                text: "ORIGENS (último snapshot por origem)\n" + JSON.stringify(page.controller.origins, null, 2) + "\n\nDUPLICIDADES (verifique complete, skipped e limites)\n" + JSON.stringify(page.controller.duplicates, null, 2)
            }
        }
    }
}
