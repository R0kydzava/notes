import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QTextEdit, QListWidget, QPushButton, QLabel,
                             QLineEdit, QListWidgetItem, QFrame)
from PyQt5.QtGui import QFont, QColor
import json
import os


app = QApplication(sys.argv)

main_win = QWidget()
main_win.setWindowTitle('Заметки')
main_win.setGeometry(100, 100, 1000, 650)
main_win.setStyleSheet("background-color: #e8e8e8;")

# --- Главный горизонтальный layout ---
main_layout = QHBoxLayout(main_win)
main_layout.setContentsMargins(15, 15, 15, 15)
main_layout.setSpacing(10)

# ================= ЛЕВАЯ ПАНЕЛЬ (РЕДАКТОР) =================
left_panel = QFrame()
left_panel.setStyleSheet(
    "background-color: white; border: 1px solid #ccc; border-radius: 3px;"
)
left_layout = QVBoxLayout(left_panel)
left_layout.setContentsMargins(15, 15, 15, 15)

header_label = QLabel("Это самое лучшее приложение для заметок в мире!")
header_label.setFont(QFont("Segoe UI", 11))
header_label.setStyleSheet("border: none; color: #333;")
left_layout.addWidget(header_label)

note_editor = QTextEdit()
note_editor.setStyleSheet("border: none; font-size: 14px; color: #333;")
note_editor.setPlaceholderText("Введите текст заметки здесь...")
left_layout.addWidget(note_editor)

main_layout.addWidget(left_panel, stretch=2)

# ================= ПРАВАЯ ПАНЕЛЬ (САЙДБАР) =================
right_panel = QWidget()
right_layout = QVBoxLayout(right_panel)
right_layout.setContentsMargins(0, 0, 0, 0)
right_layout.setSpacing(10)

# --- Блок: Список заметок ---
right_layout.addWidget(QLabel("Список заметок"))

notes_list = QListWidget()
notes_list.setStyleSheet("""
    QListWidget {
        background-color: white;
        border: 1px solid #ccc;
        border-radius: 3px;
        padding: 2px;
    }
    QListWidget::item:selected {
        background-color: #d46a9e;
        color: white;
    }
""")
notes_list.setFixedHeight(100)

welcome_item = QListWidgetItem("Добро пожаловать!")
welcome_item.setForeground(QColor("white"))
welcome_item.setBackground(QColor("#d46a9e"))
welcome_font = welcome_item.font()
welcome_font.setBold(True)
welcome_item.setFont(welcome_font)
notes_list.addItem(welcome_item)

right_layout.addWidget(notes_list)

# Кнопки под списком заметок
btn_layout_1 = QHBoxLayout()
btn_create = QPushButton("Создать заметку")
btn_delete = QPushButton("Удалить заметку")
btn_layout_1.addWidget(btn_create)
btn_layout_1.addWidget(btn_delete)
right_layout.addLayout(btn_layout_1)

btn_save = QPushButton("Сохранить заметку")
right_layout.addWidget(btn_save)

# --- Блок: Список тегов ---
right_layout.addWidget(QLabel("Список тегов"))

tags_list = QListWidget()
tags_list.setStyleSheet("""
    QListWidget {
        background-color: white;
        border: 1px solid #ccc;
        border-radius: 3px;
        padding: 2px;
    }
""")
tags_list.setFixedHeight(80)
tags_list.addItems(["добро", "инструкция"])
right_layout.addWidget(tags_list)

# Растяжка для прижатия нижних элементов
right_layout.addStretch()

# --- Блок: Ввод тега и кнопки ---
right_layout.addWidget(QLabel("Введите тег..."))
tag_input = QLineEdit()
tag_input.setPlaceholderText("Введите тег...")
right_layout.addWidget(tag_input)

btn_layout_2 = QHBoxLayout()
btn_add_tag = QPushButton("Добавить к заметке")
btn_remove_tag = QPushButton("Открепить от заметки")
btn_layout_2.addWidget(btn_add_tag)
btn_layout_2.addWidget(btn_remove_tag)
right_layout.addLayout(btn_layout_2)

# Разделитель
line = QFrame()
line.setFrameShape(QFrame.HLine)
line.setStyleSheet("color: #ccc;")
right_layout.addWidget(line)

btn_search = QPushButton("Искать заметки по тегу")
right_layout.addWidget(btn_search)

main_layout.addWidget(right_panel, stretch=1)

# ================= ОБЩИЙ СТИЛЬ ДЛЯ ВСЕХ КНОПОК =================
button_style = """
    QPushButton {
        background-color: #f0f0f0;
        border: 1px solid #ccc;
        border-radius: 3px;
        padding: 5px 10px;
        font-size: 12px;
        color: #333;
        min-height: 22px;
    }
    QPushButton:hover {
        background-color: #e0e0e0;
    }
    QPushButton:pressed {
        background-color: #d0d0d0;
    }
"""
for btn in main_win.findChildren(QPushButton):
    btn.setStyleSheet(button_style)

# --- Показываем окно и запускаем цикл ---
main_win.show()
sys.exit(app.exec_())