from enum import Enum


class Gender(Enum):
    MALE = 0
    FEMALE = 1


class PetType(Enum):
    DOG = 0
    CAT = 1


class PetSize(Enum):
    SMALL = 0
    MEDIUM = 1
    LARGE = 2


class PetFixed(Enum):
    FIXED = 0
    NON_FIXED = 1
    UNKNOWN = 2


class DatabaseAction(Enum):
    CREATE = 0
    QUERY = 1
    DELETE = 2
    UPDATE = 3


def change_enum_to_chinese_label(input: Enum) -> str:
    """_summary_

    Args:
        input (Enum): _description_

    Returns:
        str: _description_
    """
    gender_table = {Gender.MALE: "公", Gender.FEMALE: "母"}
    pet_type = {PetType.DOG: "狗", PetType.CAT: "貓"}
    pet_fixed = {
        PetFixed.FIXED: "結紮",
        PetFixed.NON_FIXED: "未結紮",
        PetFixed.UNKNOWN: "未知",
    }

    if isinstance(input, Gender):
        return gender_table[input]
    if isinstance(input, PetType):
        return pet_type[input]
    if isinstance(input, PetFixed):
        return pet_fixed[input]
