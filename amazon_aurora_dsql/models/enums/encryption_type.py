from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionType(str, Enum):
    """The type of encryption that protects the data on your cluster."""

    AWS_OWNED_KMS_KEY = "AWS_OWNED_KMS_KEY"
    CUSTOMER_MANAGED_KMS_KEY = "CUSTOMER_MANAGED_KMS_KEY"

    __str__ = str.__str__


EncryptionTypeOrStr: TypeAlias = Annotated[EncryptionType | str, open_enum_validator(EncryptionType)]
