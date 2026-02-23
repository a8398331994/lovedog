from typing import Union


def to_sqlite_str(input: Union[str, int, None], suffix: str = None) -> str:
    """_summary_

    Args:
        input (Union[str, int]): _description_

    Returns:
        Union[str, int]: _description_
    """
    _suffix = suffix if suffix else ""

    if input is None:
        return "NULL"
    if isinstance(input, int):
        return f"{input}{_suffix}"
    if isinstance(input, str):
        return f"'{input}{_suffix}'"