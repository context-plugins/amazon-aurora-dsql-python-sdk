from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonAuroraDsqlStreamApi(str, Enum):
    """The status of the created stream."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    DELETED = "DELETED"
    FAILED = "FAILED"
    IMPAIRED = "IMPAIRED"

    __str__ = str.__str__


StatusAmazonAuroraDsqlStreamApiOrStr: TypeAlias = Annotated[
    StatusAmazonAuroraDsqlStreamApi | str, open_enum_validator(StatusAmazonAuroraDsqlStreamApi)
]
