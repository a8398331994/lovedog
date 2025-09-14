from typing import Union


def to_sqlite_str(input: Union[str, int, None]) -> Union[str, int]:
    """_summary_

    Args:
        input (Union[str, int]): _description_

    Returns:
        Union[str, int]: _description_
    """
    if input is None:
        return f"NULL"
    if isinstance(input, int):
        return f"{input}"
    if isinstance(input, str):
        return f"'{input}'"