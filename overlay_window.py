import sys
from PyQt6.QtWidgets import (QWidget, QHBoxLayout, QPushButton, QLabel, 
                             QVBoxLayout, QScrollArea, QFrame, QInputDialog, QMessageBox)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QAction
import task_db

class OverlayWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint | 
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowOpacity(0.85)   # low opacity
        
        # Get screen size and position at top
        screen_geometry = self.screen().availableGeometry()
        self.setGeometry(0, 0, screen_geometry.width(), 60)
        
        self.init_ui()
        self.load_tasks()
        
        # Check if first launch of the day -> prompt
        self.check_first_launch_today()
    
    def init_ui(self):
        # Main layout
        layout = QHBoxLayout()
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(10)
        
        # Label "Today:"
        title = QLabel("📋 TODAY:")
        title.setStyleSheet("color: white; font-weight: bold; background: transparent;")
        title.setFont(QFont("Segoe UI", 10))
        layout.addWidget(title)
        
        # Scroll area for tasks (horizontal)
        self.task_container = QWidget()
        self.task_layout = QHBoxLayout(self.task_container)
        self.task_layout.setSpacing(8)
        self.task_layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        
        scroll = QScrollArea()
        scroll.setWidget(self.task_container)
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        layout.addWidget(scroll, 1)  # stretch
        
        # Add task button
        add_btn = QPushButton("+")
        add_btn.setFixedSize(30, 30)
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255,255,255,0.2);
                color: white;
                border-radius: 15px;
                font-size: 18px;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.4);
            }
        """)
        add_btn.clicked.connect(self.add_new_task)
        layout.addWidget(add_btn)
        
        # Minimize to tray button
        minimize_btn = QPushButton("_")
        minimize_btn.setFixedSize(30, 30)
        minimize_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255,255,255,0.2);
                color: white;
                border-radius: 15px;
                font-size: 18px;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.4);
            }
        """)
        minimize_btn.clicked.connect(self.hide_to_tray)
        layout.addWidget(minimize_btn)
        
        self.setLayout(layout)
        self.setStyleSheet("background-color: rgba(0,0,0,180); border-radius: 0px;")
    
    def load_tasks(self):
        # Clear existing task buttons
        for i in reversed(range(self.task_layout.count())): 
            widget = self.task_layout.itemAt(i).widget()
            if widget:
                widget.deleteLater()
        
        tasks = task_db.get_today_tasks()
        if not tasks:
            empty_label = QLabel("✔️ No tasks for today. Click + to add.")
            empty_label.setStyleSheet("color: #aaa; background: transparent;")
            self.task_layout.addWidget(empty_label)
        else:
            for tid, text, completed in tasks:
                btn = QPushButton(text)
                btn.setCheckable(True)
                btn.setChecked(completed == 1)
                btn.setFixedHeight(35)
                btn.setStyleSheet("""
                    QPushButton {
                        background-color: rgba(50,50,70,200);
                        color: white;
                        border-radius: 10px;
                        padding: 5px 12px;
                        font-size: 12px;
                    }
                    QPushButton:checked {
                        background-color: rgba(30,120,30,200);
                        text-decoration: line-through;
                    }
                    QPushButton:hover {
                        background-color: rgba(100,100,130,200);
                    }
                """)
                # Store task id in button property
                btn.setProperty("task_id", tid)
                btn.clicked.connect(lambda checked, b=btn: self.toggle_task(b))
                
                # Right-click to delete
                btn.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
                btn.customContextMenuRequested.connect(lambda pos, b=btn: self.delete_task(b))
                
                self.task_layout.addWidget(btn)
    
    def toggle_task(self, button):
        task_id = button.property("task_id")
        task_db.toggle_task(task_id)
        # reload to reflect checked state
        self.load_tasks()
    
    def delete_task(self, button):
        task_id = button.property("task_id")
        task_db.delete_task(task_id)
        self.load_tasks()
    
    def add_new_task(self):
        text, ok = QInputDialog.getText(self, "New Task", "Enter task description:")
        if ok and text.strip():
            task_db.add_task(text.strip())
            self.load_tasks()
    
    def check_first_launch_today(self):
        # Simple: if no tasks for today AND it's after 8am (or any time), ask
        tasks = task_db.get_today_tasks()
        if not tasks:
            reply = QMessageBox.question(self, "Morning check-in", 
                                         "No tasks for today. Would you like to add some now?",
                                         QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if reply == QMessageBox.StandardButton.Yes:
                self.add_new_task()
    
    def hide_to_tray(self):
        self.hide()
        # The tray icon will show a menu to restore
        # We'll communicate via main.py
        if hasattr(self, 'parent_app'):
            self.parent_app.hide_window()

    def show_normal(self):
        self.show()
        self.raise_()
        self.load_tasks()