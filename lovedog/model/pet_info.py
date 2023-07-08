from __future__ import annotations
from typing import Union
from uuid import UUID, uuid1
from datetime import datetime
from lovedog.utils.enumeration import Gender, PetType, PetSize, PetFixed


class PetInfo:
    def __init__(self, kwargs: dict = None):
        self._uuid = None
        self._customer_id = None
        self._name = None
        self._breed = None
        self._gender = None
        self._age = None
        self._fixed = None
        self._type = None
        self._description = None
        self._timestamp = None

        # If input kwargs is not dict, use empty dict to instead of
        if not isinstance(kwargs, dict):
            kwargs = dict()

        self.uuid: UUID = kwargs.get("uuid", uuid1())
        self.description: str = kwargs.get("description", "")
        self.timestamp: int = kwargs.get("timestamp", datetime.now())

        if "customer_id" in kwargs:
            self.customer_id: str = kwargs.get("customer_id")
        if "name" in kwargs:
            self.name: str = kwargs.get("name")
        if "breed" in kwargs:
            self.breed: str = kwargs.get("breed")
        if "gender" in kwargs:
            self.gender: Gender = kwargs.get("gender")
        if "age" in kwargs:
            self.age: int = kwargs.get("age")
        if "fixed" in kwargs:
            self.fixed: PetFixed = kwargs.get("fixed")
        if "type" in kwargs:
            self.type: PetType = kwargs.get("type")

    def values(self) -> list:
        """_summary_

        Returns:
            list: _description_
        """
        return [
            self._uuid,
            self._customer_id,
            self._name,
            self._breed,
            self._gender,
            self._age,
            self._fixed,
            self._type,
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
            "name",
            "breed",
            "gender",
            "age",
            "fixed",
            "type",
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
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, name: str):
        if not isinstance(name, str):
            raise TypeError("Input name is invalid.")
        self._name = name

    @property
    def breed(self) -> str:
        return self._breed

    @breed.setter
    def breed(self, b: str):
        if not isinstance(b, str):
            raise TypeError("Input breed is invalid.")
        self._breed = b

    @property
    def gender(self) -> Gender:
        if self._gender is None:
            return None
        return Gender(self._gender)

    @gender.setter
    def gender(self, gender: Union[Gender, bool]):
        if isinstance(gender, int):
            # If gender is not existed, raise ValueError
            gender = Gender(gender)
        elif not isinstance(gender, Gender):
            raise TypeError("Input gender is invalid.")
        self._gender = gender.value

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, age: int):
        if not isinstance(age, int):
            raise TypeError("Input age is invalid.")
        self._age = age

    @property
    def fixed(self) -> PetFixed:
        if self._fixed is None:
            return None
        return PetFixed(self._fixed)

    @fixed.setter
    def fixed(self, fixed: Union[PetFixed, int]):
        if isinstance(fixed, int):
            # If fixed is not existed, raise ValueError
            fixed = PetFixed(fixed)
        elif not isinstance(fixed, PetFixed):
            raise TypeError("Input fixed is invalid.")
        self._fixed = fixed.value

    @property
    def type(self) -> PetType:
        if self._type is None:
            return None
        return PetType(self._type)

    @type.setter
    def type(self, t: Union[int, PetType]):
        if isinstance(t, int):
            # If type is not existed, raise ValueError
            t = PetType(t)
        elif not isinstance(t, PetType):
            raise TypeError("Input type is invalid.")
        self._type = t.value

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
