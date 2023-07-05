from PyQt5 import QtWidgets
from lovedog.layout.consumption_detail_window import Ui_Dialog
from lovedog.controller.customer_edit_window_controller import (
    CustomerEditWindowController,
    EditAction,
)
from lovedog.model.customer_info import CustomerInfo


class ConsumptionDetailWindowController(QtWidgets.QDialog, Ui_Dialog):
    def __init__(self, parent=None):
        """_summary_"""
        super(ConsumptionDetailWindowController, self).__init__(parent)
        self.setupUi(self)
        self._consumption_info_update_function = None

        self.setWindowTitle("消費明細")

        self.groupBox_basic_info.setEnabled(False)
        self._init_table_widget()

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

        self.tableWidget_consumption_record.setColumnCount(3)
        self.tableWidget_consumption_record.setRowCount(2)
        horizontal_header = ["消費時間", "消費金額", "備註"]
        self.tableWidget_consumption_record.setHorizontalHeaderLabels(horizontal_header)

        item = QtWidgets.QTableWidgetItem("06/29")
        self.tableWidget_consumption_record.setItem(0, 0, item)

    def set_customer_info(self, customer_info: CustomerInfo):
        """_summary_

        Args:
            customer_info (CustomerInfo): _description_
        """
        self.lineEdit_phone.setText(customer_info.phone)
        self.lineEdit_customer_name.setText(customer_info.customer_name)
        self.comboBox_customer_gender.setCurrentIndex(
            customer_info.customer_gender.value
        )
        self.lineEdit_pet_name.setText(customer_info.pet_name)
        self.comboBox_pet_type.setCurrentIndex(customer_info.pet_type.value)
        self.comboBox_pet_gender.setCurrentIndex(customer_info.pet_gender.value)
        self.comboBox_pet_size.setCurrentIndex(customer_info.pet_size.value)
        self.lineEdit_description.setText(customer_info.description)
        self.lineEdit_create_time.setText(
            customer_info.create_time.strftime(CustomerInfo.DATETIME_FORMAT)
        )

    def set_consumption_update_function(self, func):
        """_summary_

        Args:
            func (_type_): _description_
        """
        if callable(func):
            self._consumption_info_update_function = func
        else:
            raise ValueError("Input function is invalid.")

    def _consumption_record_event(self, action: EditAction):
        """_summary_"""
        customer_edit = CustomerEditWindowController(action)
        customer_edit.exec()

    def _delete_consumption_record(self):
        """_summary_"""
        print("Delete consumption info")
