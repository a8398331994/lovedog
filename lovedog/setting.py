import json


class Setting:
    def __init__(self, config: dict = None):
        """_summary_"""
        self._db_path = "database"
        self._db_name = "lovedog.db"

        if config is not None:
            self._init_setting(config)

    def _init_setting(self, config: dict):
        """_summary_

        Args:
            config (dict): _description_
        """
