import sys
import random

from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton
)

from PySide6.QtGui import (
    QPixmap,
    QFont,
    QPainter,
    QPen
)

from PySide6.QtCore import (
    Qt,
    QPropertyAnimation,
    QRect,
    QTimer
)


app = QApplication(sys.argv)


# =========================================
# MAIN WINDOW
# =========================================

window = QWidget()

window.setWindowFlags(
    Qt.FramelessWindowHint |
    Qt.WindowStaysOnTopHint |
    Qt.Tool
)

window.setAttribute(
    Qt.WA_TranslucentBackground
)

window.resize(600, 300)


# =========================================
# SPIDER-MAN
# =========================================

spider = QLabel(window)

pixmap = QPixmap("spiderman.png")

if pixmap.isNull():
    print("ERROR: spiderman.png was not found.")
    sys.exit()

pixmap = pixmap.scaled(
    220,
    260,
    Qt.KeepAspectRatio,
    Qt.SmoothTransformation
)

spider.setPixmap(pixmap)
spider.adjustSize()

spider.move(430, -10)


# =========================================
# WEB MESSAGE BOX
# =========================================

class WebBox(QWidget):

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.Antialiasing
        )

        # White box
        painter.setBrush(Qt.white)

        painter.setPen(
            QPen(Qt.red, 2)
        )

        painter.drawRoundedRect(
            1,
            1,
            self.width() - 2,
            self.height() - 2,
            15,
            15
        )

        # =====================================
        # DIAGONAL SPIDER WEB 🕸️
        # =====================================

        web_pen = QPen(
            Qt.lightGray,
            1
        )

        painter.setPen(web_pen)

        painter.setBrush(Qt.NoBrush)

        # Main strands
        painter.drawLine(
            5, 5,
            170, 65
        )

        painter.drawLine(
            5, 20,
            145, 68
        )

        painter.drawLine(
            5, 35,
            105, 68
        )

        painter.drawLine(
            5, 50,
            65, 68
        )

        # Curved strands
        painter.drawArc(
            -10,
            5,
            100,
            70,
            285 * 16,
            55 * 16
        )

        painter.drawArc(
            15,
            5,
            100,
            70,
            285 * 16,
            55 * 16
        )

        painter.drawArc(
            40,
            15,
            100,
            55,
            285 * 16,
            55 * 16
        )

        painter.drawArc(
            70,
            25,
            100,
            45,
            285 * 16,
            55 * 16
        )


# =========================================
# MESSAGE BOX
# =========================================

message_box = WebBox(window)

message_box.setFixedSize(
    175,
    70
)


# =========================================
# MESSAGE
# =========================================

message = QLabel(
    "💧 DID YOU DRINK WATER?",
    message_box
)

message.setAlignment(
    Qt.AlignCenter
)

message.setFont(
    QFont(
        "Arial",
        8,
        QFont.Bold
    )
)

message.setStyleSheet("""
    QLabel {
        background: transparent;
        border: none;
        color: #222222;
    }
""")

message.setGeometry(
    3,
    8,
    169,
    25
)


# =========================================
# YES BUTTON
# =========================================

yes = QPushButton(
    "YES",
    message_box
)

yes.setStyleSheet("""
    QPushButton {
        background: transparent;
        color: #168de2;
        border: none;
        font-size: 8px;
        font-weight: bold;
    }

    QPushButton:hover {
        color: #006dcc;
    }
""")

yes.setGeometry(
    25,
    43,
    50,
    18
)


# =========================================
# NO BUTTON
# =========================================

no = QPushButton(
    "NO",
    message_box
)

no.setStyleSheet("""
    QPushButton {
        background: transparent;
        color: #e53935;
        border: none;
        font-size: 8px;
        font-weight: bold;
    }

    QPushButton:hover {
        color: #c62828;
    }
""")

no.setGeometry(
    100,
    43,
    50,
    18
)


# =========================================
# HIDE MESSAGE
# =========================================

message_box.hide()


# =========================================
# SCREEN POSITION
# =========================================

screen = app.primaryScreen().availableGeometry()

final_x = (
    screen.right()
    - window.width()
    - 25
)

final_y = (
    screen.top()
    + 10
)

start_y = (
    screen.top()
    - window.height()
)


window.setGeometry(
    final_x,
    start_y,
    window.width(),
    window.height()
)

window.show()


# =========================================
# ANIMATION
# =========================================

animation = QPropertyAnimation(
    window,
    b"geometry"
)

animation.setDuration(1100)


# =========================================
# SHOW MESSAGE
# =========================================

def show_message():

    message_box.move(
        250,
        200
    )

    message_box.show()


# =========================================
# DROP SPIDER-MAN
# =========================================

def drop_spiderman():

    message_box.hide()

    animation.stop()

    animation.setStartValue(
        QRect(
            final_x,
            start_y,
            window.width(),
            window.height()
        )
    )

    animation.setEndValue(
        QRect(
            final_x,
            final_y,
            window.width(),
            window.height()
        )
    )

    animation.finished.connect(
        show_message_after_drop
    )

    animation.start()


# =========================================
# SHOW MESSAGE AFTER DROP
# =========================================

def show_message_after_drop():

    try:
        animation.finished.disconnect(
            show_message_after_drop
        )
    except:
        pass

    QTimer.singleShot(
        700,
        show_message
    )


# =========================================
# SEND SPIDER-MAN UP
# =========================================

def send_spiderman_up():

    message_box.hide()

    animation.stop()

    animation.setStartValue(
        QRect(
            final_x,
            final_y,
            window.width(),
            window.height()
        )
    )

    animation.setEndValue(
        QRect(
            final_x,
            start_y,
            window.width(),
            window.height()
        )
    )

    animation.start()


# =========================================
# YES RESPONSE
# =========================================

def yes_clicked():

    compliments = [
        " That's my girl💙!",
        " Awesome! Keep it up!⭐",
        " Well done!✨",
        " Nice! Stay hydrated!💧",
        " Mission Completed,cutie!🕸️",
        " Good job remembering!💃🏻🕺🏻"
    ]

    message.setText(
        random.choice(compliments)
    )

    yes.hide()
    no.hide()

    QTimer.singleShot(
        3000,
        reset_after_response
    )


# =========================================
# NO RESPONSE
# =========================================

def no_clicked():

    reminders = [
        " A little ,Go grab some water!🥤",
        " Don't forget your water!💙",
        " Take a little water break!⏰",
        " Come on, drink some water!💧",
        " Hey Spidy girl,👀Your water is waiting!"
    ]

    message.setText(
        random.choice(reminders)
    )

    yes.hide()
    no.hide()

    QTimer.singleShot(
        3000,
        reset_after_response
    )


# =========================================
# RESET AFTER RESPONSE
# =========================================

def reset_after_response():

    message.setText(
        "💧 DID YOU DRINK WATER?"
    )

    yes.show()
    no.show()

    send_spiderman_up()


# =========================================
# BUTTON CONNECTIONS
# =========================================

yes.clicked.connect(
    yes_clicked
)

no.clicked.connect(
    no_clicked
)


# =========================================
# 30 MINUTE TIMER
# =========================================

timer = QTimer()

timer.timeout.connect(
    drop_spiderman
)

timer.start(
    30 * 60 * 1000
)


# =========================================
# FIRST DROP
# =========================================

drop_spiderman()


# =========================================
# START APPLICATION
# =========================================

sys.exit(
    app.exec()
)