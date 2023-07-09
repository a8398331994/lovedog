from PyQt5 import QtWidgets, QtGui
from PyQt5.QtCore import Qt
from lovedog.layout.main_window import Ui_MainWindow
from lovedog.controller.info_edit_window_controller import (
    InfoEditWindowController,
    EditAction,
)
from lovedog.widget.customer_item import CustomerItem
from lovedog.widget.customer_list import CustomerList
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.pet_info import PetInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.database.sqlite import LoveDogSqliteDB
from lovedog.utils.enumeration import DatabaseAction
from lovedog.database.cursor.sqlite import PetInfoSqliteCursor
from lovedog.setting import Setting

import os


class MainWindowController(QtWidgets.QMainWindow, Ui_MainWindow):
    FIT_WINDOW_WIDTH_RATIO = 0.4
    FIT_WINDOW_HEIGHT_RATIO = 0.8

    def __init__(
        self, screen_width: int, screen_height: int, setting: Setting, parent=None
    ):
        """_summary_"""
        super(MainWindowController, self).__init__(parent)
        self.setupUi(self)

        self._screen_width = screen_width
        self._screen_height = screen_height

        self.resize(
            self._screen_width * self.FIT_WINDOW_WIDTH_RATIO,
            self._screen_height * self.FIT_WINDOW_HEIGHT_RATIO,
        )

        self._setting = setting
        self._database = None
        self._connect_database()

        self._customer_list = CustomerList()
        self.verticalLayout_search.addWidget(self._customer_list)

        self.pushButton_create_customer = QtWidgets.QPushButton()
        self.pushButton_create_customer.setText("新增客戶資料")
        self.pushButton_create_customer.clicked.connect(self.create_customer_event)

        self.verticalLayout_search.addWidget(self.pushButton_create_customer)

        self.pushButton_search.clicked.connect(self._execute_query)
        self.lineEdit_query.returnPressed.connect(self._execute_query)

        self.statusBar = self.statusBar()

    def create_customer_event(self):
        """_summary_"""
        editWindow = InfoEditWindowController(
            EditAction.CREATE_NEW_CUSTOMER,
            self._screen_width,
            self._screen_height,
            self._customer_info_change_func,
            self._pet_info_change_func,
        )
        editWindow.exec()

        valid, customer_info = editWindow.get_customer_info()
        if valid:
            self._customer_list.clear()
            self.lineEdit_query.setText(customer_info.phone)
            self.comboBox_search_type.setCurrentIndex(0)
            self._execute_query()

            self.statusBar.showMessage("新增客戶資料成功")

    def _customer_info_change_func(self, info: CustomerInfo, action: DatabaseAction):
        """_summary_

        Args:
            info (CustomerInfo): _description_
            action (DatabaseAction): _description_
        """
        if action == DatabaseAction.CREATE:
            self._database.insert_customer_info(info)
        elif action == DatabaseAction.UPDATE:
            self._database.update_customer_info(updated_customer_info=info)

    def _pet_info_change_func(self, info: PetInfo, action: DatabaseAction):
        """_summary_

        Args:
            info (PetInfo): _description_
            action (DatabaseAction): _description_
        """
        if action == DatabaseAction.CREATE:
            self._database.insert_pet_info(info)
        elif action == DatabaseAction.UPDATE:
            self._database.update_pet_info(pet_info=info)
        elif action == DatabaseAction.DELETE:
            self._database.delete_pet_info(pet_info=info)

    def _consumption_info_change_func(
        self, info: ConsumptionInfo, action: DatabaseAction
    ):
        """_summary_

        Args:
            info (ConsumptionInfo): _description_
            action (DatabaseAction): _description_
        """
        if action == DatabaseAction.CREATE:
            self._database.insert_consumption_detail(info)
        elif action == DatabaseAction.UPDATE:
            self._database.update_consumption_detail(consumption_info=info)
        elif action == DatabaseAction.DELETE:
            self._database.delete_consumption_detail(consumption_info=info)

    def _get_pet_info_func(self, customer_info: CustomerInfo) -> PetInfoSqliteCursor:
        """_summary_

        Args:
            customer_info (CustomerInfo): _description_
        """
        cursor = self._database.find_pet_info(customer_info=customer_info)

        return cursor

    def _get_consumption_info_func(self, customer_info: CustomerInfo):
        """_summary_

        Args:
            customer_info (CustomerInfo): _description_
        """
        cursor = self._database.find_consumption_detail(customer_info=customer_info)

        return cursor

    def _execute_query(self):
        """_summary_"""
        SEARCH_COMBOBOX_TABLE = {0: "phone", 1: "customer_name", 2: "pet_name"}
        search_index = self.comboBox_search_type.currentIndex()

        self._customer_list.clear()
        query_key = SEARCH_COMBOBOX_TABLE[search_index]
        query_val = self.lineEdit_query.text()
        try:
            cursor = self._database.find_customer_info({query_key: query_val})
        except:
            cursor = []

        search_cnt = 0
        for info in cursor:
            customer_item = CustomerItem(
                info,
                self._customer_info_change_func,
                self._pet_info_change_func,
                self._consumption_info_change_func,
                self._get_pet_info_func,
                self._get_consumption_info_func,
            )
            customer_item.set_current_screen_size(
                self._screen_width, self._screen_height
            )
            customer_item.set_execute_query_customer_func(self._execute_query)
            self._customer_list.add_customer_item(customer_item)
            search_cnt += 1

        self.statusBar.showMessage(f"共收尋到{search_cnt}個結果")

    def _connect_database(self):
        """_summary_"""

        if not os.path.exists(self._setting._db_path):
            os.mkdir(self._setting._db_path)

        db_file_path = os.path.join(self._setting._db_path, self._setting._db_name)
        self._database = LoveDogSqliteDB(db_file_path)
        self._database.connect()

    def closeEvent(self, event):
        """_summary_

        Args:
            event (_type_): _description_
        """
        if self._database is not None:
            self._database.disconnect()
