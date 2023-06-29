from PyQt5 import QtWidgets
from PyQt5.QtGui import QImage, QPixmap
from lovedog.layout.consume_detail_window import Ui_Dialog
from lovedog.controller.customer_edit_window_controller import (
    CustomerEditWindowController,
    EditAction,
)


class ConsumeDetailWindowController(QtWidgets.QDialog, Ui_Dialog):
    def __init__(self, parent=None):
        """_summary_"""
        super(ConsumeDetailWindowController, self).__init__(parent)
        self.setupUi(self)
        self.setWindowTitle("消費明細")

        self.groupBox_basic_info.setEnabled(False)
        self._init_table_widget()

        self.pushButton_create.clicked.connect(
            lambda: self._consume_record_event(EditAction.CREATE_CONSUME_INFO)
        )
        self.pushButton_modify.clicked.connect(
            lambda: self._consume_record_event(EditAction.MODIFY_CONSUME_INFO)
        )
        self.pushButton_delete.clicked.connect(self._delete_consume_record)

    def _init_table_widget(self):
        """_summary_"""
        self.tableWidget_consume_record.setSelectionMode(
            QtWidgets.QTableWidget.SingleSelection
        )
        self.tableWidget_consume_record.setEditTriggers(
            QtWidgets.QTableWidget.NoEditTriggers
        )

        self.tableWidget_consume_record.setColumnCount(3)
        self.tableWidget_consume_record.setRowCount(2)
        horizontal_header = ["消費時間", "消費金額", "備註"]
        self.tableWidget_consume_record.setHorizontalHeaderLabels(horizontal_header)

        item = QtWidgets.QTableWidgetItem("06/29")
        self.tableWidget_consume_record.setItem(0, 0, item)

    def _consume_record_event(self, action: EditAction):
        """_summary_"""
        customer_edit = CustomerEditWindowController(action)
        customer_edit.exec()

    def _delete_consume_record(self):
        """_summary_"""
        print("Delete consume info")
