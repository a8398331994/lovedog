from PyQt5 import QtWidgets, QtGui
from PyQt5.QtCore import Qt
from lovedog.layout.main_window import Ui_MainWindow
from lovedog.controller.info_edit_window_controller import (
    InfoEditWindowController,
    EditAction,
)
from lovedog.controller.select_date_window_controller import SelectDateWindowController
from lovedog.widget.customer_item import CustomerItem
from lovedog.widget.customer_list import CustomerList
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.pet_info import PetInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.database.sqlite import LoveDogSqliteDB
from lovedog.utils.enumeration import DatabaseAction
from lovedog.database.cursor.sqlite import PetInfoSqliteCursor
from lovedog.setting import Setting
from lovedog.database.cursor.sqlite import ConsumptionInfoSqliteCursor

from dateutil import relativedelta

import datetime
import os
import csv
import glob
import shutil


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
        self.setFixedSize(self.width(), self.height())

        self._setting = setting
        self._database = None
        self._connect_database()

        self._customer_list = CustomerList(
            None,
            self._customer_info_change_func,
            self._pet_info_change_func,
            self._consumption_info_change_func,
            self._get_pet_info_func,
            self._get_consumption_info_func,
        )
        self._customer_list.set_current_screen_size(
            self._screen_width, self._screen_height
        )
        self._customer_list.set_execute_query_customer_func(self._execute_query)

        self.verticalLayout_search.addWidget(self._customer_list)

        self.pushButton_create_customer = QtWidgets.QPushButton()
        self.pushButton_create_customer.setText("新增客戶資料")
        self.pushButton_create_customer.clicked.connect(self.create_customer_event)

        self.verticalLayout_search.addWidget(self.pushButton_create_customer)

        self.pushButton_search.clicked.connect(self._execute_query)
        self.lineEdit_query.returnPressed.connect(self._execute_query)
        self.tabWidget.currentChanged.connect(self._tab_change_event)

        self.pushButton_export_daily_report.clicked.connect(
            lambda: self._export_report("daily")
        )
        self.pushButton_export_monthly_report.clicked.connect(
            lambda: self._export_report("monthly")
        )

        self.statusBar = self.statusBar()

        self._execute_query()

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

    def _customer_info_change_func(
        self,
        action: DatabaseAction,
        query: dict = dict(),
        updated: dict = dict(),
        info: CustomerInfo = None,
    ):
        """_summary_

        Args:
            info (CustomerInfo): _description_
            action (DatabaseAction): _description_
        """
        if action == DatabaseAction.CREATE:
            self._database.insert_customer_info(info)
        elif action == DatabaseAction.UPDATE:
            self._database.update_customer_info(
                query=query, updated=updated, updated_customer_info=info
            )
        elif action == DatabaseAction.DELETE:
            self._database.delete_customer_info(query=query, delete_customer_info=info)

    def _pet_info_change_func(
        self,
        action: DatabaseAction,
        query: dict = dict(),
        updated: dict = dict(),
        info: PetInfo = None,
    ):
        """_summary_

        Args:
            info (PetInfo): _description_
            action (DatabaseAction): _description_
        """
        if action == DatabaseAction.CREATE:
            self._database.insert_pet_info(info)
        elif action == DatabaseAction.UPDATE:
            self._database.update_pet_info(query=query, updated=updated, pet_info=info)
        elif action == DatabaseAction.DELETE:
            self._database.delete_pet_info(query=query, pet_info=info)

    def _consumption_info_change_func(
        self,
        action: DatabaseAction,
        query: dict = dict(),
        updated: dict = dict(),
        info: ConsumptionInfo = None,
    ):
        """_summary_

        Args:
            info (ConsumptionInfo): _description_
            action (DatabaseAction): _description_
        """
        if action == DatabaseAction.CREATE:
            self._database.insert_consumption_detail(info)
        elif action == DatabaseAction.UPDATE:
            self._database.update_consumption_detail(
                query=query, updated=updated, consumption_info=info
            )
        elif action == DatabaseAction.DELETE:
            self._database.delete_consumption_detail(query=query, consumption_info=info)

    def _get_pet_info_func(
        self, query: dict = dict(), customer_info: CustomerInfo = None
    ) -> PetInfoSqliteCursor:
        """_summary_

        Args:
            customer_info (CustomerInfo): _description_
        """
        cursor = self._database.find_pet_info(query=query, customer_info=customer_info)

        return cursor

    def _get_consumption_info_func(
        self, query: dict = dict(), customer_info: CustomerInfo = None
    ):
        """_summary_

        Args:
            customer_info (CustomerInfo): _description_
        """
        cursor = self._database.find_consumption_detail(
            query=query, customer_info=customer_info
        )

        return cursor

    def _execute_query(self):
        """_summary_"""
        SEARCH_COMBOBOX_TABLE = {0: "phone", 1: "customer_name", 2: "name"}
        search_index = self.comboBox_search_type.currentIndex()

        query_key = SEARCH_COMBOBOX_TABLE[search_index]
        query_val = self.lineEdit_query.text()

        try:
            # If empty, query all
            if query_val == "":
                cursor = self._database.find_customer_info({})
            else:
                if query_key == "name":
                    pet_cursor = self._database.find_pet_info({query_key: query_val}, prefix_matching = True)
                    customer_info_list = []
                    existed_customer_id = set()
                    for pet_info in pet_cursor:
                        # Pass this iteration if the customer id has already found
                        if pet_info.customer_id in existed_customer_id:
                            continue
                        else:
                            existed_customer_id.add(pet_info.customer_id)
                        customer_info_list.extend(
                            self._database.find_customer_info(
                                {"uuid": pet_info.customer_id}
                            ).to_list()
                        )
                    cursor = customer_info_list
                else:
                    cursor = self._database.find_customer_info({query_key: query_val}, prefix_matching = True)
        except:
            cursor = []

        self._customer_list.set_customer_cursor(cursor)
        search_cnt = len(cursor)
        self.statusBar.showMessage(f"共收尋到{search_cnt}個結果")

    def _tab_change_event(self, index: int):
        """_summary_

        Args:
            index (_type_): _description_
        """
        # if tab change to income page
        if index == 1:
            today = datetime.datetime.strptime(
                datetime.datetime.today().strftime("%Y%m%d"), "%Y%m%d"
            )

            today_timestamp = int(today.timestamp())
            tomorrow_timestamp = int((today + datetime.timedelta(days=1)).timestamp())
            cursor = self._database.execute(
                request=f"""SELECT * FROM {self._database.CONSUMPTION_INFO_TABLE_NAME} WHERE consumption_date BETWEEN {today_timestamp} AND {tomorrow_timestamp}"""
            )
            cursor = ConsumptionInfoSqliteCursor(cursor)

            total_income = 0
            total_consumption_cnt = 0

            for info in cursor:
                total_income += info.consumption
                total_consumption_cnt += 1

            self.lineEdit_income.setText(f"{total_income}")
            self.lineEdit_consumption_count.setText(f"{total_consumption_cnt}")

    def _export_report(self, report_type: str):
        """_summary_

        Args:
            report_type (str): _description_
        """
        select_date_window = SelectDateWindowController(
            self._screen_width, self._screen_height
        )
        select_date_window.setWindowTitle("選擇輸出日期")
        select_date_window.exec()

        if select_date_window.close_event == SelectDateWindowController.CANCEL:
            return

        selected_date = select_date_window.get_selected_date()
        output_date = selected_date.strftime("%Y_%m_%d")

        filename = "日結報表" if report_type == "daily" else "月結報表"
        report_output_file_name = f"{output_date}_{filename}.csv"

        file_filter = "Data File (*.csv)"
        save_file_path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self,
            caption="輸出報表",
            directory=report_output_file_name,
            filter=file_filter,
            initialFilter=file_filter,
        )

        if save_file_path == "":
            return

        query_start = None
        query_end = None
        if report_type == "daily":
            today = datetime.datetime.strptime(
                selected_date.strftime("%Y%m%d"), "%Y%m%d"
            )
            query_start = int(today.timestamp())
            query_end = int((today + datetime.timedelta(days=1)).timestamp())
        elif report_type == "monthly":
            current_month = datetime.datetime.strptime(
                selected_date.strftime("%Y%m"), "%Y%m"
            )
            query_start = int(current_month.timestamp())
            query_end = int(
                (current_month + relativedelta.relativedelta(months=1)).timestamp()
            )

        cursor = self._database.execute(
            request=f"""SELECT * FROM {self._database.CONSUMPTION_INFO_TABLE_NAME} WHERE consumption_date BETWEEN {query_start} AND {query_end}"""
        )
        cursor = ConsumptionInfoSqliteCursor(cursor)

        customer_table = dict()
        row_data = list()
        for info in cursor:
            customer_info = None
            if info.customer_id not in customer_table:
                cursor = self._database.find_customer_info({"uuid": info.customer_id})
                if len(cursor) == 0:
                    continue
                customer_info = cursor.to_list()[0]
                customer_table[info.customer_id] = customer_info
            else:
                customer_info = customer_table[info.customer_id]

            row_data.append(
                [
                    "{}-{}".format(customer_info.phone[:4], customer_info.phone[4:]),
                    customer_info.customer_name,
                    info.consumption,
                    info.consumption_date.strftime("%m/%d %H:%M"),
                    info.description,
                ]
            )

        row_data.sort(key=lambda x: x[3])
        header = ["電話", "顧客姓名", "消費金額", "消費日期", "備註"]

        with open(save_file_path, "w", encoding="utf-8-sig", newline="") as f:
            csv_writer = csv.writer(f)
            csv_writer.writerow(header)
            for row in row_data:
                csv_writer.writerow(row)

        self.statusBar.showMessage("輸出報表成功")

    def _connect_database(self):
        """_summary_"""

        if not os.path.exists(self._setting.db_path):
            os.mkdir(self._setting.db_path)

        self._check_and_backup_database()

        db_file_path = os.path.join(self._setting.db_path, self._setting.db_name)
        self._database = LoveDogSqliteDB(db_file_path)
        self._database.connect()

    def _check_and_backup_database(self):
        """_summary_"""
        db_file_path = os.path.join(self._setting.db_path, self._setting.db_name)
        if not os.path.exists(db_file_path):
            return

        today = datetime.datetime.now()
        previous_backup_date = datetime.datetime.strptime(
            self._setting.db_previous_backup_time, self._setting.DATETIME_FORMAT
        )

        diff = today - previous_backup_date
        if diff.days > self._setting.db_backup_frequency_day:
            db_file_backup_path = (
                db_file_path
                + f".{datetime.datetime.now().strftime(self._setting.DATETIME_FORMAT)}.backup"
            )

            shutil.copy(db_file_path, db_file_backup_path)
            backup_file_list = glob.glob(
                os.path.join(self._setting.db_path, "*.backup")
            )
            backup_file_list.sort(key=lambda x: os.path.getmtime(x))
            if len(backup_file_list) > self._setting.db_backup_max_cnt:
                os.remove(backup_file_list[0])

            self._setting.db_previous_backup_time = today.strftime(
                self._setting.DATETIME_FORMAT
            )
            self._setting.dump()

    def closeEvent(self, event):
        """_summary_

        Args:
            event (_type_): _description_
        """
        if self._database is not None:
            self._database.disconnect()
