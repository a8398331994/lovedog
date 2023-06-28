from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import Qt


class CustomerItem(QtWidgets.QListWidgetItem):
    def __init__(self):
        """_summary_"""
        super(CustomerItem, self).__init__()

        self._widget = QtWidgets.QWidget()

        layout = QtWidgets.QHBoxLayout()
        button = QtWidgets.QPushButton("Button")
        layout.addWidget(button)

        label = QtWidgets.QLabel()
        label.setText("Test")
        layout.addWidget(label)

        self._widget.setLayout(layout)

        self.setSizeHint(self._widget.sizeHint())

    def show_info(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        print("show info")

    # def mousePressEvent(self, QMouseEvent):
    #     if QMouseEvent.button() == Qt.LeftButton:
    #         print("Left Button Clicked")
    #     elif QMouseEvent.button() == Qt.RightButton:
    #         # do what you want here
    #         print("Right Button Clicked")

    @property
    def widget(self):
        """_summary_"""
        return self._widget
