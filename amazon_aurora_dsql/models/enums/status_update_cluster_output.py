from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateClusterOutput(str, Enum):
    """The status of the updated cluster."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    IDLE = "IDLE"
    INACTIVE = "INACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    DELETED = "DELETED"
    FAILED = "FAILED"
    PENDING_SETUP = "PENDING_SETUP"
    PENDING_DELETE = "PENDING_DELETE"

    __str__ = str.__str__


StatusUpdateClusterOutputOrStr: TypeAlias = Annotated[
    StatusUpdateClusterOutput | str, open_enum_validator(StatusUpdateClusterOutput)
]
