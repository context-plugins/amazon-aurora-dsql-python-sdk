from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_details import EncryptionDetails, EncryptionDetailsDict
from .enums.status import StatusOrStr
from .multi_region_properties import MultiRegionProperties, MultiRegionPropertiesDict


class CreateClusterOutput(SdkBaseModel):
    identifier: str
    """The ID of the created cluster."""

    arn: str
    """The ARN of the created cluster."""

    status: StatusOrStr
    """The status of the created cluster."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time of when created the cluster."""

    multi_region_properties: Optional[MultiRegionProperties] = Field(default=UNSET, alias="multiRegionProperties")
    encryption_details: Optional[EncryptionDetails] = Field(default=UNSET, alias="encryptionDetails")
    deletion_protection_enabled: bool = Field(alias="deletionProtectionEnabled")
    """Whether deletion protection is enabled on this cluster."""

    endpoint: Optional[str] = UNSET
    """The connection endpoint for the created cluster."""


class CreateClusterOutputDict(TypedDict):
    identifier: str
    arn: str
    status: StatusOrStr
    creation_time: RFC3339DateTime
    multi_region_properties: NotRequired[MultiRegionPropertiesDict]
    encryption_details: NotRequired[EncryptionDetailsDict]
    deletion_protection_enabled: bool
    endpoint: NotRequired[str]
