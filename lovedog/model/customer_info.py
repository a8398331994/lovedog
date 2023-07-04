from __future__ import annotations
from typing import Union
from uuid import UUID, uuid1
from datetime import datetime
from lovedog.utils.exception import PhoneNumberInvalid
from lovedog.utils.enumeration import Gender, PetType, PetSize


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
        self._pet_name = None
        self._pet_type = None
        self._pet_gender = None
        self._pet_size = None
        self._description = None
        self._create_time = None

        # If input kwargs is not dict, use empty dict to instead of
        if not isinstance(kwargs, dict):
            kwargs = dict()

        self.uuid: UUID = kwargs.get("uuid", uuid1())
        self.description: str = kwargs.get("description", "")
        self.create_time: datetime = kwargs.get("create_time", datetime.now())

        if "phone" in kwargs:
            self.phone: str = kwargs.get("phone")
        if "customer_name" in kwargs:
            self.customer_name: str = kwargs.get("customer_name")
        if "customer_gender" in kwargs:
            self.customer_gender: Gender = kwargs.get("customer_gender")
        if "pet_name" in kwargs:
            self.pet_name: str = kwargs.get("pet_name")
        if "pet_type" in kwargs:
            self.pet_type: int = kwargs.get("pet_type")
        if "pet_gender" in kwargs:
            self.pet_gender: Gender = kwargs.get("pet_gender")
        if "pet_size" in kwargs:
            self.pet_size: int = kwargs.get("pet_size")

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
            self._pet_name,
            self._pet_type,
            self._pet_gender,
            self._pet_size,
            self._description,
            self._create_time,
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
            "pet_name",
            "pet_type",
            "pet_gender",
            "pet_size",
            "description",
            "create_time",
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
    def pet_name(self) -> str:
        return self._pet_name

    @pet_name.setter
    def pet_name(self, name: str):
        if not isinstance(name, str):
            raise TypeError("Input name is invalid.")
        self._pet_name = name

    @property
    def pet_type(self) -> PetType:
        if self._pet_type is None:
            return None
        return PetType(self._pet_type)

    @pet_type.setter
    def pet_type(self, t: Union[int, PetType]):
        if isinstance(t, int):
            # If type is not existed, raise ValueError
            t = PetType(t)
        elif not isinstance(t, PetType):
            raise TypeError("Input type is invalid.")
        self._pet_type = t.value

    @property
    def pet_gender(self) -> Gender:
        if self._pet_gender is None:
            return None
        return Gender(self._pet_gender)

    @pet_gender.setter
    def pet_gender(self, gender: Union[Gender, bool]):
        if isinstance(gender, int):
            # If gender is not existed, raise ValueError
            gender = Gender(gender)
        elif not isinstance(gender, Gender):
            raise TypeError("Input gender is invalid.")
        self._pet_gender = gender.value

    @property
    def pet_size(self) -> PetSize:
        if self._pet_size is None:
            return None
        return PetSize(self._pet_size)

    @pet_size.setter
    def pet_size(self, size: Union[int, PetSize]):
        if isinstance(size, int):
            # If type is not existed, raise ValueError
            size = PetSize(size)
        elif not isinstance(size, PetSize):
            raise TypeError("Input size is not invalid.")
        self._pet_size = size.value

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, des: str):
        if not isinstance(des, str):
            raise TypeError("Input des is invalid.")
        self._description = des

    @property
    def create_time(self) -> datetime:
        if self._create_time is None:
            return None
        return datetime.strptime(self._create_time, self.DATETIME_FORMAT)

    @create_time.setter
    def create_time(self, t: Union[str, datetime]):
        if isinstance(t, str):
            # If datetime is not existed, raise ValueError
            t = datetime.strptime(t, self.DATETIME_FORMAT)
        elif not isinstance(t, datetime):
            raise TypeError("Input datetime is not invalid.")
        self._create_time = t.strftime(self.DATETIME_FORMAT)
