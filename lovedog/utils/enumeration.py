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


class DatabaseAction(Enum):
    CREATE = 0
    MODIFY = 1
    DELETE = 2
    UPDATE = 3
