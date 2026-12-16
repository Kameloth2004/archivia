import QtQuick
import QtQuick.Controls

Item {
    id: art
    required property QtObject paletteModel
    property var file: null
    readonly property string videoRef: file && file.category === "Vídeos" && file.ref ? file.ref : ""
    property string videoSource: ""
    function refreshVideo() {
        if (!videoRef) {
            videoSource = ""
            return
        }
        if (visible && catalogController && !catalogController.busy && !catalogController.dialogBusy)
            videoSource = catalogController.requestVideoThumbnail(videoRef)
    }
    onVideoRefChanged: {
        videoSource = ""
        refreshVideo()
    }
    onVisibleChanged: if (visible) refreshVideo()
    Component.onCompleted: refreshVideo()
    Connections {
        target: catalogController
        function onVideoThumbnailReady(ref) {
            if (ref === art.videoRef)
                art.videoSource = "image://quickthumb/" + ref
        }
        function onBusyChanged() {
            if (!catalogController.busy) art.refreshVideo()
        }
        function onDialogChanged() {
            if (!catalogController.dialogBusy) art.refreshVideo()
        }
    }
    Rectangle {
        anchors.fill: parent
        radius: 5
        color: art.paletteModel.canvas
        visible: !!art.file && !!art.file.art
        clip: true
        Image {
            anchors.fill: parent
            source: art.file && art.file.art ? Qt.resolvedUrl("assets/" + art.file.art + ".svg") : ""
            fillMode: Image.PreserveAspectCrop
        }
    }
    Image {
        id: realPreview
        objectName: "fileArtworkPreview"
        readonly property bool previewReady: status === Image.Ready
        anchors.fill: parent
        source: art.videoRef ? art.videoSource : (art.file && art.file.thumbnail ? art.file.thumbnail : "")
        asynchronous: true
        cache: false
        sourceSize.width: 320
        sourceSize.height: 320
        fillMode: Image.PreserveAspectFit
        visible: previewReady
    }
    Rectangle {
        visible: (!art.file || !art.file.art) && !realPreview.previewReady
        anchors.centerIn: parent
        width: Math.min(parent.width * .67, parent.height * .78)
        height: Math.min(parent.height * .85, width * 1.22)
        radius: 8
        color: art.file ? art.file.tone : art.paletteModel.raised
        IconGlyph {
            anchors.centerIn: parent
            anchors.verticalCenterOffset: -7
            width: parent.width * .48
            height: width
            glyph: art.file ? art.file.icon : "folder"
            paletteModel: art.paletteModel
        }
        Label {
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 5
            anchors.horizontalCenter: parent.horizontalCenter
            text: art.file ? art.file.kind : "—"
            color: "white"
            font.pixelSize: 10
            font.bold: true
        }
    }
}
