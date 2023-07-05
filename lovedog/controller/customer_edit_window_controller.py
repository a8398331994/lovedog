from PyQt5 import QtGui, QtWidgets
from PyQt5.QtGui import QImage, QPixmap
from lovedog.layout.customer_edit_window import Ui_Dialog
import enum


class EditAction(enum.Enum):
    CREATE_NEW_CUSTOMER = 0
    MODIFY_CUSTOMER_INFO = 1
    CREATE_CONSUMPTION_INFO = 2
    MODIFY_CONSUMPTION_INFO = 3


class CustomerEditWindowController(QtWidgets.QDialog, Ui_Dialog):
    CANCEL = "cancel"
    CONFIRM = "confirm"

    def __init__(self, action: EditAction, parent=None):
        """_summary_"""
        super(CustomerEditWindowController, self).__init__(parent)
        self.setupUi(self)
        self._action = action
        self._close_event = self.CANCEL
        self.dateTimeEdit_consumption_time.setDateTime(
            QtCore.QDateTime.currentDateTime()
        )
        self.dateTimeEdit_consumption_time.setDisplayFormat("yyyy/MM/dd hh:mm")

        if action == EditAction.CREATE_NEW_CUSTOMER:
            self.setWindowTitle("新增客戶資料")
            self.groupBox_consumption_info.setEnabled(False)
        elif action == EditAction.MODIFY_CUSTOMER_INFO:
            self.setWindowTitle("修改客戶資料")
            self.groupBox_consumption_info.setEnabled(False)
            self.groupBox_consumption_info.hide()
        elif action == EditAction.CREATE_CONSUMPTION_INFO:
            self.setWindowTitle("新增消費紀錄")
            self.groupBox_basic_info.setEnabled(False)
            self.groupBox_basic_info.hide()
        elif action == EditAction.MODIFY_CONSUMPTION_INFO:
            self.setWindowTitle("修改消費紀錄")
            self.groupBox_basic_info.setEnabled(False)
            self.groupBox_basic_info.hide()

        self.pushButton_cancel.clicked.connect(
            lambda: self._dialog_close_event(self.CANCEL)
        )
        self.pushButton_confirm.clicked.connect(
            lambda: self._dialog_close_event(self.CONFIRM)
        )

    def _dialog_close_event(self, event: str):
        """_summary_"""
        self._close_event = event
        self.close()
        self._close_event = self.CANCEL

    def closeEvent(self, event):
        """_summary_

        Args:
            event (_type_): _description_
        """
        if self._close_event == "cancel":
            if (
                self._action == EditAction.MODIFY_CONSUMPTION_INFO
                or self._action == EditAction.MODIFY_CUSTOMER_INFO
            ):
                reply = QtWidgets.QMessageBox.question(
                    self,
                    "注意",
                    "確定放棄修改?",
                    QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
                    QtWidgets.QMessageBox.No,
                )

                if reply == QtWidgets.QMessageBox.Yes:
                    event.accept()
                else:
                    event.ignore()
        else:
            if self._action == EditAction.CREATE_NEW_CUSTOMER:
                reply = QtWidgets.QMessageBox.question(
                    self,
                    "注意",
                    "確定新增此客戶資訊?",
                    QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
                    QtWidgets.QMessageBox.No,
                )

                if reply == QtWidgets.QMessageBox.Yes:
                    event.accept()
                else:
                    event.ignore()
            if (
                self._action == EditAction.MODIFY_CONSUME_INFO
                or self._action == EditAction.MODIFY_CUSTOMER_INFO
            ):
                reply = QtWidgets.QMessageBox.question(
                    self,
                    "注意",
                    "確定修改資料?",
                    QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
                    QtWidgets.QMessageBox.No,
                )

                if reply == QtWidgets.QMessageBox.Yes:
                    event.accept()
                else:
                    event.ignore()
