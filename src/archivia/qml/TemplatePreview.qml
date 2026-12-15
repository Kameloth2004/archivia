import QtQuick

Item {
    id: preview
    required property var colors
    Rectangle {
        anchors.fill: parent; radius: preview.colors.radius
        color: preview.colors.canvas; border.color: preview.colors.border
        Rectangle { x: 7; y: 7; width: parent.width - 14; height: 15; radius: 3; color: preview.colors.panel
            Rectangle { x: 6; y: 5; width: parent.width * .28; height: 5; radius: 2; color: preview.colors.accent }
        }
        Rectangle { x: 7; y: 27; width: parent.width * .19; height: parent.height - 34; radius: 4; color: preview.colors.panel
            Repeater { model: 5; delegate: Rectangle { required property int index; x: 5; y: 6 + index * 10; width: parent.width - 10; height: 5; radius: 2; color: index === 1 ? preview.colors.accent : preview.colors.raised } }
        }
        Rectangle { x: parent.width * .24; y: 27; width: parent.width * .51; height: parent.height - 34; radius: 4; color: preview.colors.panel
            Grid { anchors.centerIn: parent; columns: 3; spacing: 5
                Repeater { model: 6; delegate: Rectangle { required property int index; width: preview.width * .12; height: preview.height * .18; radius: 3; color: index === 0 ? preview.colors.selected : preview.colors.raised; border.color: index === 0 ? preview.colors.accent : preview.colors.border } }
            }
        }
        Rectangle { x: parent.width * .78; y: 27; width: parent.width * .18; height: parent.height - 34; radius: 4; color: preview.colors.panel
            Rectangle { x: 4; y: 5; width: parent.width-8; height: parent.height * .4; radius: 3; color: preview.colors.secondary; opacity: .7 }
        }
    }
}
