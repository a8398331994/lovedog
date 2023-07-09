from PyQt5 import QtGui, QtWidgets
from PyQt5 import QtCore
from lovedog.layout.consumption_edit_window import Ui_Dialog
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.model.pet_info import PetInfo
from typing import Tuple, Iterable

import enum


class EditAction(enum.Enum):
    CREATE_CONSUMPTION_INFO = 0
    MODIFY_CONSUMPTION_INFO = 1


class ConsumptionEditWindowController(QtWidgets.QDialog, Ui_Dialog):
    FIT_WINDOW_WIDTH_RATIO = 0.6
    FIT_WINDOW_HEIGHT_RATIO = 0.2

    CONFIRM = "confirm"
    CANCEL = "cancel"

    def __init__(
        self,
        action: EditAction,
        screen_width: int,
        screen_height: int,
        costumer_info: CustomerInfo,
        consumption_info: ConsumptionInfo = None,
        update_consumption_info_func=None,
        parent=None,
    ):
        """_summary_

        Args:
            update_consumption_info_func (_type_, optional): _description_. Defaults to None.
            consumption_info (ConsumptionInfo, optional): _description_. Defaults to None.
            parent (_type_, optional): _description_. Defaults to None.
        """
        super(ConsumptionEditWindowController, self).__init__(parent)
        self.setupUi(self)

        self._screen_width = screen_width
        self._screen_height = screen_height

        self.resize(
            self._screen_width * self.FIT_WINDOW_WIDTH_RATIO,
            self._screen_height * self.FIT_WINDOW_HEIGHT_RATIO,
        )

        self._action = action
        self._close_event = "cancel"

        self._customer_info = costumer_info
        self._consumption_info = None
        self.set_consumption_info(consumption_info)

        self.dateTimeEdit_consumption_time.setDisplayFormat("yyyy/MM/dd hh:mm")

        if action == EditAction.CREATE_CONSUMPTION_INFO:
            self.setWindowTitle("新增消費紀錄")
        elif action == EditAction.MODIFY_CONSUMPTION_INFO:
            self.setWindowTitle("修改消費紀錄")

        self.pushButton_confirm.clicked.connect(lambda: self.close_dialog(self.CONFIRM))
        self.pushButton_cancel.clicked.connect(lambda: self.close_dialog(self.CANCEL))

    def get_consumption_info(self) -> Tuple[bool, ConsumptionInfo]:
        """_summary_

        Returns:
            Tuple[bool, ConsumptionInfo]: _description_
        """
        consumption_price = self.spinBox_consumption_price.value()
        consumption_date = self.dateTimeEdit_consumption_time.dateTime().toPyDateTime()
        description = self.textEdit_consumption_description.toPlainText()
        data_valid = True
        consumption_info = self._consumption_info
        if consumption_info is None:
            consumption_info = ConsumptionInfo()

        try:
            consumption_info.customer_id = self._customer_info.uuid
            consumption_info.consumption = consumption_price
            consumption_info.consumption_date = consumption_date
            consumption_info.description = description
        except Exception as e:
            data_valid = False

        return data_valid, consumption_info

    def set_consumption_info(self, consumption_info: ConsumptionInfo):
        """_summary_

        Args:
            consumption_info (ConsumptionInfo): _description_
        """
        self.dateTimeEdit_consumption_time.setDateTime(
            QtCore.QDateTime.currentDateTime()
        )

        if consumption_info is None:
            return

        self._consumption_info = consumption_info
        self.spinBox_consumption_price.setValue(self._consumption_info.consumption)
        datetime = self._consumption_info.consumption_date
        qdatetime = QtCore.QDateTime(
            datetime.year,
            datetime.month,
            datetime.day,
            datetime.hour,
            datetime.minute,
            datetime.second,
        )

        self.dateTimeEdit_consumption_time.setDateTime(qdatetime)
        self.textEdit_consumption_description.setPlainText(
            self._consumption_info.description
        )

    def close_dialog(self, event):
        """_summary_

        Args:
            event (_type_): _description_
        """
        self._close_event = event
        self.close()

    def closeEvent(self, event) -> None:
        """_summary_

        Args:
            a0 (QCloseEvent): _description_
        """
        if self._close_event == self.CONFIRM:
            if self._action == EditAction.MODIFY_CONSUMPTION_INFO:
                reply = QtWidgets.QMessageBox.question(
                    self,
                    "注意",
                    "確定修改此消費資訊?",
                    QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
                    QtWidgets.QMessageBox.No,
                )

                if reply == QtWidgets.QMessageBox.Yes:
                    event.accept()
                else:
                    self._close_event = self.CANCEL
                    event.ignore()

    @property
    def close_event(self) -> str:
        return self._close_event
