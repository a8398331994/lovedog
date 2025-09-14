from PyQt5 import QtGui, QtWidgets
from PyQt5 import QtCore
from lovedog.layout.pet_edit_window import Ui_Dialog
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.pet_info import PetInfo
from typing import Tuple, Iterable
import datetime
import enum
import logging


class EditAction(enum.Enum):
    CREATE_PET_INFO = 0
    MODIFY_PET_INFO = 1


class PetEditWindowController(QtWidgets.QDialog, Ui_Dialog):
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
        pet_info: PetInfo = None,
        parent=None,
    ):
        """_summary_

        Args:
            action (EditAction): _description_
            costumer_info (CustomerInfo): _description_
            pet_info (PetInfo, optional): _description_. Defaults to None.
            parent (_type_, optional): _description_. Defaults to None.
        """
        super(PetEditWindowController, self).__init__(parent)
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
        self._pet_info = None
        self.set_pet_info(pet_info)

        if action == EditAction.CREATE_PET_INFO:
            self.setWindowTitle("新增寵物資訊")
        elif action == EditAction.MODIFY_PET_INFO:
            self.setWindowTitle("修改寵物資訊")

        self.pushButton_confirm.clicked.connect(lambda: self.close_dialog(self.CONFIRM))
        self.pushButton_cancel.clicked.connect(lambda: self.close_dialog(self.CANCEL))

    def set_pet_info(self, pet_info: PetInfo):
        """_summary_

        Args:
            pet_info (PetInfo): _description_
        """
        if pet_info is None:
            return

        self._pet_info = pet_info
        self.lineEdit_pet_name.setText(pet_info.name)
        self.lineEdit_pet_breed.setText(pet_info.breed)
        self.comboBox_pet_gender.setCurrentIndex(pet_info.gender.value)
        if pet_info.birthday:
            birthday_datetime = datetime.datetime.fromtimestamp(pet_info.birthday)
        else:
            birthday_datetime = datetime.datetime.fromtimestamp(pet_info.timestamp)
        self.dateEdit_birthday.setDate(QtCore.QDate(birthday_datetime.year, birthday_datetime.month, birthday_datetime.day))
        self.comboBox_pet_fixed.setCurrentIndex(pet_info.fixed.value)
        self.comboBox_pet_type.setCurrentIndex(pet_info.type.value)
        self.lineEdit_pet_description.setText(pet_info.description)

    def get_pet_info(self):
        """_summary_"""

        pet_name = self.lineEdit_pet_name.text()
        pet_breed = self.lineEdit_pet_breed.text()
        pet_gender = self.comboBox_pet_gender.currentIndex()
        pet_fixed = self.comboBox_pet_fixed.currentIndex()
        pet_type = self.comboBox_pet_type.currentIndex()
        pet_description = self.lineEdit_pet_description.text()
        birthday_qdate: QtCore.QDate = self.dateEdit_birthday.date()
        pet_birthday = birthday_qdate.toPyDate()

        data_valid = True
        pet_info = self._pet_info
        if pet_info is None:
            pet_info = PetInfo()

        try:
            pet_info.customer_id = self._customer_info.uuid
            pet_info.name = pet_name
            pet_info.breed = pet_breed
            pet_info.gender = pet_gender
            pet_info.fixed = pet_fixed
            pet_info.type = pet_type
            pet_info.description = pet_description
            pet_info.birthday = pet_birthday
        except Exception as e:
            logging.warning(e)
            data_valid = False

        return data_valid, pet_info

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
            if self._action == EditAction.MODIFY_PET_INFO:
                reply = QtWidgets.QMessageBox.question(
                    self,
                    "注意",
                    "確定修改此寵物資訊?",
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
