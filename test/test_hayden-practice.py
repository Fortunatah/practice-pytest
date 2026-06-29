import pytest
from unittest.mock import Mock
from PySide6.QtWidgets import QApplication  # Added this import
from PySide6.QtGui import QKeyEvent
from PySide6.QtCore import QEvent, Qt
from hypothesis import given, strategies as st
from basic_qt.hayden_practice import InputDetector, qtWindow

@given(text_input=st.text())
def test_InputDetector(text_input):
    # 1. CRITICAL: Ensure a QApplication exists in this process before making any widgets
    app = QApplication.instance() or QApplication([])

    # 2. Setup the UI environment for this iteration
    window = qtWindow()
    detector = InputDetector(window)

    ## Inject the randomized hypothesis text in the field
    window.input_field.setText(text_input)

    # Create a mock listener to track the scanner signal
    mock_slot = Mock()
    detector.scanner.connect(mock_slot)

    fake_enter_event = QKeyEvent(
        QEvent.Type.KeyPress,
        Qt.Key_Return,
        Qt.KeyboardModifier.NoModifier
    )

    # Route the event straight through the filter manually
    result = detector.eventFilter(
        window.input_field, 
        fake_enter_event
    )

    ## Assertions
    try:
        assert result is True
        ## Proves the raw text was safely broadcasted
        mock_slot.assert_called_once_with(text_input)
        ## Proves the text field is cleared
        assert window.input_field.text() == ""
    finally:
        # Prevent memory leaks across Hypothesis iterations
        window.setParent(None)
        window.close()