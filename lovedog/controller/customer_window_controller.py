from PyQt5 import QtWidgets
from PyQt5.QtGui import QImage, QPixmap
from lovedog.layout.customer_edit_window import Ui_Dialog
import enum


class EditAction(enum.Enum):
    CREATE_NEW_CUSTOMER = 0
    MODIFY_CUSTOMER_INFO = 1
    CREATE_CONSUME_INFO = 2
    MODIFY_CONSUME_INFO = 3


class CustomerEditWindowController(QtWidgets.QDialog, Ui_Dialog):
    def __init__(self, action: EditAction, parent=None):
        """_summary_"""
        super(CustomerEditWindowController, self).__init__(parent)
        self.setupUi(self)
        self._action = action

        if action == EditAction.CREATE_NEW_CUSTOMER:
            self.setWindowTitle("新增使用者")
            self.groupBox_consume_info.setEnabled(False)
        elif action == EditAction.MODIFY_CUSTOMER_INFO:
            self.setWindowTitle("修改使用者資訊")
            self.groupBox_consume_info.setEnabled(False)
        elif action == EditAction.CREATE_CONSUME_INFO:
            self.setWindowTitle("添加消費紀錄")
            self.groupBox_basic_info.setEnabled(False)
        elif action == EditAction.MODIFY_CONSUME_INFO:
            self.setWindowTitle("修改消費紀錄")
            self.groupBox_basic_info.setEnabled(False)
