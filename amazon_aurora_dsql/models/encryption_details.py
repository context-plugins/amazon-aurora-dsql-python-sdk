from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_status import EncryptionStatusOrStr
from .enums.encryption_type import EncryptionTypeOrStr


class EncryptionDetails(SdkBaseModel):
    encryption_type: EncryptionTypeOrStr = Field(alias="encryptionType")
    """The type of encryption that protects the data on your cluster."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key that encrypts data in the cluster."""

    encryption_status: EncryptionStatusOrStr = Field(alias="encryptionStatus")
    """The status of encryption for the cluster."""


class EncryptionDetailsDict(TypedDict):
    encryption_type: EncryptionTypeOrStr
    kms_key_arn: NotRequired[str]
    encryption_status: EncryptionStatusOrStr
