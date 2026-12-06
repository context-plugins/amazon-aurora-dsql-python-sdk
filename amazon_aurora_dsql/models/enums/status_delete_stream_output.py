from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteStreamOutput(str, Enum):
    """The status of the stream."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    DELETED = "DELETED"
    FAILED = "FAILED"
    IMPAIRED = "IMPAIRED"

    __str__ = str.__str__


StatusDeleteStreamOutputOrStr: TypeAlias = Annotated[
    StatusDeleteStreamOutput | str, open_enum_validator(StatusDeleteStreamOutput)
]
