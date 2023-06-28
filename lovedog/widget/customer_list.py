from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import Qt


class CustomerList(QtWidgets.QListWidget):
    def __init__(self, parent=None):
        """_summary_"""
        super(CustomerList, self).__init__(parent)

        self.itemDoubleClicked.connect(
            lambda item: self.show_customer_consume_info_event(item)
        )

    def show_customer_consume_info_event(self, item):
        """_summary_"""
        item.show_info()
