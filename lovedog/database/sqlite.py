from lovedog.database.base import LoveDogDB
import sqlite3
import os
import logging

from lovedog.database.cursor.sqlite import (
    CustomerInfoSqliteCursor,
    ConsumptionInfoSqliteCursor,
    PetInfoSqliteCursor,
)
from lovedog.model.customer_info import CustomerInfo
from lovedog.model.consumption_info import ConsumptionInfo
from lovedog.model.pet_info import PetInfo
from lovedog.utils.utility import to_sqlite_str


class LoveDogSqliteDB(LoveDogDB):
    CUSTOMER_INFO_TABLE_NAME = "CUSTOMER_INFO"
    PET_INFO_TABLE_NAME = "PET_INFO"
    CONSUMPTION_INFO_TABLE_NAME = "CONSUMPTION_INFO"

    def __init__(self, database_path: str):
        self._db_path = database_path
        self._connection = None

    def connect(self):
        """_summary_"""
        find_database = True
        if not os.path.exists(self._db_path):
            self.logger.info(f"Can't find database in:{self._db_path}.")
            find_database = False

        try:
            self._connection = sqlite3.connect(self._db_path)
            self.logger.info("Connect to sqlite database.")
            if not find_database:
                self._create_table()
            else:
                self._update_column_field()
        # Can't find database, create new one
        except sqlite3.Error as e:
            print(e)

    def disconnect(self):
        """_summary_"""
        self.logger.info("Disconnect sqlite database.")
        if self._connection is not None:
            self._connection.close()

    def execute(self, *args, **kwargs):
        """_summary_"""
        request = kwargs.get("request", None)

        if (request is not None) and (isinstance(request, str)):
            cursor = self._connection.execute(request)
            return cursor
        return None

    def find_customer_info(self, query: dict, **kwargs) -> CustomerInfoSqliteCursor:
        """_summary_

        Args:
            query (dict): _description_

        Returns:
            CustomerInfoSqliteCursor: _description_
        """
        _prefix_matching = False
        if "prefix_matching" in kwargs:
            _prefix_matching = kwargs["prefix_matching"]

        sqlite_select_request = f"""SELECT * FROM {self.CUSTOMER_INFO_TABLE_NAME}"""
        query_condition = ""
        if len(query) > 0:
            query_condition += " WHERE"
            for idx, (key, val) in enumerate(query.items()):
                condition = ""
                if idx != 0:
                    condition += " AND"
                if _prefix_matching:
                    condition += f" {str(key)} LIKE {to_sqlite_str(val, '%')}"
                else:
                    condition += f" {str(key)} = {to_sqlite_str(val)}"
                query_condition += condition

        sqlite_select_request += query_condition
        sqlite_select_cnt_request = sqlite_select_request.replace(
            "SELECT *", "SELECT count(*)"
        )
        self.logger.debug(f"Select data request:{sqlite_select_request}")
        self.logger.debug(f"Select data cnt request:{sqlite_select_cnt_request}")
        cursor = self._connection.execute(sqlite_select_request)
        cnt = self._connection.execute(sqlite_select_cnt_request).fetchone()[0]

        return CustomerInfoSqliteCursor(cursor, data_cnt=cnt)

    def insert_customer_info(self, insert_customer_info: CustomerInfo, **kwargs) -> int:
        """_summary_

        Args:
            insert_customer_info (CustomerInfo): _description_

        Returns:
            int: _description_
        """
        sqlite_insert_request = f"""INSERT INTO {self.CUSTOMER_INFO_TABLE_NAME}"""
        keys = insert_customer_info.keys()
        values = insert_customer_info.values()

        sqlite_insert_request += f" ({','.join(keys)})"

        insert_values = ""
        for val in values:
            insert_values += f"{to_sqlite_str(val)},"

        # Take off last extra char
        insert_values = insert_values[:-1]

        sqlite_insert_request += f" VALUES ({insert_values})"
        self.logger.debug(f"Insert data request:{sqlite_insert_request}")

        cursor = self._connection.execute(sqlite_insert_request)
        self._connection.commit()

        return cursor.rowcount

    def delete_customer_info(
        self, query: dict = dict(), delete_customer_info: CustomerInfo = None, **kwargs
    ) -> int:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to dict().
            delete_customer_info (CustomerInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """ """ """
        sqlite_delete_request = f"""DELETE FROM {self.CUSTOMER_INFO_TABLE_NAME} WHERE"""

        if delete_customer_info is not None:
            sqlite_delete_request += (
                f" uuid = {to_sqlite_str(delete_customer_info.uuid)}"
            )
        elif query:
            for idx, (key, val) in enumerate(query.items()):
                condition = ""
                if idx != 0:
                    condition += " AND"
                condition += f" {str(key)} = {to_sqlite_str(val)}"
                sqlite_delete_request += condition
        else:
            return

        self.logger.debug(f"Delete data request:{sqlite_delete_request}")
        cursor = self._connection.execute(sqlite_delete_request)
        self._connection.commit()

        return cursor.rowcount

    def update_customer_info(
        self,
        query: dict = dict(),
        updated: dict = dict(),
        updated_customer_info: CustomerInfo = None,
        **kwargs,
    ) -> int:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to dict().
            updated (dict, optional): _description_. Defaults to dict().
            updated_customer_info (CustomerInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """
        sqlite_update_request = f"""UPDATE {self.CUSTOMER_INFO_TABLE_NAME} SET """
        if updated_customer_info is not None:
            updated_command = ""

            # Get property except uuid
            keys = updated_customer_info.keys()
            vals = updated_customer_info.values()
            for key, val in zip(keys[1:], vals[1:]):
                updated_command += f"{key} = {to_sqlite_str(val)},"

            updated_command = updated_command[:-1]
            sqlite_update_request += updated_command

            query_command = f" WHERE {keys[0]} = {to_sqlite_str(vals[0])}"
            sqlite_update_request += query_command

        elif query and updated:
            self.logger.info("Not supported yet.")
        else:
            return

        self.logger.debug(f"Update data request:{sqlite_update_request}")
        cursor = self._connection.execute(sqlite_update_request)
        self._connection.commit()

        return cursor.rowcount

    def find_pet_info(
        self, query: dict = dict(), customer_info: CustomerInfo = None, **kwargs
    ) -> PetInfoSqliteCursor:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to dict().
            customer_info (CustomerInfo, optional): _description_. Defaults to None.

        Returns:
            PetInfoSqliteCursor: _description_
        """
        _prefix_matching = False
        if "prefix_matching" in kwargs:
            _prefix_matching = kwargs["prefix_matching"]

        sqlite_select_request = f"""SELECT * FROM {self.PET_INFO_TABLE_NAME}"""
        query_condition = ""
        if customer_info is not None:
            query_condition = (
                f" WHERE customer_id = {to_sqlite_str(customer_info.uuid)}"
            )
        elif query:
            query_condition = " WHERE"
            for idx, (key, val) in enumerate(query.items()):
                condition = ""
                if idx != 0:
                    condition += " AND"
                if _prefix_matching:
                    condition += f" {str(key)} LIKE {to_sqlite_str(val, '%')}"
                else:
                    condition += f" {str(key)} = {to_sqlite_str(val)}"
                query_condition += condition
        else:
            return

        sqlite_select_request += query_condition
        self.logger.debug(f"Select data request:{sqlite_select_request}")
        cursor = self._connection.execute(sqlite_select_request)

        return PetInfoSqliteCursor(cursor)

    def insert_pet_info(self, pet_info: PetInfo, **kwargs) -> int:
        """_summary_

        Args:
            pet_info (PetInfo): _description_

        Returns:
            int: _description_
        """
        sqlite_insert_request = f"""INSERT INTO {self.PET_INFO_TABLE_NAME}"""
        keys = pet_info.keys()
        values = pet_info.values()

        sqlite_insert_request += f" ({','.join(keys)})"

        insert_values = ""
        for val in values:
            insert_values += f"{to_sqlite_str(val)},"

        # Take off last extra char
        insert_values = insert_values[:-1]

        sqlite_insert_request += f" VALUES ({insert_values})"
        self.logger.debug(f"Insert data request:{sqlite_insert_request}")

        cursor = self._connection.execute(sqlite_insert_request)
        self._connection.commit()

        return cursor.rowcount

    def update_pet_info(
        self, query: dict = ..., updated: dict = ..., pet_info: PetInfo = None, **kwargs
    ) -> int:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to ....
            updated (dict, optional): _description_. Defaults to ....
            pet_info (PetInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """
        sqlite_update_request = f"""UPDATE {self.PET_INFO_TABLE_NAME} SET """
        if pet_info is not None:
            updated_command = ""

            # Get property except uuid
            keys = pet_info.keys()
            vals = pet_info.values()
            for key, val in zip(keys[1:], vals[1:]):
                updated_command += f"{key} = {to_sqlite_str(val)},"

            updated_command = updated_command[:-1]
            sqlite_update_request += updated_command

            query_command = f" WHERE {keys[0]} = {to_sqlite_str(vals[0])}"
            sqlite_update_request += query_command

        elif query and updated:
            self.logger.info("Not supported yet.")
        else:
            return

        self.logger.debug(f"Update data request:{sqlite_update_request}")
        cursor = self._connection.execute(sqlite_update_request)
        self._connection.commit()

        return cursor.rowcount

    def delete_pet_info(
        self, query: dict = ..., pet_info: PetInfo = None, **kwargs
    ) -> int:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to ....
            pet_info (PetInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """
        sqlite_delete_request = f"""DELETE FROM {self.PET_INFO_TABLE_NAME} WHERE"""

        if pet_info is not None:
            sqlite_delete_request += f" uuid = {to_sqlite_str(pet_info.uuid)}"
        elif query:
            for idx, (key, val) in enumerate(query.items()):
                condition = ""
                if idx != 0:
                    condition += " AND"
                condition += f" {str(key)} = {to_sqlite_str(val)}"
                sqlite_delete_request += condition
        else:
            return

        self.logger.debug(f"Delete data request:{sqlite_delete_request}")
        cursor = self._connection.execute(sqlite_delete_request)
        self._connection.commit()

        return cursor.rowcount

    def find_consumption_detail(
        self, query: dict = dict(), customer_info: CustomerInfo = None, **kwargs
    ):
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to dict().
            customer_info (CustomerInfo, optional): _description_. Defaults to None.

        Returns:
            _type_: _description_
        """
        sqlite_select_request = f"""SELECT * FROM {self.CONSUMPTION_INFO_TABLE_NAME}"""
        query_condition = ""
        if customer_info is not None:
            query_condition = (
                f" WHERE customer_id = {to_sqlite_str(customer_info.uuid)}"
            )
        elif query:
            query_condition = " WHERE"
            for idx, (key, val) in enumerate(query.items()):
                condition = ""
                if idx != 0:
                    condition += " AND"
                condition += f" {str(key)} = {to_sqlite_str(val)}"
                query_condition += condition
        else:
            return

        sqlite_select_request += query_condition
        self.logger.debug(f"Select data request:{sqlite_select_request}")
        cursor = self._connection.execute(sqlite_select_request)

        return ConsumptionInfoSqliteCursor(cursor)

    def insert_consumption_detail(
        self, consumption_info: ConsumptionInfo, **kwargs
    ) -> int:
        """_summary_

        Args:
            consumption_info (ConsumptionInfo): _description_

        Returns:
            int: _description_
        """
        sqlite_insert_request = f"""INSERT INTO {self.CONSUMPTION_INFO_TABLE_NAME}"""
        keys = consumption_info.keys()
        values = consumption_info.values()

        sqlite_insert_request += f" ({','.join(keys)})"

        insert_values = ""
        for val in values:
            insert_values += f"{to_sqlite_str(val)},"

        # Take off last extra char
        insert_values = insert_values[:-1]

        sqlite_insert_request += f" VALUES ({insert_values})"
        self.logger.debug(f"Insert data request:{sqlite_insert_request}")

        cursor = self._connection.execute(sqlite_insert_request)
        self._connection.commit()

        return cursor.rowcount

    def update_consumption_detail(
        self,
        query: dict = {},
        updated: dict = {},
        consumption_info: ConsumptionInfo = None,
        **kwargs,
    ) -> int:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to None.
            updated (dict, optional): _description_. Defaults to None.
            consumption_info (ConsumptionInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """
        sqlite_update_request = f"""UPDATE {self.CONSUMPTION_INFO_TABLE_NAME} SET """
        if consumption_info is not None:
            updated_command = ""

            # Get property except uuid
            keys = consumption_info.keys()
            vals = consumption_info.values()
            for key, val in zip(keys[1:], vals[1:]):
                updated_command += f"{key} = {to_sqlite_str(val)},"

            updated_command = updated_command[:-1]
            sqlite_update_request += updated_command

            query_command = f" WHERE {keys[0]} = {to_sqlite_str(vals[0])}"
            sqlite_update_request += query_command

        elif query and updated:
            self.logger.info("Not supported yet.")
        else:
            return

        self.logger.debug(f"Update data request:{sqlite_update_request}")
        cursor = self._connection.execute(sqlite_update_request)
        self._connection.commit()

        return cursor.rowcount

    def delete_consumption_detail(
        self, query: dict = {}, consumption_info: ConsumptionInfo = None, **kwargs
    ) -> int:
        """_summary_

        Args:
            query (dict, optional): _description_. Defaults to {}.
            consumption_info (ConsumptionInfo, optional): _description_. Defaults to None.

        Returns:
            int: _description_
        """
        sqlite_delete_request = (
            f"""DELETE FROM {self.CONSUMPTION_INFO_TABLE_NAME} WHERE"""
        )

        if consumption_info is not None:
            sqlite_delete_request += f" uuid = {to_sqlite_str(consumption_info.uuid)}"
        elif query:
            for idx, (key, val) in enumerate(query.items()):
                condition = ""
                if idx != 0:
                    condition += " AND"
                condition += f" {str(key)} = {to_sqlite_str(val)}"
                sqlite_delete_request += condition
        else:
            return

        self.logger.debug(f"Delete data request:{sqlite_delete_request}")
        cursor = self._connection.execute(sqlite_delete_request)
        self._connection.commit()

        return cursor.rowcount

    def _create_table(self):
        """_summary_"""
        self.logger.info("Create new table")

        customer_info_header = CustomerInfo.keys()
        cursor = self._connection.cursor()
        cursor.execute(
            f"""CREATE TABLE {self.CUSTOMER_INFO_TABLE_NAME} (
                {customer_info_header[0]}       TEXT PRIMARY KEY    NOT NULL,
                {customer_info_header[1]}       TEXT                NOT NULL,
                {customer_info_header[2]}       TEXT                NOT NULL,
                {customer_info_header[3]}       INT                 NOT NULL,
                {customer_info_header[4]}       TEXT                NOT NULL,
                {customer_info_header[5]}       INT                NOT NULL,
                {customer_info_header[6]}       INT                 NOT NULL
            );"""
        )

        pet_info_header = PetInfo.keys()
        cursor.execute(
            f"""CREATE TABLE {self.PET_INFO_TABLE_NAME} (
                {pet_info_header[0]}       TEXT PRIMARY KEY    NOT NULL,
                {pet_info_header[1]}       TEXT                NOT NULL,
                {pet_info_header[2]}       TEXT                NOT NULL,
                {pet_info_header[3]}       TEXT                NOT NULL,
                {pet_info_header[4]}       INT                 NOT NULL,
                {pet_info_header[5]}       INT                 NOT NULL,
                {pet_info_header[6]}       INT                 NOT NULL,
                {pet_info_header[7]}       INT                 NOT NULL,
                {pet_info_header[8]}       TEXT                NOT NULL,
                {pet_info_header[9]}       INT                 NOT NULL,
                {pet_info_header[10]}      INT                 NOT NULL
            );"""
        )

        consumption_info_header = ConsumptionInfo.keys()
        cursor.execute(
            f"""CREATE TABLE {self.CONSUMPTION_INFO_TABLE_NAME} (
                {consumption_info_header[0]}       TEXT PRIMARY KEY    NOT NULL,
                {consumption_info_header[1]}       TEXT                NOT NULL,
                {consumption_info_header[2]}       INT                 NOT NULL,
                {consumption_info_header[3]}       INT                 NOT NULL,
                {consumption_info_header[4]}       TEXT                        ,
                {consumption_info_header[5]}       INT                 NOT NULL
            );"""
        )

        self._connection.commit()

    def _update_column_field(self):
        """Update the column if sqlite does not have birthday field 
        """
        self.logger.info("Update column field")

        pet_info_header = PetInfo.keys()
        birthday_field_name = pet_info_header[-1]
        birthday_field_existed = self._check_field_exist_in_table(birthday_field_name, self.PET_INFO_TABLE_NAME)

        if not birthday_field_existed:
            self.logger.info("Birthday field needs to be updated.")
            cursor = self._connection.cursor()
            cursor.execute(f"ALTER TABLE {self.PET_INFO_TABLE_NAME} ADD COLUMN {birthday_field_name} INT")


    def _check_field_exist_in_table(self, field_name: str, table_name: str):
        """_summary_

        Args:
            field_name (str): _description_
            table_name (str): _description_

        Returns:
            _type_: _description_
        """
        cursor = self._connection.cursor()

        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = [row[1] for row in cursor.fetchall()]

        return field_name in columns
        
