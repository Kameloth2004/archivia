import QtQuick
import QtQuick.Controls
import QtQuick.Dialogs
import QtQuick.Layouts

SectionPanel {
    id: page
    required property QtObject controller
    required property QtObject library
    required property bool explorerBusy
    required property string sourceFolder
    property url destination
    property var selected: []
    property string pendingMode: ""
    property string pendingToken: ""
    property var pendingFiles: []
    readonly property bool ready: !controller.busy && !library.busy && !explorerBusy && !!controller.token && controller.planSummary.complete === true && controller.planSummary.root === sourceFolder
    onSourceFolderChanged: { if (!controller.busy) controller.invalidate(); selected = [] }
    FolderDialog {
        id: picker
        title: "Escolher destino existente"
        onAccepted: { page.destination = selectedFolder; page.controller.invalidate(); page.selected = [] }
    }
    function confirm(mode) {
        if (!ready) return
        pendingMode = mode
        pendingToken = controller.token
        pendingFiles = mode === "conflict" ? [controller.conflict.file] : selected.slice()
        approval.text = ""
        confirmation.open()
    }
    Dialog {
        id: confirmation
        title: "CONFIRMAR MOVIMENTAÇÃO REAL"
        modal: true
        standardButtons: Dialog.NoButton
        width: Math.min(page.width - 30, 680)
        anchors.centerIn: parent
        contentItem: ColumnLayout {
            Label {
                Layout.fillWidth: true
                wrapMode: Text.Wrap
                textFormat: Text.PlainText
                text: "Origem: " + (page.controller.planSummary.root || "") + "\nDestino: " + (page.controller.planSummary.destination || "") + "\nArquivos: " + (page.pendingMode === "queue" ? page.controller.planSummary.proposed : page.pendingFiles.join(", ")) + (page.pendingMode === "conflict" ? "\nNovo nome: " + (page.controller.conflict.suggested_filename || "") : "") + "\n\nA origem só é removida após cópia verificada. Não há reversão automática. Digite a confirmação abaixo."
            }
            Label { text: page.controller.approvalPhrase }
            TextField { id: approval; Layout.fillWidth: true; placeholderText: "Confirmação exata" }
            RowLayout {
                Button { text: "Cancelar"; onClicked: confirmation.reject() }
                Button {
                    text: "Executar movimentação"
                    enabled: page.ready && approval.text === page.controller.approvalPhrase && page.pendingToken === page.controller.token
                    onClicked: {
                        let phrase = approval.text
                        confirmation.accept()
                        page.controller.execute(page.pendingToken, phrase, page.pendingMode, page.pendingFiles, page.sourceFolder)
                        approval.text = ""
                        page.selected = []
                    }
                }
            }
        }
    }
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 12
        spacing: 7
        Label { text: "Organização supervisionada"; font.bold: true; font.pixelSize: 21; color: page.paletteModel.foreground }
        Label { text: "Origem: " + (page.sourceFolder || "Escolha uma pasta no Explorador"); textFormat: Text.PlainText; elide: Text.ElideRight; Layout.fillWidth: true; color: page.paletteModel.muted }
        RowLayout {
            CommandButton { paletteModel: page.paletteModel; text: "Destino"; enabled: !page.controller.busy; onClicked: picker.open() }
            Label { text: page.destination.toString() || "Selecione destino"; textFormat: Text.PlainText; elide: Text.ElideRight; Layout.fillWidth: true; color: page.paletteModel.muted }
            ComboBox { id: category; model: page.library.categories.slice(1); textRole: "label"; valueRole: "key"; enabled: !page.controller.busy; onActivated: { page.controller.invalidate(); page.selected = [] } }
            CheckBox { id: recursive; text: "Subpastas"; checked: true; enabled: !page.controller.busy; onClicked: { page.controller.invalidate(); page.selected = [] } }
            CommandButton { paletteModel: page.paletteModel; text: "Preparar"; enabled: !!page.sourceFolder && !!page.destination.toString() && !page.controller.busy && !page.library.busy && !page.explorerBusy; onClicked: { page.selected = []; page.controller.prepare(page.sourceFolder, page.destination, category.currentValue, recursive.checked) } }
        }
        Label {
            Layout.fillWidth: true; wrapMode: Text.Wrap; textFormat: Text.PlainText; color: page.paletteModel.accent
            text: page.controller.token ? "Plano: " + page.controller.planSummary.proposed + " propostos · " + page.controller.planSummary.blocked + " bloqueados · " + page.controller.planSummary.pending + " pendentes. " + (page.controller.planSummary.complete ? "Completo." : "Incompleto: execução bloqueada.") + "\n" + page.controller.planSummary.root + " → " + page.controller.planSummary.destination : page.controller.message
        }
        ListView {
            id: actionList
            Layout.fillWidth: true; Layout.fillHeight: true; clip: true
            model: page.controller.actions
            ScrollBar.vertical: ScrollBar {}
            delegate: RowLayout {
                required property var modelData
                width: actionList.width
                CheckBox {
                    enabled: page.ready && modelData.status === "proposto"
                    checked: page.selected.indexOf(modelData.file) >= 0
                    onClicked: {
                        let values = page.selected.slice()
                        let i = values.indexOf(modelData.file)
                        if (checked && i < 0) values.push(modelData.file)
                        if (!checked && i >= 0) values.splice(i, 1)
                        page.selected = values
                    }
                }
                Label { text: modelData.file + " · " + modelData.status + (modelData.reason ? " · " + modelData.reason : ""); textFormat: Text.PlainText; elide: Text.ElideRight; Layout.fillWidth: true; color: page.paletteModel.foreground }
                CommandButton { paletteModel: page.paletteModel; text: "Conflito"; visible: modelData.reason === "destino_ja_existe"; enabled: page.ready; onClicked: page.controller.inspectConflict(modelData.file) }
            }
        }
        RowLayout {
            CommandButton { paletteModel: page.paletteModel; text: "Anterior"; enabled: page.controller.page > 1 && !page.controller.busy; onClicked: page.controller.turnPage(-1) }
            Label { text: "Página " + page.controller.page + "/" + page.controller.pages + " · " + page.selected.length + " selecionados"; color: page.paletteModel.muted; Layout.fillWidth: true }
            CommandButton { paletteModel: page.paletteModel; text: "Próxima"; enabled: page.controller.page < page.controller.pages && !page.controller.busy; onClicked: page.controller.turnPage(1) }
        }
        Label { visible: !!page.controller.conflict.file; textFormat: Text.PlainText; text: "Preservar as duas versões: " + (page.controller.conflict.suggested_filename || ""); color: page.paletteModel.accent; Layout.fillWidth: true; elide: Text.ElideRight }
        RowLayout {
            enabled: page.ready
            CommandButton { paletteModel: page.paletteModel; text: "Mover 1"; enabled: page.selected.length === 1; onClicked: page.confirm("one") }
            CommandButton { paletteModel: page.paletteModel; text: "Mover lote"; enabled: page.selected.length > 0 && page.selected.length <= 20; onClicked: page.confirm("batch") }
            CommandButton { paletteModel: page.paletteModel; text: "Mover todos prontos"; enabled: page.controller.planSummary.proposed > 0 && page.controller.planSummary.proposed <= 10000; onClicked: page.confirm("queue") }
            CommandButton { paletteModel: page.paletteModel; text: "Preservar versões"; enabled: !!page.controller.conflict.file; onClicked: page.confirm("conflict") }
        }
        RowLayout {
            CommandButton { paletteModel: page.paletteModel; text: "Interromper fila"; enabled: page.controller.moving; onClicked: page.controller.stop() }
            CommandButton { paletteModel: page.paletteModel; text: "Histórico"; enabled: !page.controller.busy; onClicked: page.controller.loadHistory() }
            ComboBox {
                model: page.controller.history.map(function(h) { return {label:h.timestamp + " · " + h.mode + " · " + h.state, key:h.id} })
                textRole: "label"; valueRole: "key"; currentIndex: -1
                displayText: currentIndex < 0 ? "Operações recentes" : currentText
                enabled: !page.controller.busy
                onActivated: page.controller.inspectHistory(currentValue)
                Layout.fillWidth: true
            }
        }
        Label { text: page.controller.progress || page.controller.message; textFormat: Text.PlainText; color: page.paletteModel.muted; Layout.fillWidth: true; elide: Text.ElideRight }
        ScrollView {
            Layout.fillWidth: true; Layout.preferredHeight: 100; clip: true
            TextArea { readOnly: true; selectByMouse: true; textFormat: TextEdit.PlainText; wrapMode: TextEdit.Wrap; color: page.paletteModel.foreground; text: page.controller.resultText }
        }
    }
}
