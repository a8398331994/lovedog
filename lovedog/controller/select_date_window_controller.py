from PyQt5 import QtGui, QtWidgets
from PyQt5 import QtCore
from lovedog.layout.select_date_window import Ui_Dialog
from typing import Tuple, Iterable
from datetime import datetime


class SelectDateWindowController(QtWidgets.QDialog, Ui_Dialog):
    FIT_WINDOW_WIDTH_RATIO = 0.3
    FIT_WINDOW_HEIGHT_RATIO = 0.3
    CONFIRM = "confirm"
    CANCEL = "cancel"

    def __init__(
        self,
        screen_width: int,
        screen_height: int,
        parent=None,
    ):
        """_summary_

        Args:
            action (EditAction): _description_
            screen_width (int): _description_
            screen_height (int): _description_
            parent (_type_, optional): _description_. Defaults to None.
        """

        super(SelectDateWindowController, self).__init__(parent)
        self.setupUi(self)

        self._screen_width = screen_width
        self._screen_height = screen_height

        self.resize(
            self._screen_width * self.FIT_WINDOW_WIDTH_RATIO,
            self._screen_height * self.FIT_WINDOW_HEIGHT_RATIO,
        )

        today = datetime.now()
        qDate = QtCore.QDate(today.year, today.month, today.day)
        self.calendarWidget.setMaximumDate(qDate)
        self._close_event = "cancel"

        self.pushButton_confirm.clicked.connect(lambda: self.close_dialog(self.CONFIRM))

    def close_dialog(self, event):
        """_summary_

        Args:
            event (_type_): _description_
        """
        self._close_event = event
        self.close()

    def get_selected_date(self) -> datetime:
        """_summary_

        Returns:
            _type_: _description_
        """
        qDate: QtCore.QDate = self.calendarWidget.selectedDate()
        return datetime(year=qDate.year(), month=qDate.month(), day=qDate.day())

    @property
    def close_event(self) -> str:
        return self._close_event
