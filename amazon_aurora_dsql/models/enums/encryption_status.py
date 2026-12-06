from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionStatus(str, Enum):
    """The status of encryption for the cluster."""

    ENABLED = "ENABLED"
    UPDATING = "UPDATING"
    KMS_KEY_INACCESSIBLE = "KMS_KEY_INACCESSIBLE"
    ENABLING = "ENABLING"

    __str__ = str.__str__


EncryptionStatusOrStr: TypeAlias = Annotated[EncryptionStatus | str, open_enum_validator(EncryptionStatus)]
