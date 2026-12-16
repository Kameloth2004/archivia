import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Dialogs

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
    background: WorkspaceBackdrop { paletteModel: theme }
    readonly property bool compactNavigation: width < 1140
    property bool inspectorEnabled: true
    property bool foldersEnabled: true
    property bool denseList: false
    onClosing: function(close) {
        if (libraryController.busy || organizationController.busy || catalogController.busy || catalogController.metadataBusy || catalogController.dialogBusy) close.accepted = false
        else {
            catalogController.stopVideoThumbnails()
            organizationController.shutdown()
        }
    }
    property alias templateId: theme.templateId
    property string currentPage: "Explorador"
    property string selectedName: ""
    property string query: ""
    property string category: "Tudo"
    readonly property var categories: ["Tudo","Documentos","Imagens","Vídeos","Áudios","Pastas","Outros"]
    readonly property var demoFiles: [
    {
        "name": "Relatório anual.pdf",
        "kind": "PDF",
        "category": "Documentos",
        "icon": "doc",
        "tone": "#395f91",
        "size": "1,2 MB",
        "art": ""
    },
    {
        "name": "Inventário.xlsx",
        "kind": "XLSX",
        "category": "Documentos",
        "icon": "sheet",
        "tone": "#287c58",
        "size": "84 KB",
        "art": ""
    },
    {
        "name": "Projeto 2026",
        "kind": "PASTA",
        "category": "Pastas",
        "icon": "folder",
        "tone": "#a67936",
        "size": "—",
        "art": ""
    },
    {
        "name": "Fotografia 01.jpg",
        "kind": "JPG",
        "category": "Imagens",
        "icon": "photo",
        "tone": "#456c7a",
        "size": "2,8 MB",
        "art": "architecture"
    },
    {
        "name": "Fotografia 02.png",
        "kind": "PNG",
        "category": "Imagens",
        "icon": "photo",
        "tone": "#6d6896",
        "size": "1,5 MB",
        "art": "mountain"
    },
    {
        "name": "Vídeo de exemplo.mp4",
        "kind": "MP4",
        "category": "Vídeos",
        "icon": "video",
        "tone": "#46618d",
        "size": "18 MB",
        "art": "coast"
    },
    {
        "name": "Gravação.wav",
        "kind": "WAV",
        "category": "Áudios",
        "icon": "audio",
        "tone": "#76588e",
        "size": "4,1 MB",
        "art": ""
    },
    {
        "name": "Manual técnico.pdf",
        "kind": "PDF",
        "category": "Documentos",
        "icon": "doc",
        "tone": "#395f91",
        "size": "640 KB",
        "art": ""
    },
    {
        "name": "Notas.txt",
        "kind": "TXT",
        "category": "Documentos",
        "icon": "doc",
        "tone": "#526b79",
        "size": "12 KB",
        "art": ""
    },
    {
        "name": "Arquivo.json",
        "kind": "JSON",
        "category": "Outros",
        "icon": "code",
        "tone": "#287c58",
        "size": "9 KB",
        "art": ""
    },
    {
        "name": "Biblioteca",
        "kind": "PASTA",
        "category": "Pastas",
        "icon": "folder",
        "tone": "#a67936",
        "size": "—",
        "art": ""
    },
    {
        "name": "Imagem de referência.webp",
        "kind": "WEBP",
        "category": "Imagens",
        "icon": "photo",
        "tone": "#456c7a",
        "size": "290 KB",
        "art": "forest"
    },
    {
        "name": "Paisagem.jpg",
        "kind": "JPG",
        "category": "Imagens",
        "icon": "photo",
        "tone": "#456c7a",
        "size": "3,2 MB",
        "art": "mountain"
    },
    {
        "name": "Catálogo.pdf",
        "kind": "PDF",
        "category": "Documentos",
        "icon": "doc",
        "tone": "#395f91",
        "size": "2,1 MB",
        "art": ""
    },
    {
        "name": "Costa.png",
        "kind": "PNG",
        "category": "Imagens",
        "icon": "photo",
        "tone": "#456c7a",
        "size": "1,1 MB",
        "art": "coast"
    },
    {
        "name": "Áudio de exemplo.mp3",
        "kind": "MP3",
        "category": "Áudios",
        "icon": "audio",
        "tone": "#76588e",
        "size": "5,2 MB",
        "art": ""
    },
    {
        "name": "Relatório de mídia.xlsx",
        "kind": "XLSX",
        "category": "Documentos",
        "icon": "sheet",
        "tone": "#287c58",
        "size": "48 KB",
        "art": ""
    },
    {
        "name": "Fotos",
        "kind": "PASTA",
        "category": "Pastas",
        "icon": "folder",
        "tone": "#a67936",
        "size": "—",
        "art": ""
    },
    {
        "name": "Floresta.jpg",
        "kind": "JPG",
        "category": "Imagens",
        "icon": "photo",
        "tone": "#456c7a",
        "size": "2,3 MB",
        "art": "forest"
    },
    {
        "name": "Projeto visual.svg",
        "kind": "SVG",
        "category": "Imagens",
        "icon": "photo",
        "tone": "#456c7a",
        "size": "22 KB",
        "art": "architecture"
    },
    {
        "name": "Anotações.md",
        "kind": "MD",
        "category": "Documentos",
        "icon": "doc",
        "tone": "#526b79",
        "size": "4 KB",
        "art": ""
    },
    {
        "name": "Clipe.mp4",
        "kind": "MP4",
        "category": "Vídeos",
        "icon": "video",
        "tone": "#46618d",
        "size": "9,3 MB",
        "art": "mountain"
    },
    {
        "name": "Configuração.toml",
        "kind": "TOML",
        "category": "Outros",
        "icon": "code",
        "tone": "#287c58",
        "size": "5 KB",
        "art": ""
    },
    {
        "name": "Acervo antigo",
        "kind": "PASTA",
        "category": "Pastas",
        "icon": "folder",
        "tone": "#a67936",
        "size": "—",
        "art": ""
    }
]
    readonly property bool realFolder: catalogController.folder !== ""
    readonly property var activeFiles: realFolder ? catalogController.files : demoFiles
    property int tileSize: theme.tile
    property bool reverseOrder: false
    readonly property var filteredFiles: activeFiles.filter(function(f) {
        return (win.category === "Tudo" || f.category === win.category)
            && f.name.toLowerCase().indexOf(win.query.toLowerCase()) !== -1
    }).sort(function(a, b) {
        return (win.reverseOrder ? -1 : 1) * a.name.localeCompare(b.name)
    })
    readonly property var selectedFile: filteredFiles.find(function(f) { return f.name === win.selectedName }) || null
    readonly property string selectedType: selectedFile ? selectedFile.kind : ""
    onSelectedNameChanged: catalogController.selectFile(realFolder ? selectedName : "")
    onFilteredFilesChanged: {
        if (selectedName && !filteredFiles.some(function(f) { return f.name === selectedName }))
            selectedName = ""
    }
    Theme { id: theme }
    FolderDialog {
        id: folderPicker
        title: "Escolher pasta para leitura"
        onAccepted: catalogController.openFolder(selectedFolder)
    }
    Connections {
        target: catalogController
        function onFolderChanged() {
            win.selectedName = ""
            win.query = ""
            win.category = "Tudo"
        }
    }
    palette.window: theme.canvas
    palette.windowText: theme.foreground
    palette.base: theme.panel
    palette.alternateBase: theme.raised
    palette.text: theme.foreground
    palette.button: theme.raised
    palette.buttonText: theme.foreground
    palette.highlight: theme.selected
    palette.highlightedText: theme.foreground
    palette.placeholderText: theme.muted
    readonly property bool canGoBack: category !== "Tudo" || query !== "" || catalogController.canGoUp
    function goBack() {
        if (catalogController.busy || catalogController.dialogBusy || organizationController.busy) return
        if (category !== "Tudo" || query !== "") {
            category = "Tudo"
            query = ""
            selectedName = ""
        } else {
            catalogController.goUp()
        }
    }
    function chooseTemplate(value) {
        if (["graphite","cyber","glass"].indexOf(value) !== -1)
            templateId = value
    }
    function chooseCategory(value) {
        if (categories.indexOf(value) !== -1)
            category = value
    }
    ColumnLayout {
        anchors.fill: parent
        anchors.margins: theme.gap
        spacing: theme.gap
        SectionPanel {
            paletteModel: theme
            Layout.fillWidth: true
            emphasis: theme.cyber
            Layout.preferredHeight: theme.headerHeight
            RowLayout {
                anchors.fill: parent
                anchors.margins: 12
                spacing: 12
                Image { source: "assets/logo.svg"; Layout.preferredWidth: 44; Layout.preferredHeight: 44 }
                ColumnLayout {
                    spacing: 0
                    Label { objectName: "workspaceTitle"; text: "ArchivIA V3"; color: theme.accent; font.pixelSize: 25; font.bold: true }
                    Label { text: "Bibliotecário digital local"; color: theme.muted; font.pixelSize: 11 }
                }
                Rectangle { Layout.preferredWidth: 1; Layout.preferredHeight: 35; color: theme.border }
                Label { text: "Organize, catalogue e encontre seus arquivos"; visible: win.width > 1200; color: theme.foreground; font.pixelSize: 12 }
                Item { Layout.fillWidth: true }
                Label { text: organizationController.busy || libraryController.busy || catalogController.busy ? "●  PROCESSANDO" : win.realFolder ? "●  SESSÃO LOCAL" : "●  DEMONSTRAÇÃO"; color: theme.accent; font.pixelSize: 11 }
                CommandButton { paletteModel: theme; glyph: "settings"; text: win.templateId === "cyber" ? "Cyber Neon" : win.templateId === "glass" ? "Glass Light" : "Graphite Pro"; enabled: !organizationController.busy; onClicked: win.currentPage = "Configurações" }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            spacing: 8
            SectionPanel {
                paletteModel: theme
                objectName: "navigationRail"
                Layout.preferredWidth: win.compactNavigation ? 62 : theme.navigationWidth
                Layout.fillHeight: true
                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 10
                    spacing: 5
                    Label { visible: !win.compactNavigation; text: "ESPAÇO DE TRABALHO"; color: theme.muted; font.pixelSize: 10 }
                    Repeater {
                        model: [{label:"Início",icon:"home"},{label:"Explorador",icon:"folder"},{label:"Biblioteca",icon:"layers"},{label:"Documentos",icon:"doc"},{label:"Inventário",icon:"chart"},{label:"Análises",icon:"chart"},{label:"Organização",icon:"layers"},{label:"Agente IA",icon:"spark"},{label:"Configurações",icon:"settings"}]
                        delegate: CommandButton {
                            required property var modelData
                            paletteModel: theme
                            glyph: modelData.icon
                            text: modelData.label
                            navigation: true
                            compact: win.compactNavigation
                            highlightedAction: win.currentPage === modelData.label
                            Layout.fillWidth: true
                            enabled: !organizationController.busy
                            onClicked: win.currentPage = modelData.label
                        }
                    }
                    Rectangle { Layout.fillWidth: true; height: 1; color: theme.border }
                    SectionPanel {
                        paletteModel: theme
                        Layout.fillWidth: true
                        visible: !win.compactNavigation
                        Layout.preferredHeight: 96
                        ColumnLayout {
                            anchors.fill: parent; anchors.margins: 10; spacing: 6
                            Label { text: "Biblioteca local"; color: theme.foreground; font.bold: true }
                            Label { text: win.realFolder ? catalogController.total + " itens" : win.demoFiles.length + " itens sintéticos"; color: theme.muted; font.pixelSize: 11 }
                            Rectangle {
                                Layout.fillWidth: true; height: 5; radius: 2; color: theme.raised
                                Rectangle { width: parent.width * (win.realFolder ? (catalogController.total ? catalogController.files.length / catalogController.total : 0) : 1); height: parent.height; radius: 2; color: theme.accent }
                            }
                            Label { text: win.realFolder ? "Leitura local" : "Modo demonstração"; color: theme.accent; font.pixelSize: 10 }
                        }
                    }
                    Item { Layout.fillHeight: true }
                    Label { visible: !win.compactNavigation; text: win.realFolder ? "Somente leitura da pasta escolhida" : "Sem acesso à biblioteca real"; color: theme.muted; font.pixelSize: 10; wrapMode: Text.WordWrap; Layout.fillWidth: true }
                }
            }
            ColumnLayout {
                Layout.fillWidth: true
                Layout.fillHeight: true
                spacing: 8
                SectionPanel {
                    paletteModel: theme
                    Layout.fillWidth: true
                    Layout.preferredHeight: 90
                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: 9
                        spacing: 6
                        RowLayout {
                            Label { text: win.currentPage; color: theme.foreground; font.pixelSize: 20; font.bold: true }
                            Item { Layout.fillWidth: true }
                            CommandButton { paletteModel: theme; glyph: "folder"; text: "Escolher pasta"; enabled: !catalogController.busy && !organizationController.busy; onClicked: folderPicker.open() }
                            CommandButton { paletteModel: theme; glyph: "grid"; text: "Analisar"; enabled: win.realFolder && !catalogController.busy && !libraryController.busy && !organizationController.busy; onClicked: win.currentPage = "Inventário" }
                            CommandButton { paletteModel: theme; glyph: "layers"; text: "Organizar"; enabled: win.realFolder && !organizationController.busy; onClicked: win.currentPage = "Organização" }
                        }
                        RowLayout {
                            CommandButton { objectName: "explorerBackButton"; paletteModel: theme; text: "↑"; visible: win.currentPage === "Explorador"; enabled: win.canGoBack && !organizationController.busy && !catalogController.busy && !catalogController.dialogBusy; onClicked: win.goBack(); Accessible.name: "Voltar à pasta ou listagem anterior"; ToolTip.visible: hovered; ToolTip.text: "Voltar à pasta ou listagem anterior" }
                            CommandButton { paletteModel: theme; text: "Atualizar"; visible: win.realFolder; enabled: !organizationController.busy && !catalogController.busy; onClicked: catalogController.refresh() }
                            IconGlyph { glyph: "folder"; paletteModel: theme }
                            Label { text: (win.realFolder ? catalogController.folder : "Acervo  ›  Demonstração") + "  ›  " + win.category; color: theme.muted; font.pixelSize: 11; Layout.fillWidth: true; elide: Text.ElideRight }
                            IconGlyph { glyph: "search"; paletteModel: theme }
                            TextField {
                                objectName: "searchField"
                                placeholderText: "Buscar arquivos..."
                                text: win.query
                                onTextEdited: win.query = text
                                color: theme.foreground
                                placeholderTextColor: theme.muted
                                font.pixelSize: 12
                                background: Rectangle { color: theme.raised; radius: 5; border.color: theme.border }
                                Layout.preferredWidth: 220
                                enabled: win.currentPage === "Explorador"
                            }
                        }
                    }
                }
                RowLayout {
                    visible: win.currentPage === "Explorador"
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    spacing: 8
                    FolderTree {
                        objectName: "folderPanel"
                        visible: win.foldersEnabled && win.width >= 1200
                        paletteModel: theme
                        activeCategory: win.category
                        realFolder: win.realFolder
                        directories: catalogController.directories
                        onFolderChosen: function(name) { if (!organizationController.busy) catalogController.enterFolder(name) }
                        Layout.preferredWidth: theme.light ? 180 : 164
                        Layout.fillHeight: true
                        onCategoryChosen: function(value) { win.chooseCategory(value) }
                    }
                    SectionPanel {
                        paletteModel: theme
                        Layout.fillWidth: true
                        Layout.fillHeight: true
                        ColumnLayout {
                            anchors.fill: parent
                            anchors.margins: 8
                            spacing: 6
                            Flickable {
                                Layout.fillWidth: true
                                Layout.preferredHeight: 36
                                contentWidth: filters.width
                                contentHeight: height
                                clip: true
                                Row {
                                    id: filters
                                    spacing: 4
                                    Repeater {
                                        model: win.categories
                                        delegate: CommandButton {
                                            required property string modelData
                                            paletteModel: theme
                                            text: modelData
                                            highlightedAction: win.category === modelData
                                            onClicked: win.chooseCategory(modelData)
                                        }
                                    }
                                }
                            }
                            Rectangle { Layout.fillWidth: true; height: 1; color: theme.border }
                            RowLayout {
                                Layout.fillWidth: true
                                CommandButton { paletteModel: theme; glyph: "folder"; text: "Pastas"; visible: win.width >= 1200; highlightedAction: win.foldersEnabled; onClicked: win.foldersEnabled = !win.foldersEnabled }
                                CommandButton { paletteModel: theme; glyph: "info"; text: "Detalhes"; highlightedAction: win.inspectorEnabled; onClicked: win.inspectorEnabled = !win.inspectorEnabled }
                                Label { visible: win.width >= 1280; text: "Ordenar por nome"; color: theme.muted; font.pixelSize: 11 }
                                CommandButton { paletteModel: theme; text: win.reverseOrder ? "Z–A" : "A–Z"; onClicked: win.reverseOrder = !win.reverseOrder }
                                Item { Layout.fillWidth: true }
                                CommandButton { paletteModel: theme; glyph: "grid"; text: win.denseList ? "Lista" : "Grade"; highlightedAction: win.denseList; onClicked: win.denseList = !win.denseList }
                                Slider {
                                    objectName: "tileSlider"
                                    from: 90; to: 170; stepSize: 10
                                    value: win.tileSize
                                    onMoved: win.tileSize = Math.round(value)
                                    visible: !win.denseList && win.width >= 1220
                                    Layout.preferredWidth: 90
                                }
                            }
                            Label {
                                visible: catalogController.message !== ""
                                text: catalogController.message
                                color: theme.accent
                                wrapMode: Text.Wrap
                                Layout.fillWidth: true
                            }
                            GridView {
                                objectName: "fileGrid"
                                Layout.fillWidth: true
                                Layout.fillHeight: true
                                clip: true
                                model: win.filteredFiles
                                cellWidth: win.denseList ? Math.max(1, width) : Math.max(1, Math.floor(width / Math.max(1,Math.floor(width / win.tileSize))))
                                cellHeight: win.denseList ? 56 : win.tileSize + 24
                                ScrollBar.vertical: ScrollBar {}
                                delegate: FileCard {
                                    required property var modelData
                                    file: modelData
                                    listMode: win.denseList
                                    paletteModel: theme
                                    width: GridView.view.cellWidth - 4
                                    height: GridView.view.cellHeight - 4
                                    chosen: win.selectedName === modelData.name
                                    canEditImage: win.realFolder && !!modelData.canRestore && !catalogController.busy && !catalogController.dialogBusy && !organizationController.busy
                                    onContextRequested: win.selectedName = modelData.name
                                    onEditRequested: catalogController.openRestoration(modelData.name)
                                    onClicked: win.selectedName = modelData.name
                                    onDoubleClicked: {
                                        if (!win.realFolder || organizationController.busy) return
                                        if (modelData.kind === "PASTA")
                                            catalogController.enterFolder(modelData.name)
                                        else
                                            catalogController.openPreview(modelData.name, win.filteredFiles.map(function(f) { return f.name }))
                                    }
                                }
                            }
                            RowLayout {
                                Layout.fillWidth: true
                                Label {
                                    text: win.filteredFiles.length + " exibidos" + (win.realFolder ? " / " + catalogController.total + " na pasta" : "") + "  ·  " + (win.selectedFile ? "1 selecionado" : "Nenhum selecionado")
                                    color: theme.muted; font.pixelSize: 11
                                    Layout.fillWidth: true; elide: Text.ElideRight
                                }
                                CommandButton { paletteModel: theme; text: "Carregar mais"; visible: win.realFolder && catalogController.hasMore; enabled: !catalogController.busy; onClicked: catalogController.loadMore() }
                                CommandButton { paletteModel: theme; text: "Demonstração"; visible: win.realFolder; enabled: !organizationController.busy && !catalogController.busy; onClicked: catalogController.showDemo() }
                            }
                        }
                    }
                    Inspector {
                        objectName: "inspectorPanel"
                        visible: win.inspectorEnabled
                        paletteModel: theme
                        file: win.selectedFile
                        realFolder: win.realFolder
                        metadataText: catalogController.metadataText
                        metadataBusy: catalogController.metadataBusy
                        videoMessage: catalogController.videoMessage
                        scanBusy: catalogController.busy || catalogController.dialogBusy || organizationController.busy
                        onPreviewRequested: catalogController.openPreview(win.selectedName, win.filteredFiles.map(function(f) { return f.name }))
                        onRestorationRequested: catalogController.openRestoration(win.selectedName)
                        onMetadataRequested: catalogController.readMetadata()
                        onVideoRequested: catalogController.requestVideo()
                        Layout.preferredWidth: win.width < 1200 ? 220 : theme.light ? 272 : 256
                        Layout.fillHeight: true
                    }
                }
                AppearancePage {
                    visible: win.currentPage === "Configurações"
                    paletteModel: theme
                    templateId: win.templateId
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    onTemplateChosen: function(value) { win.chooseTemplate(value) }
                }
                InventoryPage {
                    visible: win.currentPage === "Inventário"
                    paletteModel: theme
                    controller: libraryController
                    sourceFolder: catalogController.folder
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                }
                LibraryPage {
                    visible: win.currentPage === "Biblioteca" || win.currentPage === "Documentos"
                    paletteModel: theme
                    controller: libraryController
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                }
                AnalysisPage {
                    visible: win.currentPage === "Análises"
                    paletteModel: theme
                    controller: libraryController
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                }
                OrganizationPage {
                    visible: win.currentPage === "Organização"
                    paletteModel: theme
                    controller: organizationController
                    library: libraryController
                    explorerBusy: catalogController.busy || catalogController.metadataBusy || catalogController.dialogBusy
                    sourceFolder: catalogController.folder
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                }
                AgentPage {
                    visible: win.currentPage === "Agente IA"
                    paletteModel: theme
                    controller: libraryController
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                }
                HomePage {
                    visible: win.currentPage === "Início"
                    paletteModel: theme
                    catalog: catalogController
                    library: libraryController
                    organization: organizationController
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    onNavigate: function(target) { win.currentPage = target }
                    onChooseFolder: { win.currentPage = "Explorador"; folderPicker.open() }
                }
            }
        }
        SectionPanel {
            paletteModel: theme
            Layout.fillWidth: true
            Layout.preferredHeight: 30
            RowLayout {
                anchors.fill: parent
                anchors.margins: 7
                Label { text: organizationController.moving ? "●  Movimentação supervisionada em curso" : win.realFolder ? "●  Explorador em leitura — organização exige autorização" : "●  Modo demonstração"; color: theme.accent; font.pixelSize: 11 }
                Item { Layout.fillWidth: true }
                Label { text: "ArchivIA V3  ·  Desenvolvimento"; color: theme.muted; font.pixelSize: 11 }
            }
        }
    }
}
