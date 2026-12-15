import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: page
    required property QtObject controller
    function search() { controller.searchAdvanced(nameField.text, categoryBox.currentValue || "", extensionField.text, fromField.text, toField.text, sortBox.currentValue, scopeBox.currentValue) }
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 15
        spacing: 9
        RowLayout {
            Label { text: "Biblioteca de snapshots"; color: page.paletteModel.foreground; font.pixelSize: 22; font.bold: true }
            Item { Layout.fillWidth: true }
            CommandButton { paletteModel: page.paletteModel; text: "Atualizar histórico"; glyph: "disk"; enabled: !page.controller.busy; onClicked: page.controller.loadHistory() }
        }
        Label { text: "Selecione um snapshot. Os dados são históricos, não uma leitura contínua."; color: page.paletteModel.muted; wrapMode: Text.Wrap; Layout.fillWidth: true }
        ComboBox {
            id: historyBox
            Layout.fillWidth: true
            model: page.controller.history.map(function(s) { return {label: "#" + s.id + "  ·  " + s.root + "  ·  " + s.scanned_utc, key:s.id} })
            textRole: "label"
            valueRole: "key"
            currentIndex: -1
            displayText: currentIndex >= 0 ? currentText : "Selecione um snapshot"
            enabled: !page.controller.busy
            onActivated: function(index) { page.controller.selectScan(currentValue, categoryBox.currentValue || "") }
        }
        Label { text: page.controller.scanId ? "Snapshot ativo #" + page.controller.scanId + "  ·  " + page.controller.summary.indexed_files + " arquivos" : "Nenhum snapshot ativo"; color: page.paletteModel.accent }
        RowLayout {
            TextField { id: nameField; placeholderText: "Nome ou caminho relativo"; maximumLength: 200; Layout.fillWidth: true; onAccepted: { if (searchButton.enabled) page.search() } }
            ComboBox { id: categoryBox; model: page.controller.categories; textRole: "label"; valueRole: "key"; Layout.preferredWidth: 150 }
            TextField { id: extensionField; placeholderText: ".pdf"; maximumLength: 30; Layout.preferredWidth: 90 }
            CommandButton { id: searchButton; paletteModel: page.paletteModel; text: "Buscar"; glyph: "search"; enabled: page.controller.scanId > 0 && !page.controller.busy; onClicked: page.search() }
        }
        RowLayout {
            TextField { id: fromField; placeholderText: "De AAAA-MM-DD"; maximumLength: 10; Layout.fillWidth: true }
            TextField { id: toField; placeholderText: "Até AAAA-MM-DD"; maximumLength: 10; Layout.fillWidth: true }
            ComboBox { id: sortBox; textRole: "label"; valueRole: "key"; model: [{label:"Nome",key:"name"},{label:"Recentes",key:"newest"},{label:"Antigos",key:"oldest"}] }
            ComboBox { id: scopeBox; textRole: "label"; valueRole: "key"; model: [{label:"Caminho",key:"path"},{label:"Nome",key:"filename"}] }
        }
        Label { text: "Datas de modificação em UTC"; color: page.paletteModel.muted; font.pixelSize: 10 }
        Label { text: page.controller.message; textFormat: Text.PlainText; color: page.paletteModel.muted; wrapMode: Text.Wrap; Layout.fillWidth: true }
        CatalogRows { objectName: "libraryRows"; paletteModel: page.paletteModel; model: page.controller.rows; Layout.fillWidth: true; Layout.fillHeight: true }
        RowLayout {
            CommandButton { paletteModel: page.paletteModel; text: "Anterior"; enabled: !page.controller.busy && page.controller.page > 1; onClicked: page.controller.turnPage(-1) }
            Label { text: page.controller.count + " resultados  ·  Página " + page.controller.page + " / " + page.controller.pages; color: page.paletteModel.foreground; Layout.fillWidth: true }
            CommandButton { paletteModel: page.paletteModel; text: "Próxima"; enabled: !page.controller.busy && page.controller.page < page.controller.pages; onClicked: page.controller.turnPage(1) }
        }
    }
}
