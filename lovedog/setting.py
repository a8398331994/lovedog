import json
import datetime


class Setting:
    DATETIME_FORMAT = "%Y%m%d"

    def __init__(self, config: dict = None):
        """_summary_"""
        self._config_path = "database_config.json"
        if config is None:
            config = dict()
        self._init_setting(config)

    def _init_setting(self, config: dict):
        """_summary_

        Args:
            config (dict): _description_
        """
        self.db_path = config.get("db_path", "database")
        self.db_name = config.get("db_name", "lovedog.db")
        self.db_backup_max_cnt = config.get("db_backup_max_cnt", 5)
        self.db_backup_frequency_day = config.get("db_backup_frequency_day", 7)
        self.db_previous_backup_time = config.get(
            "db_previous_backup_time",
            datetime.datetime.now().strftime(self.DATETIME_FORMAT),
        )

    def load(self, config_path: str):
        """_summary_

        Args:
            config_path (str): _description_
        """
        with open(config_path, "r", encoding="utf-8") as f:
            self._init_setting(json.loads(f.read()))
        self.config_path = config_path

    def dumps(self) -> str:
        """_summary_

        Returns:
            str: _description_
        """
        return json.dumps(self.__dict__)

    def dump(self):
        """_summary_"""
        with open(self._config_path, "w", encoding="utf-8") as f:
            f.write(self.dumps())

    @property
    def config_path(self) -> str:
        return self._config_path

    @config_path.setter
    def config_path(self, path: str):
        self._config_path = path
