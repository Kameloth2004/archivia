import QtQuick

Rectangle {
    id: backdrop
    required property QtObject paletteModel
    gradient: Gradient {
        orientation: Gradient.Horizontal
        GradientStop { position: 0; color: backdrop.paletteModel.canvas }
        GradientStop { position: 1; color: backdrop.paletteModel.backdrop }
    }
    Repeater {
        model: backdrop.paletteModel.cyber ? 18 : 0
        delegate: Rectangle {
            required property int index
            x: index * backdrop.width / 18
            y: 0; width: 1; height: backdrop.height
            color: backdrop.paletteModel.accent; opacity: .055
        }
    }
    Rectangle {
        visible: backdrop.paletteModel.light
        width: backdrop.width * .42; height: width; radius: width / 2
        anchors.right: parent.right; anchors.top: parent.top
        color: "#e9f8ff"; opacity: .46
    }
}
