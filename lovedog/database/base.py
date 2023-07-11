from abc import abstractmethod
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.model.pet_info import PetInfo
from lovedog.database.cursor.base import (
    CustomerInfoCursor,
    ConsumptionInfoCursor,
    PetInfoCursor,
)
from typing import Any
import logging


class LoveDogDB:
    logger = logging.getLogger("LoveDogDB")

    @abstractmethod
    def connect(self):
        """_summary_"""

    @abstractmethod
    def disconnect(self):
        """_summary_"""

    @abstractmethod
    def execute(self, *args, **kwargs) -> Any:
        """_summary_"""

    @abstractmethod
    def find_customer_info(self, query: dict, **kwargs) -> CustomerInfoCursor:
        """_summary_

        Args:
            query (dict): _description_

        Returns:
            CustomerInfoCursor: _description_
        """

    @abstractmethod
    def insert_customer_info(self, insert_customer_info: CustomerInfo, **kwargs) -> int:
        """_summary_

        Args:
            insert_customer_info (CustomerInfo): _description_

        Returns:
            int: _description_
        """

    @abstractmethod
    def update_customer_info(
        self,
        query: dict = {},
        updated: dict = {},
        updated_customer_info: CustomerInfo = None,
        **kwargs
    ) -> int:
        """_summary_

        Note:
            This implementation should not update customer uuid property

        Args:
            query (dict): _description_
            updated_customer_info (CustomerInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """

    @abstractmethod
    def delete_customer_info(
        self, query: dict = {}, delete_customer_info: CustomerInfo = None, **kwargs
    ) -> int:
        """_summary_

        Args:
            query (dict): _description_
            delete_customer_info (CustomerInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """

    @abstractmethod
    def find_pet_info(
        self, query: dict = dict(), customer_info: CustomerInfo = None, **kwargs
    ) -> PetInfoCursor:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to dict().
            customer_info (CustomerInfo, optional): _description_. Defaults to None.

        Returns:
            PetInfoCursor: _description_
        """

    @abstractmethod
    def insert_pet_info(self, pet_info: PetInfo, **kwargs) -> int:
        """_summary_

        Args:
            pet_info (PetInfo): _description_

        Returns:
            int: _description_
        """

    @abstractmethod
    def update_pet_info(
        self, query: dict = {}, updated: dict = {}, pet_info: PetInfo = None, **kwargs
    ) -> int:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to {}.
            updated (dict, optional): _description_. Defaults to {}.
            pet_info (PetInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """

    @abstractmethod
    def delete_pet_info(
        self, query: dict = {}, pet_info: PetInfo = None, **kwargs
    ) -> int:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to {}.
            pet_info (PetInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """

    @abstractmethod
    def find_consumption_detail(
        self, query: dict = dict(), customer_info: CustomerInfo = None, **kwargs
    ) -> ConsumptionInfoCursor:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to dict().
            customer_info (CustomerInfo, optional): _description_. Defaults to None.

        Returns:
            ConsumptionInfoCursor: _description_
        """

    @abstractmethod
    def insert_consumption_detail(
        self, consumption_info: ConsumptionInfo, **kwargs
    ) -> int:
        """_summary_

        Args:
            consumption_info (ConsumptionInfo): _description_

        Returns:
            int: _description_
        """

    @abstractmethod
    def update_consumption_detail(
        self,
        query: dict = {},
        updated: dict = {},
        consumption_info: ConsumptionInfo = None,
        **kwargs
    ) -> int:
        """_summary_"""

    @abstractmethod
    def delete_consumption_detail(
        self, query: dict = {}, consumption_info: ConsumptionInfo = None, **kwargs
    ) -> int:
        """_summary_"""
