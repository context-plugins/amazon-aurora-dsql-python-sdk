from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Error(str, Enum):
    """The error code for the stream failure."""

    KINESIS_THROUGHPUT_EXCEEDED = "KINESIS_THROUGHPUT_EXCEEDED"
    KINESIS_STREAM_NOT_FOUND = "KINESIS_STREAM_NOT_FOUND"
    ROLE_ACCESS_DENIED = "ROLE_ACCESS_DENIED"
    KINESIS_ACCESS_DENIED = "KINESIS_ACCESS_DENIED"
    KINESIS_KMS_ACCESS_DENIED = "KINESIS_KMS_ACCESS_DENIED"
    KINESIS_OVERSIZE_RECORD = "KINESIS_OVERSIZE_RECORD"
    CLUSTER_CMK_INACCESSIBLE = "CLUSTER_CMK_INACCESSIBLE"
    INTERNAL_ERROR = "INTERNAL_ERROR"

    __str__ = str.__str__


ErrorOrStr: TypeAlias = Annotated[Error | str, open_enum_validator(Error)]
