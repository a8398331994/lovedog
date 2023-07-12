from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, QFrame
from lovedog.controller.main_window_controller import MainWindowController
from lovedog.setting import Setting
import sys
import logging
import os

CONFIG_PATH = "config"
DATABASE_CONFIG_NAME = "database_config.json"

if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    if not os.path.exists(CONFIG_PATH):
        os.mkdir(CONFIG_PATH)

    setting = Setting()
    database_config_path = os.path.join(CONFIG_PATH, DATABASE_CONFIG_NAME)
    setting.config_path = database_config_path
    # if setting not existed, create default one
    if not os.path.exists(database_config_path):
        setting.dump()
    setting.load(database_config_path)

    app = QApplication(sys.argv)
    screen = app.primaryScreen()
    rect = screen.availableGeometry()
    print("Available: %d x %d" % (rect.width(), rect.height()))

    mainWindow = MainWindowController(rect.width(), rect.height(), setting)
    mainWindow.show()

    sys.exit(app.exec_())
