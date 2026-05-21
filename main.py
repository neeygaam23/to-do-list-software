import sys
from PyQt6.QtWidgets import QApplication
from overlay_window import OverlayWindow
from tray_icon import TrayIcon
import task_db

class TodoApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        
        # Initialize database FIRST
        task_db.init_db()
        
        self.window = OverlayWindow()
        self.tray = TrayIcon(self.window)
        self.window.parent_app = self
        
        self.window.show()
    
    def hide_window(self):
        self.window.hide()
    
    def run(self):
        sys.exit(self.app.exec())

if __name__ == "__main__":
    app = TodoApp()
    app.run()