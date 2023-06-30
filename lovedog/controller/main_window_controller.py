from PyQt5 import QtWidgets
from PyQt5.QtCore import Qt
from lovedog.layout.main_window import Ui_MainWindow
from lovedog.controller.customer_edit_window_controller import (
    CustomerEditWindowController,
    EditAction,
)
from lovedog.widget.customer_item import CustomerItem
from lovedog.widget.customer_list import CustomerList


class MainWindowController(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self, screen_width: int, screen_height: int, parent=None):
        """_summary_"""
        super(MainWindowController, self).__init__(parent)
        self.setupUi(self)

        self.customer_list = CustomerList()
        self.verticalLayout_search.addWidget(self.customer_list)

        self.pushButton_create_customer = QtWidgets.QPushButton()
        self.pushButton_create_customer.setText("新增客戶資料")
        self.pushButton_create_customer.clicked.connect(self.create_customer_event)

        self.verticalLayout_search.addWidget(self.pushButton_create_customer)

        item = CustomerItem()
        item2 = CustomerItem()

        # Add widget to QListWidget funList
        self.customer_list.addItem(item)
        self.customer_list.setItemWidget(item, item.widget)
        self.customer_list.addItem(item2)
        self.customer_list.setItemWidget(item2, item2.widget)

    def create_customer_event(self):
        """_summary_"""
        editWindow = CustomerEditWindowController(EditAction.CREATE_NEW_CUSTOMER)

        editWindow.exec()
