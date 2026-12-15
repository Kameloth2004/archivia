import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: page
    required property QtObject controller
    required property string sourceFolder
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 15
        spacing: 10
        Label { text: "Inventário da pasta atual"; color: page.paletteModel.foreground; font.pixelSize: 23; font.bold: true }
        Label { text: page.sourceFolder || "Escolha uma pasta no Explorador."; textFormat: Text.PlainText; color: page.paletteModel.muted; wrapMode: Text.Wrap; Layout.fillWidth: true }
        Label { text: "A gravação é explícita e revalida os arquivos."; color: page.paletteModel.muted; wrapMode: Text.Wrap; Layout.fillWidth: true }
        CheckBox { id: recursiveBox; text: "Incluir subpastas"; enabled: !page.controller.busy }
        RowLayout {
            CommandButton { paletteModel: page.paletteModel; text: "Examinar pasta"; glyph: "search"; enabled: !!page.sourceFolder && !page.controller.busy; onClicked: page.controller.examine(page.sourceFolder, recursiveBox.checked) }
            CommandButton { paletteModel: page.paletteModel; text: "Salvar inventário"; glyph: "disk"; enabled: page.controller.canSave && page.sourceFolder === page.controller.previewRoot && recursiveBox.checked === page.controller.previewRecursive && !page.controller.busy; onClicked: page.controller.save(page.sourceFolder) }
        }
        Label { text: page.controller.previewRoot ? "Prévia: " + page.controller.previewRoot + "  ·  " + page.controller.previewSummary.indexed_files + " arquivos (até 50 exibidos)" : "Nenhuma prévia"; textFormat: Text.PlainText; color: page.paletteModel.accent; wrapMode: Text.Wrap; Layout.fillWidth: true }
        Label { text: page.controller.message; textFormat: Text.PlainText; color: page.paletteModel.muted; wrapMode: Text.Wrap; Layout.fillWidth: true }
        CatalogRows { paletteModel: page.paletteModel; model: page.controller.previewRows; Layout.fillWidth: true; Layout.fillHeight: true }
        Label { text: "Banco V3: " + page.controller.database; textFormat: Text.PlainText; color: page.paletteModel.muted; elide: Text.ElideRight; Layout.fillWidth: true }
    }
}
