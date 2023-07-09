from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import Qt

from lovedog.widget.customer_item import CustomerItem


class CustomerList(QtWidgets.QListWidget):
    def __init__(
        self,
        parent=None,
    ):
        """_summary_"""
        super(CustomerList, self).__init__(parent)

        self.itemDoubleClicked.connect(
            lambda item: self.show_customer_consumption_info_event(item)
        )

    def show_customer_consumption_info_event(self, item: CustomerItem):
        """_summary_"""
        item.show_consumption_detail()

    def add_customer_item(self, item: CustomerItem):
        """_summary_

        Args:
            item (CustomerItem): _description_
        """
        self.addItem(item)
        self.setItemWidget(item, item.widget)
