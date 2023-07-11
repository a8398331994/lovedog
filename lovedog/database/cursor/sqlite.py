from typing import Iterable
from lovedog.database.cursor.base import (
    CustomerInfoCursor,
    ConsumptionInfoCursor,
    PetInfoCursor,
)
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.model.pet_info import PetInfo
import sqlite3


class CustomerInfoSqliteCursor(CustomerInfoCursor):
    def __init__(self, cursor: sqlite3.Cursor = None, *args, **kwargs):
        self.base_cursor: sqlite3.Cursor = cursor
        self._data_cnt = kwargs.get("data_cnt", 0)

    def __len__(self) -> int:
        """_summary_

        Returns:
            int: _description_
        """
        return self._data_cnt

    def __iter__(self) -> Iterable[CustomerInfo]:
        """_summary_

        Returns:
            Iterable[CustomerInfo]: _description_
        """
        keys = CustomerInfo.keys()
        for vals in self.base_cursor.fetchall():
            kwargs = {key: val for key, val in zip(keys, vals)}
            yield CustomerInfo(kwargs)

    def to_list(self) -> list:
        """_summary_

        Returns:
            list: _description_
        """
        res = list()
        keys = CustomerInfo.keys()
        for vals in self.base_cursor.fetchall():
            kwargs = {key: val for key, val in zip(keys, vals)}
            res.append(CustomerInfo(kwargs))

        return res

    def __del__(self):
        """_summary_"""
        # Release sqlite cursor resource
        if self.base_cursor is not None:
            try:
                self.base_cursor.close()
            # If database already shutdown
            except sqlite3.ProgrammingError:
                pass
        self.base_cursor = None


class PetInfoSqliteCursor(PetInfoCursor):
    def __init__(self, cursor: sqlite3.Cursor = None, *args, **kwargs):
        self.base_cursor = cursor
        self._data_cnt = kwargs.get("data_cnt", 0)

    def __len__(self) -> int:
        """_summary_

        Returns:
            int: _description_
        """
        return self._data_cnt

    def __iter__(self) -> Iterable[PetInfo]:
        """_summary_

        Returns:
            Iterable[PetInfo]: _description_
        """
        keys = PetInfo.keys()
        for vals in self.base_cursor.fetchall():
            kwargs = {key: val for key, val in zip(keys, vals)}
            yield PetInfo(kwargs)

    def to_list(self) -> list:
        """_summary_

        Returns:
            list: _description_
        """
        res = list()
        keys = PetInfo.keys()
        for vals in self.base_cursor.fetchall():
            kwargs = {key: val for key, val in zip(keys, vals)}
            res.append(PetInfo(kwargs))

        return res

    def __del__(self):
        """_summary_"""
        # Release sqlite cursor resource
        if self.base_cursor is not None:
            try:
                self.base_cursor.close()
            # If database already shutdown
            except sqlite3.ProgrammingError:
                pass
        self.base_cursor = None


class ConsumptionInfoSqliteCursor(ConsumptionInfoCursor):
    def __init__(self, cursor: sqlite3.Cursor = None, *args, **kwargs):
        self.base_cursor = cursor
        self._data_cnt = kwargs.get("data_cnt", 0)

    def __len__(self) -> int:
        """_summary_

        Returns:
            int: _description_
        """
        return self._data_cnt

    def __iter__(self) -> Iterable[ConsumptionInfo]:
        """_summary_

        Returns:
            Iterable[ConsumptionInfo]: _description_
        """
        keys = ConsumptionInfo.keys()
        for vals in self.base_cursor.fetchall():
            kwargs = {key: val for key, val in zip(keys, vals)}
            yield ConsumptionInfo(kwargs)

    def to_list(self) -> list:
        """_summary_

        Returns:
            list: _description_
        """
        res = list()
        keys = ConsumptionInfo.keys()
        for vals in self.base_cursor.fetchall():
            kwargs = {key: val for key, val in zip(keys, vals)}
            res.append(ConsumptionInfo(kwargs))

        return res

    def __del__(self):
        """_summary_"""
        # Release sqlite cursor resource
        if self.base_cursor is not None:
            try:
                self.base_cursor.close()
            # If database already shutdown
            except sqlite3.ProgrammingError:
                pass
        self.base_cursor = None
