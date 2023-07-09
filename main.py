from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, QFrame
from lovedog.controller.main_window_controller import MainWindowController
from lovedog.setting import Setting
import sys
import logging

if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)

    app = QApplication(sys.argv)
    screen = app.primaryScreen()
    rect = screen.availableGeometry()
    print("Available: %d x %d" % (rect.width(), rect.height()))

    setting = Setting()
    mainWindow = MainWindowController(rect.width(), rect.height(), setting)
    mainWindow.show()

    sys.exit(app.exec_())
