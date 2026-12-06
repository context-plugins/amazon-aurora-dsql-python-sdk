from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteClusterOutput(str, Enum):
    """The status of the cluster."""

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


StatusDeleteClusterOutputOrStr: TypeAlias = Annotated[
    StatusDeleteClusterOutput | str, open_enum_validator(StatusDeleteClusterOutput)
]
