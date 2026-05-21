from PyQt6.QtWidgets import QSystemTrayIcon, QMenu
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtCore import QObject, pyqtSignal

class TrayIcon(QSystemTrayIcon):
    def __init__(self, parent_window):
        super().__init__()
        self.parent_window = parent_window
        self.setIcon(QIcon.fromTheme("dialog-information"))  # fallback, we'll set a real icon later
        # For Windows, use a default icon; you can replace with an .ico file later
        self.setToolTip("Todo Overlay")
        
        menu = QMenu()
        restore_action = QAction("Show Overlay")
        restore_action.triggered.connect(self.show_window)
        menu.addAction(restore_action)
        
        quit_action = QAction("Exit")
        quit_action.triggered.connect(self.quit_app)
        menu.addAction(quit_action)
        
        self.setContextMenu(menu)
        self.activated.connect(self.on_tray_click)
        self.show()
    
    def show_window(self):
        self.parent_window.show_normal()
    
    def on_tray_click(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:  # left click
            self.show_window()
    
    def quit_app(self):
        # Close everything
        self.parent_window.close()
        # Force exit
        import sys
        sys.exit(0)