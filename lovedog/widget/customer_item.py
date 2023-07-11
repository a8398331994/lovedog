from PyQt5 import QtCore, QtGui, QtWidgets
from lovedog.controller.info_edit_window_controller import (
    InfoEditWindowController,
    EditAction,
)
from lovedog.controller.consumption_detail_window_controller import (
    ConsumptionDetailWindowController,
)
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.pet_info import PetInfo
from lovedog.utils.enumeration import DatabaseAction, Gender
from typing import Iterable
import os


project_path = os.getcwd()
delete_icon_path = os.path.join(project_path, "icon", "delete.png")
modify_icon_path = os.path.join(project_path, "icon", "edit.png")


class CustomerItem(QtWidgets.QListWidgetItem):
    delete_icon = None
    modify_icon = None

    def __init__(
        self,
        customer_info: CustomerInfo,
        update_customer_info_func=None,
        update_pet_info_func=None,
        update_consumption_info_func=None,
        get_pet_info_func=None,
        get_consumption_info_func=None,
    ):
        """_summary_"""
        super(CustomerItem, self).__init__()

        self._customer_info = customer_info
        self._screen_width = None
        self._screen_height = None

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

        if self.delete_icon is None:
            self.delete_icon = QtGui.QIcon(delete_icon_path)
        if self.modify_icon is None:
            self.modify_icon = QtGui.QIcon(modify_icon_path)

        self._widget = QtWidgets.QWidget()
        layout = QtWidgets.QHBoxLayout()

        layout2 = QtWidgets.QVBoxLayout()
        label = QtWidgets.QLabel()
        label.setText("電話")
        layout2.addWidget(label)
        self.label_phone_number = QtWidgets.QLabel()
        layout2.addWidget(self.label_phone_number)

        layout.addLayout(layout2)

        layout2 = QtWidgets.QVBoxLayout()
        label = QtWidgets.QLabel()
        label.setText("姓名")
        layout2.addWidget(label)
        self.label_customer_name = QtWidgets.QLabel()
        layout2.addWidget(self.label_customer_name)

        layout.addLayout(layout2)

        layout2 = QtWidgets.QVBoxLayout()
        label = QtWidgets.QLabel()
        label.setText("寵物姓名")
        layout2.addWidget(label)
        self.label_pet_name = QtWidgets.QLabel()
        layout2.addWidget(self.label_pet_name)

        layout.addLayout(layout2)

        self.button_modify_user = QtWidgets.QToolButton()
        self.button_modify_user.setIcon(self.modify_icon)
        self.button_modify_user.clicked.connect(self.modify_user_event)

        self.button_delete_user = QtWidgets.QToolButton()
        self.button_delete_user.setIcon(self.delete_icon)
        self.button_delete_user.clicked.connect(self.delete_user_event)

        layout.addWidget(self.button_modify_user)
        layout.addWidget(self.button_delete_user)

        self._widget.setLayout(layout)

        self.label_phone_number.setText(customer_info.phone)
        gender = "先生" if customer_info.customer_gender == Gender.MALE else "小姐"
        customer_name_with_gender = f"{customer_info.customer_name}-{gender}"
        self.label_customer_name.setText(customer_name_with_gender)

        pet_info_list = get_pet_info_func(customer_info=customer_info).to_list()
        pet_name_list = [info.name for info in pet_info_list]
        pet_name_list = ",".join(pet_name_list)
        self.label_pet_name.setText(pet_name_list)

        self.setSizeHint(self._widget.sizeHint())

    def modify_user_event(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        cursor = self._get_pet_info_func(customer_info=self._customer_info)
        pet_info_list = cursor.to_list()

        customer_edit = InfoEditWindowController(
            EditAction.MODIFY_CUSTOMER_INFO,
            self._screen_width,
            self._screen_height,
            self._update_customer_info_func,
            self._update_pet_info_func,
            None,
            self._customer_info,
            pet_info_list,
        )
        customer_edit.exec()

        if self._execute_query_customer_func is not None:
            self._execute_query_customer_func()

    def delete_user_event(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        reply = QtWidgets.QMessageBox.question(
            None,
            "注意",
            "確定刪除此客戶資訊? (此刪除將包含寵物資料及消費紀錄)",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No,
            QtWidgets.QMessageBox.No,
        )
        if reply == QtWidgets.QMessageBox.Yes:
            self._update_consumption_info_func(
                action=DatabaseAction.DELETE,
                query={"customer_id": self._customer_info.uuid},
            )
            self._update_pet_info_func(
                action=DatabaseAction.DELETE,
                query={"customer_id": self._customer_info.uuid},
            )
            self._update_customer_info_func(
                action=DatabaseAction.DELETE, info=self._customer_info
            )

        if self._execute_query_customer_func is not None:
            self._execute_query_customer_func()

    def show_consumption_detail(self):
        """_summary_"""
        pet_info_list = self._get_pet_info_func(
            customer_info=self._customer_info
        ).to_list()
        consumption_detail_list = self._get_consumption_info_func(
            customer_info=self._customer_info
        ).to_list()

        consumption_detail = ConsumptionDetailWindowController(
            self._screen_width,
            self._screen_height,
            self._update_consumption_info_func,
            self._customer_info,
            pet_info_list,
            consumption_detail_list,
        )
        consumption_detail.set_customer_info(self._customer_info)
        consumption_detail.exec()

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

    @property
    def widget(self):
        """_summary_"""
        return self._widget

    @property
    def customer_info(self) -> CustomerInfo:
        return self._customer_info
