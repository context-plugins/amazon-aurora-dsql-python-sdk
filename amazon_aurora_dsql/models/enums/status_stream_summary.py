from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStreamSummary(str, Enum):
    """The current status of the stream."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    DELETED = "DELETED"
    FAILED = "FAILED"
    IMPAIRED = "IMPAIRED"

    __str__ = str.__str__


StatusStreamSummaryOrStr: TypeAlias = Annotated[StatusStreamSummary | str, open_enum_validator(StatusStreamSummary)]
