from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetStreamOutput(str, Enum):
    """The current status of the retrieved stream."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    DELETED = "DELETED"
    FAILED = "FAILED"
    IMPAIRED = "IMPAIRED"

    __str__ = str.__str__


StatusGetStreamOutputOrStr: TypeAlias = Annotated[
    StatusGetStreamOutput | str, open_enum_validator(StatusGetStreamOutput)
]
