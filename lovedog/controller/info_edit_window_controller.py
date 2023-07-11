from PyQt5 import QtGui, QtWidgets
from PyQt5 import QtCore
from lovedog.layout.info_edit_window import Ui_Dialog
from lovedog.controller.pet_edit_window_controller import (
    PetEditWindowController,
    EditAction as PetEditAction,
)
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.model.pet_info import PetInfo
from lovedog.utils.enumeration import DatabaseAction, change_enum_to_chinese_label
from datetime import datetime
from typing import Tuple, Iterable

import enum


class EditAction(enum.Enum):
    CREATE_NEW_CUSTOMER = 0
    MODIFY_CUSTOMER_INFO = 1


class InfoEditWindowController(QtWidgets.QDialog, Ui_Dialog):
    FIT_WINDOW_WIDTH_RATIO = 0.6
    FIT_WINDOW_HEIGHT_RATIO = 0.8
    CANCEL = "cancel"
    CONFIRM = "confirm"

    def __init__(
        self,
        action: EditAction,
        screen_width: int,
        screen_height: int,
        update_customer_info_func=None,
        update_pet_info_func=None,
        update_consumption_info_func=None,
        customer_info: CustomerInfo = None,
        pet_info_list: Iterable[PetInfo] = None,
        consumption_info: ConsumptionInfo = None,
        parent=None,
    ):
        """_summary_"""
        super(InfoEditWindowController, self).__init__(parent)
        self.setupUi(self)

        self._screen_width = screen_width
        self._screen_height = screen_height

        self.resize(
            self._screen_width * self.FIT_WINDOW_WIDTH_RATIO,
            self._screen_height * self.FIT_WINDOW_HEIGHT_RATIO,
        )

        self._action = action
        self._customer_info = None
        self._pet_info_list = []
        self._consumption_info = None

        self._update_customer_info_func = (
            update_customer_info_func if callable(update_customer_info_func) else None
        )
        self._update_pet_info_func = (
            update_pet_info_func if callable(update_pet_info_func) else None
        )
        self._update_consumption_info_func = (
            update_consumption_info_func
            if callable(update_consumption_info_func)
            else None
        )

        self.set_customer_info(customer_info)
        self.set_pet_info_list(pet_info_list)

        self._init_table_widget()

        if action == EditAction.CREATE_NEW_CUSTOMER:
            self.setWindowTitle("新增客戶資料")
            self.pushButton_confirm_customer_info.clicked.connect(
                self.create_customer_info_event
            )
            self.groupBox_pet_info.setEnabled(False)
            self.lineEdit_create_time.setText(
                datetime.now().strftime(CustomerInfo.DATETIME_FORMAT)
            )
        elif action == EditAction.MODIFY_CUSTOMER_INFO:
            self.setWindowTitle("修改客戶資料")
            self.pushButton_confirm_customer_info.setText("修改")
            self.pushButton_confirm_customer_info.clicked.connect(
                self.modify_customer_info_event
            )

        self.pushButton_create_pet_info.clicked.connect(
            lambda: self._pet_info_record_event(PetEditAction.CREATE_PET_INFO)
        )
        self.pushButton_modify_pet_info.clicked.connect(
            lambda: self._pet_info_record_event(PetEditAction.MODIFY_PET_INFO)
        )
        self.pushButton_delete_pet_info.clicked.connect(self._delete_pet_info)

        self.pushButton_modify_pet_info.setEnabled(False)
        self.pushButton_delete_pet_info.setEnabled(False)

    def create_customer_info_event(self):
        """_summary_"""
        valid, customer_info = self.get_customer_info()
        if valid:
            reply = QtWidgets.QMessageBox.question(
                self,
                "注意",
                "確定新增此客戶資訊?",
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
                QtWidgets.QMessageBox.No,
            )
            if reply == QtWidgets.QMessageBox.Yes:
                self.set_customer_info(customer_info)
                self.groupBox_pet_info.setEnabled(True)
                self.pushButton_confirm_customer_info.disconnect()
                self.pushButton_confirm_customer_info.setText("修改")
                self.pushButton_confirm_customer_info.clicked.connect(
                    self.modify_customer_info_event
                )
                if self._update_customer_info_func is not None:
                    self._update_customer_info_func(
                        action=DatabaseAction.CREATE, info=customer_info
                    )
                    QtWidgets.QMessageBox.warning(self, "Warning", "新增成功")
            else:
                return
        else:
            QtWidgets.QMessageBox.warning(self, "Warning", "資料有不合法")

    def modify_customer_info_event(self):
        """_summary_"""
        valid, customer_info = self.get_customer_info()
        if valid:
            reply = QtWidgets.QMessageBox.question(
                self,
                "注意",
                "確定修改此客戶資訊?",
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
                QtWidgets.QMessageBox.No,
            )

            if reply == QtWidgets.QMessageBox.Yes:
                self.set_customer_info(customer_info)
                if self._update_customer_info_func is not None:
                    self._update_customer_info_func(
                        action=DatabaseAction.UPDATE, info=customer_info
                    )
            else:
                return

    def closeEvent(self, event):
        """_summary_

        Args:
            event (_type_): _description_
        """

    def set_customer_info(self, customer_info: CustomerInfo):
        """_summary_

        Args:
            customer_info (CustomerInfo): _description_
        """
        if customer_info is None:
            return

        self._customer_info = customer_info
        self.lineEdit_phone.setText(customer_info.phone)
        self.lineEdit_customer_name.setText(customer_info.customer_name)
        self.comboBox_customer_gender.setCurrentIndex(
            customer_info.customer_gender.value
        )
        self.lineEdit_address.setText(customer_info.address)
        self.lineEdit_create_time.setText(
            customer_info.create_time.strftime(CustomerInfo.DATETIME_FORMAT)
        )

    def set_pet_info_list(self, pet_info_list: Iterable[PetInfo]):
        """_summary_

        Args:
            pet_info_list (Iterable[PetInfo]): _description_
        """
        if pet_info_list is None:
            return

        self._pet_info_list = pet_info_list
        self._render_pet_info()

    def get_customer_info(self) -> Tuple[bool, CustomerInfo]:
        """_summary_

        Returns:
            Tuple[bool, CustomerInfo]: _description_
        """
        phone = self.lineEdit_phone.text()
        customer_name = self.lineEdit_customer_name.text()
        customer_gender = self.comboBox_customer_gender.currentIndex()
        address = self.lineEdit_address.text()
        create_time = self.lineEdit_create_time.text()

        data_valid = True
        customer_info = self._customer_info
        if customer_info is None:
            customer_info = CustomerInfo()

        try:
            customer_info.phone = phone
            customer_info.customer_name = customer_name
            customer_info.customer_gender = customer_gender
            customer_info.address = address
            customer_info.create_time = create_time
        except Exception as e:
            data_valid = False

        return data_valid, customer_info

    def _pet_info_record_event(self, action: DatabaseAction):
        """_summary_"""

        pet_info = None
        row = -1

        if action == PetEditAction.MODIFY_PET_INFO:
            row = self.tableWidget_pet_info.currentRow()
            pet_info = self._pet_info_list[row]

        pet_info_edit = PetEditWindowController(
            action,
            self._screen_width,
            self._screen_height,
            self._customer_info,
            pet_info,
        )
        pet_info_edit.exec()
        if pet_info_edit.close_event == pet_info_edit.CANCEL:
            return

        valid, info = pet_info_edit.get_pet_info()
        if valid:
            if self._pet_info_list is None:
                self._pet_info_list = list()
            if action == PetEditAction.CREATE_PET_INFO:
                self._pet_info_list.append(info)
                self._update_pet_info_func(action=DatabaseAction.CREATE, info=info)
            elif action == PetEditAction.MODIFY_PET_INFO:
                self._pet_info_list[row] = info
                self._update_pet_info_func(action=DatabaseAction.UPDATE, info=info)
            self._render_pet_info()
        else:
            QtWidgets.QMessageBox.warning(self, "Warning", "資料有不合法")

    def _delete_pet_info(self):
        """_summary_"""
        try:
            row = self.tableWidget_pet_info.currentRow()
            _ = self._pet_info_list[row]
        except IndexError:
            QtWidgets.QMessageBox.warning(self, "Warning", "請重新選擇資料")

        reply = QtWidgets.QMessageBox.question(
            self,
            "注意",
            "確定刪除此寵物資訊?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No,
        )

        if reply == QtWidgets.QMessageBox.Yes:
            info = self._pet_info_list.pop(row)
            self._update_pet_info_func(action=DatabaseAction.DELETE, info=info)
            self._render_pet_info()

    def _init_table_widget(self):
        """_summary_"""
        self.tableWidget_pet_info.setSelectionMode(
            QtWidgets.QTableWidget.SingleSelection
        )
        self.tableWidget_pet_info.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)
        self.tableWidget_pet_info.cellClicked.connect(self._get_clicked_cell_event)

    def _get_clicked_cell_event(self, row, col):
        """_summary_

        Args:
            row (_type_): _description_
            col (_type_): _description_
        """
        if self._pet_info_list is not None:
            try:
                self._pet_info_list[row]
                self.pushButton_modify_pet_info.setEnabled(True)
                self.pushButton_delete_pet_info.setEnabled(True)
            except IndexError:
                self.pushButton_modify_pet_info.setEnabled(False)
                self.pushButton_delete_pet_info.setEnabled(False)
        else:
            self.pushButton_modify_pet_info.setEnabled(False)
            self.pushButton_delete_pet_info.setEnabled(False)

    def _render_pet_info(self):
        """_summary_"""

        # Clear table widget
        self.tableWidget_pet_info.setRowCount(0)
        self.tableWidget_pet_info.setColumnCount(7)

        horizontal_header = ["寵物姓名", "品種", "性別", "年齡", "結紮", "類型", "備註"]
        self.tableWidget_pet_info.setHorizontalHeaderLabels(horizontal_header)

        header = self.tableWidget_pet_info.horizontalHeader()
        header.setSectionResizeMode(6, QtWidgets.QHeaderView.Stretch)

        if self._pet_info_list is None:
            return

        consumption_info_cnt = len(self._pet_info_list)
        self.tableWidget_pet_info.setRowCount(consumption_info_cnt)

        for row, info in enumerate(self._pet_info_list):
            pet_name_item = QtWidgets.QTableWidgetItem(info.name)
            pet_breed_item = QtWidgets.QTableWidgetItem(info.breed)
            pet_gender_item = QtWidgets.QTableWidgetItem(
                change_enum_to_chinese_label(info.gender)
            )
            pet_age_item = QtWidgets.QTableWidgetItem(str(info.age))
            pet_fixed_item = QtWidgets.QTableWidgetItem(
                change_enum_to_chinese_label(info.fixed)
            )
            pet_type_item = QtWidgets.QTableWidgetItem(
                change_enum_to_chinese_label(info.type)
            )
            pet_desc_item = QtWidgets.QTableWidgetItem(info.description)

            self.tableWidget_pet_info.setItem(row, 0, pet_name_item)
            self.tableWidget_pet_info.setItem(row, 1, pet_breed_item)
            self.tableWidget_pet_info.setItem(row, 2, pet_gender_item)
            self.tableWidget_pet_info.setItem(row, 3, pet_age_item)
            self.tableWidget_pet_info.setItem(row, 4, pet_fixed_item)
            self.tableWidget_pet_info.setItem(row, 5, pet_type_item)
            self.tableWidget_pet_info.setItem(row, 6, pet_desc_item)
