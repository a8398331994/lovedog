from PyQt5 import QtWidgets
from lovedog.layout.consumption_detail_window import Ui_Dialog
from lovedog.controller.consumption_edit_window_controller import (
    ConsumptionEditWindowController,
    EditAction,
)
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.model.pet_info import PetInfo
from lovedog.utils.enumeration import DatabaseAction, change_enum_to_chinese_label
from typing import Tuple, Iterable


class ConsumptionDetailWindowController(QtWidgets.QDialog, Ui_Dialog):
    FIT_WINDOW_WIDTH_RATIO = 0.6
    FIT_WINDOW_HEIGHT_RATIO = 0.8

    def __init__(
        self,
        screen_width: int,
        screen_height: int,
        update_consumption_info_func=None,
        customer_info: CustomerInfo = None,
        pet_info_list: Iterable[PetInfo] = None,
        consumption_info_list: Iterable[ConsumptionInfo] = None,
        parent=None,
    ):
        """_summary_"""
        super(ConsumptionDetailWindowController, self).__init__(parent)
        self.setupUi(self)

        self._screen_width = screen_width
        self._screen_height = screen_height

        self.resize(
            self._screen_width * self.FIT_WINDOW_WIDTH_RATIO,
            self._screen_height * self.FIT_WINDOW_HEIGHT_RATIO,
        )

        self._customer_info = None
        self._pet_info_list = None
        self._consumption_info_list = None

        self._update_consumption_info_func = (
            update_consumption_info_func
            if callable(update_consumption_info_func)
            else None
        )

        self.set_customer_info(customer_info)
        self.set_pet_info_list(pet_info_list)
        self.set_consumption_info_list(consumption_info_list)

        self.setWindowTitle("消費明細")

        self.groupBox_basic_info.setEnabled(False)
        self._init_table_widget()

        self.pushButton_modify.setEnabled(False)
        self.pushButton_delete.setEnabled(False)

        self.pushButton_create.clicked.connect(
            lambda: self._consumption_record_event(EditAction.CREATE_CONSUMPTION_INFO)
        )
        self.pushButton_modify.clicked.connect(
            lambda: self._consumption_record_event(EditAction.MODIFY_CONSUMPTION_INFO)
        )
        self.pushButton_delete.clicked.connect(self._delete_consumption_record)

    def _init_table_widget(self):
        """_summary_"""
        self.tableWidget_consumption_record.setSelectionMode(
            QtWidgets.QTableWidget.SingleSelection
        )
        self.tableWidget_consumption_record.setEditTriggers(
            QtWidgets.QTableWidget.NoEditTriggers
        )

        self.tableWidget_consumption_record.cellClicked.connect(
            self._get_clicked_cell_event
        )

        self.tableWidget_pet_info.setSelectionMode(
            QtWidgets.QTableWidget.SingleSelection
        )
        self.tableWidget_pet_info.setEditTriggers(QtWidgets.QTableWidget.NoEditTriggers)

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

    def set_consumption_info_list(
        self, consumption_info_list: Iterable[ConsumptionInfo]
    ):
        """_summary_

        Args:
            consumption_info_list (Iterable[ConsumptionInfo]): _description_
        """
        if consumption_info_list is None:
            return

        self._consumption_info_list = consumption_info_list
        self._render_consumption_info()

    def _consumption_record_event(self, action: EditAction):
        """_summary_"""

        consumption_info = None
        row = -1

        if action == EditAction.MODIFY_CONSUMPTION_INFO:
            row = self.tableWidget_consumption_record.currentRow()
            consumption_info = self._consumption_info_list[row]

        consumption_info_edit = ConsumptionEditWindowController(
            action,
            self._screen_width,
            self._screen_height,
            self._customer_info,
            consumption_info,
        )
        consumption_info_edit.exec()
        if consumption_info_edit.close_event == consumption_info_edit.CANCEL:
            return

        valid, info = consumption_info_edit.get_consumption_info()
        if valid:
            if self._consumption_info_list is None:
                self._consumption_info_list = list()
            if action == EditAction.CREATE_CONSUMPTION_INFO:
                self._consumption_info_list.append(info)
                self._update_consumption_info_func(
                    action=DatabaseAction.CREATE, info=info
                )
            elif action == EditAction.MODIFY_CONSUMPTION_INFO:
                self._consumption_info_list[row] = info
                self._update_consumption_info_func(
                    action=DatabaseAction.UPDATE, info=info
                )
            self._render_consumption_info()
        else:
            QtWidgets.QMessageBox.warning(self, "Warning", "資料有不合法")

    def _get_clicked_cell_event(self, row, col):
        """_summary_

        Args:
            row (_type_): _description_
            col (_type_): _description_
        """
        if self._consumption_info_list is not None:
            try:
                self._consumption_info_list[row]
                self.pushButton_modify.setEnabled(True)
                self.pushButton_delete.setEnabled(True)
            except IndexError:
                self.pushButton_modify.setEnabled(False)
                self.pushButton_delete.setEnabled(False)
        else:
            self.pushButton_modify.setEnabled(False)
            self.pushButton_delete.setEnabled(False)

    def _render_consumption_info(self):
        """_summary_"""

        # Clear table widget
        self.tableWidget_consumption_record.setRowCount(0)
        self.tableWidget_consumption_record.setColumnCount(3)

        horizontal_header = ["消費時間", "消費金額", "備註"]
        self.tableWidget_consumption_record.setHorizontalHeaderLabels(horizontal_header)

        header = self.tableWidget_consumption_record.horizontalHeader()
        header.setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QtWidgets.QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QtWidgets.QHeaderView.Stretch)

        if self._consumption_info_list is None:
            return

        consumption_info_cnt = len(self._consumption_info_list)
        self.tableWidget_consumption_record.setRowCount(consumption_info_cnt)

        # Sort with timestamp
        self._consumption_info_list.sort(
            key=lambda x: x.consumption_date.timestamp(), reverse=True
        )
        for row, info in enumerate(self._consumption_info_list):
            consumption_date_item = QtWidgets.QTableWidgetItem(
                info.consumption_date.strftime(info.DATETIME_FORMAT)
            )
            consumption_price_item = QtWidgets.QTableWidgetItem(str(info.consumption))
            consumption_desc_item = QtWidgets.QTableWidgetItem(info.description)
            self.tableWidget_consumption_record.setItem(row, 0, consumption_date_item)
            self.tableWidget_consumption_record.setItem(row, 1, consumption_price_item)
            self.tableWidget_consumption_record.setItem(row, 2, consumption_desc_item)

    def _delete_consumption_record(self):
        """_summary_"""
        try:
            row = self.tableWidget_consumption_record.currentRow()
            _ = self._consumption_info_list[row]
        except IndexError:
            QtWidgets.QMessageBox.warning(self, "Warning", "請重新選擇資料")

        reply = QtWidgets.QMessageBox.question(
            self,
            "注意",
            "確定刪除此消費資訊?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No,
        )

        if reply == QtWidgets.QMessageBox.Yes:
            info = self._consumption_info_list.pop(row)
            self._update_consumption_info_func(action=DatabaseAction.DELETE, info=info)
            self._render_consumption_info()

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
