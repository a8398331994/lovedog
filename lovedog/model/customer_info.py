from __future__ import annotations
from typing import Union
from uuid import UUID, uuid1
from datetime import datetime
from lovedog.utils.exception import PhoneNumberInvalid
from lovedog.utils.enumeration import Gender


class CustomerInfo:
    DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

    def __init__(self, kwargs: dict = None):
        """_summary_

        Args:
            kwargs (dict, optional): _description_. Defaults to None.
        """
        self._uuid = None
        self._phone = None
        self._customer_name = None
        self._customer_gender = None
        self._address = None
        self._create_time = None
        self._timestamp = None

        # If input kwargs is not dict, use empty dict to instead of
        if not isinstance(kwargs, dict):
            kwargs = dict()

        self.uuid: UUID = kwargs.get("uuid", uuid1())
        self.create_time: datetime = kwargs.get("create_time", datetime.now())
        self.timestamp: int = kwargs.get("timestamp", int(datetime.now().timestamp()))

        if "phone" in kwargs:
            self.phone: str = kwargs.get("phone")
        if "customer_name" in kwargs:
            self.customer_name: str = kwargs.get("customer_name")
        if "customer_gender" in kwargs:
            self.customer_gender: Gender = kwargs.get("customer_gender")
        if "address" in kwargs:
            self.address: Gender = kwargs.get("address")

    def __eq__(self, other: CustomerInfo) -> bool:
        """_summary_

        Args:
            other (CustomerInfo): _description_

        Returns:
            bool: _description_
        """

    def values(self) -> list:
        """_summary_

        Returns:
            list: _description_
        """
        return [
            self._uuid,
            self._phone,
            self._customer_name,
            self._customer_gender,
            self._address,
            self._create_time,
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
            "phone",
            "customer_name",
            "customer_gender",
            "address",
            "create_time",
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
    def phone(self) -> str:
        return self._phone

    @phone.setter
    def phone(self, number: str):
        if not isinstance(number, str):
            raise TypeError("Input number is invalid.")
        if number.isdigit() == False or (len(number) != 10 and len(number) != 8):
            raise PhoneNumberInvalid("number is invalid.")
        self._phone = number

    @property
    def customer_name(self) -> str:
        return self._customer_name

    @customer_name.setter
    def customer_name(self, name: str):
        if not isinstance(name, str):
            raise TypeError("Input name is invalid.")
        self._customer_name = name

    @property
    def customer_gender(self) -> Gender:
        if self._customer_gender is None:
            return None
        return Gender(self._customer_gender)

    @customer_gender.setter
    def customer_gender(self, gender: Union[Gender, int]):
        if isinstance(gender, int):
            # If type is not existed, raise ValueError
            gender = Gender(gender)
        elif not isinstance(gender, Gender):
            raise TypeError("Input gender is invalid.")
        self._customer_gender = gender.value

    @property
    def address(self) -> str:
        return self._address

    @address.setter
    def address(self, address: str):
        if not isinstance(address, str):
            raise TypeError("Input address is invalid.")
        self._address = address

    @property
    def create_time(self) -> datetime:
        if self._create_time is None:
            return None
        return datetime.fromtimestamp(self._create_time)

    @create_time.setter
    def create_time(self, t: Union[str, int, datetime]):
        if isinstance(t, str):
            # If datetime is not existed, raise ValueError
            t = datetime.strptime(t, self.DATETIME_FORMAT)
        elif isinstance(t, int):
            t = datetime.fromtimestamp(t)
        elif not isinstance(t, datetime):
            raise TypeError("Input datetime is not invalid.")
        self._create_time = int(t.timestamp())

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
