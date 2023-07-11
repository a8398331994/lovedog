from __future__ import annotations
from typing import Union
from uuid import UUID, uuid1
from datetime import datetime


class ConsumptionInfo:
    DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

    def __init__(self, kwargs: dict = None):
        """_summary_

        Args:
            kwargs (dict, optional): _description_. Defaults to None.
        """
        self._uuid = None
        self._customer_id = None
        self._consumption = None
        self._consumption_date = None
        self._description = None
        self._timestamp = None

        # If input kwargs is not dict, use empty dict to instead of
        if not isinstance(kwargs, dict):
            kwargs = dict()

        self.uuid: UUID = kwargs.get("uuid", uuid1())
        self.description: str = kwargs.get("description", "")
        self.consumption_date: int = kwargs.get("consumption_date", datetime.now())
        self.timestamp: int = kwargs.get("timestamp", datetime.now())

        if "customer_id" in kwargs:
            self.customer_id: str = kwargs.get("customer_id")
        if "consumption" in kwargs:
            self.consumption: int = kwargs.get("consumption")

    def values(self) -> list:
        """_summary_

        Returns:
            list: _description_
        """
        return [
            self._uuid,
            self._customer_id,
            self._consumption,
            self._consumption_date,
            self._description,
            self._timestamp,
        ]

    @staticmethod
    def keys() -> list:
        """_summary_

        Returns:
            list: _description_
        """
        return [
            "uuid",
            "customer_id",
            "consumption",
            "consumption_date",
            "description",
            "timestamp",
        ]

    @property
    def uuid(self) -> str:
        return self._uuid

    @uuid.setter
    def uuid(self, id: Union[UUID, str]):
        # input string should follow uuid string rule
        if isinstance(id, str):
            id = UUID(id)
        elif not isinstance(id, UUID):
            raise TypeError("Input id is not invalid.")
        self._uuid = id.hex

    @property
    def customer_id(self) -> str:
        return self._customer_id

    @customer_id.setter
    def customer_id(self, id: Union[UUID, str]):
        # input string should follow uuid string rule
        if isinstance(id, str):
            id = UUID(id)
        elif not isinstance(id, UUID):
            raise TypeError("Input id is not invalid.")
        self._customer_id = id.hex

    @property
    def consumption(self) -> int:
        return self._consumption

    @consumption.setter
    def consumption(self, num: int):
        if not isinstance(num, int):
            raise TypeError("Input num is invalid.")
        self._consumption = num

    @property
    def consumption_date(self) -> datetime:
        if self._consumption_date is None:
            return None
        return datetime.fromtimestamp(self._consumption_date)

    @consumption_date.setter
    def consumption_date(self, t: Union[str, int, datetime]):
        if isinstance(t, str):
            # If datetime is not existed, raise ValueError
            t = datetime.strptime(t, self.DATETIME_FORMAT)
        elif isinstance(t, int):
            t = datetime.fromtimestamp(t)
        elif not isinstance(t, datetime):
            raise TypeError("Input datetime is not invalid.")
        self._consumption_date = int(t.timestamp())

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, des: str):
        if not isinstance(des, str):
            raise TypeError("Input des is invalid.")
        self._description = des

    @property
    def timestamp(self) -> int:
        if self._timestamp is None:
            return None
        return self._timestamp

    @timestamp.setter
    def timestamp(self, t: Union[int, datetime]):
        if isinstance(t, datetime):
            t = t.timestamp()
        elif not isinstance(t, int):
            raise TypeError("Input time is not invalid.")
        self._timestamp = int(t)
