## this is my practice of QT


## IMPORTS ##
import sys
from PySide6.QtWidgets import (QApplication, 
                               QWidget, 
                               QVBoxLayout, 
                               QLineEdit, 
                               QPushButton,
                               QLabel)
from PySide6.QtCore import Signal , QObject , QEvent , Qt

class qtWindow(QWidget):
    def __init__( self ) -> None:
        # Initialize Qobject which is the QT framework
        super().__init__()
        self.create_ui()

    def create_ui( self ):
        ## Create the window
        self.setWindowTitle("Practice QT title")
        self.resize( 200 , 350 )

        ## Create the box and items
        self.layout = QVBoxLayout()
        self.name_enter_label = QLabel("Enter your name in")
        self.input_field = QLineEdit()
        self.number_enter_label = QLabel("Enter your number in")
        self.number_field = QLineEdit()
        self.submit_button = QPushButton("Push Here!")
        self.submit_button.clicked.connect(self.push_here_button)

        ## Add widgets to layout
        self.layout.addWidget(self.name_enter_label)
        self.layout.addWidget(self.input_field)
        self.layout.addWidget(self.number_enter_label)
        self.layout.addWidget(self.number_field)
        self.layout.addWidget(self.submit_button)
        self.setLayout(self.layout)
    
    def push_here_button( self ):
        self.new_label = QLabel(self.input_field.text())
        self.second_label = QLabel(self.number_field.text())
        self.layout.addWidget(self.new_label)
        self.layout.addWidget(self.second_label)


class InputDetector( QObject ):
    ## create the scanner
    scanner = Signal(str)
    def __init__( self  , window ) -> None:
        # Initialize Qobject which is the QT framework
        super().__init__()
        self.window = window
    def eventFilter(self, watched, event):
        ## watched is where the 
        ## check what the event was
        if (watched == self.window.input_field or 
            watched == self.window.number_field):
            if event.type() == QEvent.KeyPress:
                if event.key() in (Qt.Key_Return, Qt.Key_Enter):
                    text = watched.text()
                    self.scanner.emit(text)
                    watched.clear()
                    return True
        return super().eventFilter( watched , event )

if __name__ == "__main__":
    app = QApplication()
    window = qtWindow()
    input_detector = InputDetector( window )
    app.installEventFilter(input_detector)
    input_detector.scanner.connect(window.push_here_button)
    window.show()
    # Start the event loop and exit cleanly
    sys.exit(app.exec())
    