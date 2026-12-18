"""Optionale Desktop-Demo. Start mit python desktop.py aus dem Projektordner."""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QFrame, QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QWidget,
)

from src.infraguard.main import SAMPLE, add_server, inventory, servers

STYLE = """
QWidget { font: 16px "Segoe UI"; color: #172f49; }
QWidget#app { background: #f0f5f8; }
QFrame#card { background: white; border: 1px solid #d5e0e7; border-radius: 14px; }
QLabel { background: transparent; }
QLabel#brand { font-size: 19px; font-weight: 700; }
QLabel#demo { font-size: 13px; font-weight: 600; color: #52657a; }
QLabel#title { font-size: 32px; font-weight: 700; }
QLabel#hint { font-size: 15px; color: #52657a; }
QLabel#field { font-size: 14px; font-weight: 600; color: #456078; }
QLabel#tag { color: #006d70; font-size: 13px; font-weight: 700; letter-spacing: 1px; }
QLabel#mark { color: white; background: #006d70; border-radius: 9px; font-weight: 700; }
QLabel#data { font: 16px "Consolas"; }
QLabel#message { color: #006d70; font-size: 15px; font-weight: 600; }
QLabel#status { background: #eef2f6; color: #496070; font-size: 13px;
                 border-radius: 10px; padding: 3px 10px; }
QLineEdit { background: #fafcfe; border: 1px solid #c3d3dd; border-radius: 7px;
            padding: 9px 11px; min-height: 23px; }
QLineEdit:focus { border: 2px solid #006d70; padding: 8px 10px; }
QPushButton { background: #006d70; color: white; font-weight: 600;
              border-radius: 7px; padding: 10px 20px; min-height: 23px; }
QPushButton:hover { background: #18395a; }
QPushButton#clear { color: #284661; background: #e9f1f6; }
QPushButton#clear:hover { background: #d3e2ec; }
"""


def label(text, style="hint"):
    item = QLabel(text)
    item.setTextFormat(Qt.TextFormat.PlainText)
    item.setObjectName(style)
    return item


class Demo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("InfraGuard AI")
        self.setObjectName("app")
        self.setStyleSheet(STYLE)
        self.setMinimumWidth(1010)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(38, 28, 38, 28)
        layout.setSpacing(12)
        top = QHBoxLayout()
        mark = label("IG", "mark")
        mark.setFixedSize(38, 38)
        mark.setAlignment(Qt.AlignmentFlag.AlignCenter)
        top.addWidget(mark)
        top.addSpacing(4)
        top.addWidget(label("InfraGuard AI", "brand"))
        top.addStretch()
        top.addWidget(label("LOKALE DEMO     /     SQLite", "demo"))
        layout.addLayout(top)
        layout.addSpacing(10)
        layout.addWidget(label("Serverinventar", "title"))
        layout.addWidget(label("Die Beispieldaten liegen nur für diese Sitzung im Arbeitsspeicher."))
        layout.addSpacing(8)
        self.db = inventory()
        for row in SAMPLE:
            add_server(self.db, *row)

        self.card = QFrame()
        self.card.setObjectName("card")
        self.grid = QGridLayout(self.card)
        self.grid.setContentsMargins(24, 21, 24, 23)
        self.grid.setHorizontalSpacing(28)
        self.grid.setVerticalSpacing(17)
        layout.addWidget(self.card)
        self.refresh()

        layout.addSpacing(10)
        layout.addWidget(label("SERVER HINZUFÜGEN", "tag"))
        form = QGridLayout()
        form.setSpacing(10)
        self.fields = []
        examples = ("app-demo-01", "192.0.2.30", "Debian 13")
        for col, title in enumerate(("Hostname", "IP-Adresse", "Betriebssystem")):
            form.addWidget(label(title, "field"), 0, col)
            field = QLineEdit()
            field.setAccessibleName(title)
            field.setPlaceholderText(examples[col])
            field.returnPressed.connect(self.submit)
            form.addWidget(field, 1, col)
            self.fields.append(field)
        self.submit_button = QPushButton("Eintragen")
        self.submit_button.clicked.connect(self.submit)
        form.addWidget(self.submit_button, 1, 3)
        layout.addLayout(form)
        self.message = label("Der Status bleibt unbekannt, bis eine Messung vorliegt.", "message")
        layout.addWidget(self.message)
        layout.addStretch()

    def refresh(self):
        while self.grid.count():
            self.grid.takeAt(0).widget().deleteLater()
        headings = ("ID", "Hostname", "IP-Adresse", "Betriebssystem", "Status")
        for col, title in enumerate(headings):
            self.grid.addWidget(label(title, "field"), 0, col)
        for row, record in enumerate(servers(self.db), 1):
            for col, value in enumerate(record):
                if col == 4:
                    item = label("Unbekannt" if value == "unknown" else value, "status")
                    self.grid.addWidget(item, row, col, Qt.AlignmentFlag.AlignLeft)
                else:
                    self.grid.addWidget(label(str(value), "data"), row, col)

    def submit(self):
        try:
            number = add_server(self.db, *(field.text() for field in self.fields))
        except ValueError as exc:
            self.message.setStyleSheet("color: #ac4219")
            self.message.setText(str(exc))
            return
        self.refresh()
        self.message.setStyleSheet("")
        self.message.setText(f"Eintrag {number} gespeichert. Das Inventar enthält jetzt {len(servers(self.db))} Server.")
        for field in self.fields:
            field.clear()
        self.fields[0].setFocus()

    def closeEvent(self, event):
        self.db.close()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Demo()
    window.show()
    sys.exit(app.exec())
