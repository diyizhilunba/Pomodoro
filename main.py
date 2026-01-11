from PyQt6.QtWidgets import QApplication, QVBoxLayout, QWidget, QLabel, QPushButton, QMainWindow
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import Qt
import sys

from model import PomodoroModel

class Pomodoro(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Pomodoro")
        self.resize(300, 400)
        
        self.model = PomodoroModel()

        # "Central Widget" Setup
        # QMainWindow cannot have a layout directly. 
        # We must create a generic QWidget to act as a container.
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # Now we apply the layout to the CENTRAL WIDGET, not the Window
        self.layout = QVBoxLayout()
        self.central_widget.setLayout(self.layout)

        # --- 3. UI Elements (The View) ---
        # Timer
        self.timer_label = QLabel("25:00")
        self.timer_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        # Increase font size so it's readable
        font = self.timer_label.font()
        font.setPointSize(30)
        self.timer_label.setFont(font)
        self.layout.addWidget(self.timer_label)
        
        # Current Mode
        self.status_label = QLabel("Work")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        font = self.status_label.font()
        font.setPointSize(15)
        self.status_label.setFont(font)
        self.layout.addWidget(self.status_label)
        
        # Buttons
        self.start_button = QPushButton("Start")
        self.layout.addWidget(self.start_button)

        self.reset_button = QPushButton("Reset")
        self.layout.addWidget(self.reset_button)
        
        # Button logic
        # A. View -> Model (User clicks button -> Model does work)
        self.start_button.clicked.connect(self.model.start)
        self.reset_button.clicked.connect(self.model.reset)

        # B. Model -> View (Model updates data -> View updates display)
        # When model says "time_updated", put that text on timer_label
        self.model.time_updated.connect(self.timer_label.setText)
        
        # When model says "mode_changed", update the status label
        self.model.mode_changed.connect(self.status_label.setText)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Pomodoro()
    window.show()
    sys.exit(app.exec())
