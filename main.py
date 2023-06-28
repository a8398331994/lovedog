from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, QFrame
from lovedog.controller.main_window_controller import MainWindowController
import sys

if __name__ == "__main__":
    app = QApplication(sys.argv)
    screen = app.primaryScreen()
    rect = screen.availableGeometry()
    print("Available: %d x %d" % (rect.width(), rect.height()))
    mainWindow = MainWindowController(rect.width(), rect.height())
    mainWindow.show()

    sys.exit(app.exec_())
