from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import Qt
from lovedog.controller.customer_edit_window_controller import (
    CustomerEditWindowController,
    EditAction,
)
import os


project_path = os.getcwd()
delete_icon_path = os.path.join(project_path, "icon", "delete.png")
modify_icon_path = os.path.join(project_path, "icon", "edit.png")


class CustomerItem(QtWidgets.QListWidgetItem):
    def __init__(self):
        """_summary_"""
        super(CustomerItem, self).__init__()

        script_path = os.path.dirname(os.path.abspath(__file__))
        delete_icon_path = os.path.join(script_path, "icon", "delete.png")
        modify_icon_path = os.path.join(script_path, "icon", "edit.png")

        self._widget = QtWidgets.QWidget()
        layout = QtWidgets.QHBoxLayout()

        layout2 = QtWidgets.QVBoxLayout()
        label = QtWidgets.QLabel()
        label.setText("電話")
        layout2.addWidget(label)
        self.label_phone_number = QtWidgets.QLabel()
        self.label_phone_number.setText("0987598575")
        layout2.addWidget(self.label_phone_number)

        layout.addLayout(layout2)

        layout2 = QtWidgets.QVBoxLayout()
        label = QtWidgets.QLabel()
        label.setText("姓名")
        layout2.addWidget(label)
        self.label_customer_name = QtWidgets.QLabel()
        self.label_customer_name.setText("洪意茹")
        layout2.addWidget(self.label_customer_name)

        layout.addLayout(layout2)

        layout2 = QtWidgets.QVBoxLayout()
        label = QtWidgets.QLabel()
        label.setText("寵物姓名")
        layout2.addWidget(label)
        self.label_pet_name = QtWidgets.QLabel()
        self.label_pet_name.setText("烏咪")
        layout2.addWidget(self.label_pet_name)

        layout.addLayout(layout2)

        layout2 = QtWidgets.QVBoxLayout()
        label = QtWidgets.QLabel()
        label.setText("近期消費日期")
        layout2.addWidget(label)
        self.label_consume_data = QtWidgets.QLabel()
        self.label_consume_data.setText("2023/06/09")
        layout2.addWidget(self.label_consume_data)

        layout.addLayout(layout2)

        self.button_modify_user = QtWidgets.QToolButton()
        self.button_modify_user.setIcon(QtGui.QIcon(modify_icon_path))
        self.button_modify_user.clicked.connect(self.modify_user_event)

        self.button_delete_user = QtWidgets.QToolButton()
        self.button_delete_user.setIcon(QtGui.QIcon(delete_icon_path))
        self.button_delete_user.clicked.connect(self.delete_user_event)

        layout.addWidget(self.button_modify_user)
        layout.addWidget(self.button_delete_user)

        self._widget.setLayout(layout)

        self.setSizeHint(self._widget.sizeHint())

    def modify_user_event(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        customer_edit = CustomerEditWindowController(EditAction.MODIFY_CUSTOMER_INFO)
        customer_edit.exec()

    def delete_user_event(self):
        """_summary_

        Returns:
            _type_: _description_
        """

    @property
    def widget(self):
        """_summary_"""
        return self._widget
