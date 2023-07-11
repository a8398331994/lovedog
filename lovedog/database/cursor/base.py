from lovedog.model.customer_info import CustomerInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.model.pet_info import PetInfo
from abc import abstractmethod
from typing import Any, Iterable


class Cursor:
    @abstractmethod
    def __init__(self, cursor=None, *args, **kwargs):
        """_summary_

        Args:
            cursor (_type_, optional): _description_. Defaults to None.

        Returns:
            _type_: _description_
        """

    @abstractmethod
    def __iter__(self) -> Iterable[Any]:
        pass

    @abstractmethod
    def __len__(self) -> int:
        pass

    @abstractmethod
    def to_list(self) -> list:
        pass

    @property
    def base_cursor(self) -> Any:
        return self._base_cursor

    @base_cursor.setter
    def base_cursor(self, cursor: Any):
        self._base_cursor = cursor


class CustomerInfoCursor(Cursor):
    @abstractmethod
    def __iter__(self) -> Iterable[CustomerInfo]:
        pass


class PetInfoCursor(Cursor):
    @abstractmethod
    def __iter__(self) -> Iterable[PetInfo]:
        pass


class ConsumptionInfoCursor(Cursor):
    @abstractmethod
    def __iter__(self) -> Iterable[ConsumptionInfo]:
        pass
