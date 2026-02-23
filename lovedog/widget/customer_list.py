from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import Qt
from typing import Union, Iterable

from lovedog.widget.customer_item import CustomerItem
from lovedog.database.cursor.base import CustomerInfoCursor
from lovedog.model.customer_info import CustomerInfo

import logging


class CustomerList(QtWidgets.QListWidget):
    logger = logging.getLogger("CustomerList")
    RENDER_PER_PATCH_CNT = 20
    RENDER_CUSTOMER_INFO_SCROLL_BAR_RATIO = 0.10

    def __init__(
        self,
        parent=None,
        update_customer_info_func=None,
        update_pet_info_func=None,
        update_consumption_info_func=None,
        get_pet_info_func=None,
        get_consumption_info_func=None,
    ):
        """_summary_"""
        super(CustomerList, self).__init__(parent)

        self._cursor_generator = None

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
        self._get_pet_info_func = (
            get_pet_info_func if callable(get_pet_info_func) else None
        )
        self._get_consumption_info_func = (
            get_consumption_info_func if callable(get_consumption_info_func) else None
        )

        self._execute_query_customer_func = None

        self._scroll_bar = QtWidgets.QScrollBar()
        # making its background color to green
        self._scroll_bar.setStyleSheet("background : lightgrey;")
        # setting vertical scroll bar to it
        self.setVerticalScrollBar(self._scroll_bar)

        # getting value changed signal
        self._scroll_bar.valueChanged.connect(self._update_last_customer_info)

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

    def set_customer_cursor(
        self, cursor: Union[CustomerInfoCursor, Iterable[CustomerInfo]]
    ):
        """_summary_

        Args:
            cursor (Union[CustomerInfoCursor, Iterable[CustomerInfo]]): _description_

        Yields:
            _type_: _description_
        """

        self.clear()
        self._scroll_bar.setMaximum(0)
        self._scroll_bar.setValue(0)
        if self._cursor_generator is not None:
            self._cursor_generator.close()

        def get_generator(cursor):
            for info in cursor:
                yield info

        self._cursor_generator = get_generator(cursor)
        self._render_customer_item()

    def set_execute_query_customer_func(self, func):
        """_summary_

        Args:
            func (_type_): _description_

        Returns:
            _type_: _description_
        """
        if callable(func):
            self._execute_query_customer_func = func

    def set_current_screen_size(self, width: int, height: int):
        """_summary_

        Args:
            width (int): _description_
            height (int): _description_

        Returns:
            _type_: _description_
        """
        self._screen_width = width
        self._screen_height = height

    def _update_last_customer_info(self):
        """_summary_"""
        scroll_val = self._scroll_bar.value()
        scroll_max = self._scroll_bar.maximum()
        if scroll_val >= scroll_max * (1 - self.RENDER_CUSTOMER_INFO_SCROLL_BAR_RATIO):
            self._render_customer_item()

    def _render_customer_item(self):
        """_summary_"""
        try:
            for _ in range(self.RENDER_PER_PATCH_CNT):
                info = next(self._cursor_generator)
                customer_item = CustomerItem(
                    info,
                    self._update_customer_info_func,
                    self._update_pet_info_func,
                    self._update_consumption_info_func,
                    self._get_pet_info_func,
                    self._get_consumption_info_func,
                )
                customer_item.set_current_screen_size(
                    self._screen_width, self._screen_height
                )
                customer_item.set_execute_query_customer_func(
                    self._execute_query_customer_func
                )
                self.add_customer_item(customer_item)

        except StopIteration as e:
            pass
