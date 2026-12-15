import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

SectionPanel {
    id: page
    required property QtObject controller
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 10
        Label { text: "Agente IA local"; font.pixelSize: 23; font.bold: true; color: page.paletteModel.foreground }
        Label { text: page.controller.scanId ? "Contexto fixo: snapshot #" + page.controller.scanId : "Selecione um snapshot na Biblioteca."; color: page.paletteModel.accent }
        Label { text: "Consulta ao catálogo via Ollama local. Organização, cópia e movimentação indisponíveis."; color: page.paletteModel.muted; wrapMode: Text.Wrap; Layout.fillWidth: true }
        RowLayout {
            TextField { id: modelField; placeholderText: "Modelo instalado no Ollama"; Layout.fillWidth: true; enabled: !page.controller.busy }
            ComboBox { model: page.controller.models; currentIndex: -1; displayText: currentIndex < 0 ? "Modelos locais" : currentText; enabled: !page.controller.busy; onActivated: modelField.text = currentText }
            CommandButton { paletteModel: page.paletteModel; text: "Detectar modelos"; enabled: !page.controller.busy; onClicked: page.controller.discoverModels() }
        }
        TextArea { id: promptField; placeholderText: "O que deseja encontrar no catálogo?"; wrapMode: TextEdit.Wrap; Layout.fillWidth: true; Layout.preferredHeight: 95; enabled: !page.controller.busy }
        CommandButton { paletteModel: page.paletteModel; glyph: "spark"; text: "Consultar"; enabled: page.controller.scanId > 0 && !page.controller.busy && !!modelField.text.trim() && !!promptField.text.trim(); onClicked: page.controller.ask(promptField.text, modelField.text) }
        Label { text: page.controller.message; textFormat: Text.PlainText; color: page.paletteModel.muted; Layout.fillWidth: true; wrapMode: Text.Wrap }
        ScrollView {
            Layout.fillWidth: true; Layout.fillHeight: true; clip: true
            TextArea { text: page.controller.answer; readOnly: true; selectByMouse: true; textFormat: TextEdit.PlainText; wrapMode: TextEdit.Wrap; color: page.paletteModel.foreground; background: Rectangle { color: page.paletteModel.canvas; radius: 5 } }
        }
    }
}
