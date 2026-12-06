from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_details import EncryptionDetails, EncryptionDetailsDict
from .enums.status_get_cluster_output import StatusGetClusterOutputOrStr
from .multi_region_properties import MultiRegionProperties, MultiRegionPropertiesDict


class GetClusterOutput(SdkBaseModel):
    identifier: str
    """The ID of the retrieved cluster."""

    arn: str
    """The ARN of the retrieved cluster."""

    status: StatusGetClusterOutputOrStr
    """The status of the retrieved cluster."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time of when the cluster was created."""

    deletion_protection_enabled: bool = Field(alias="deletionProtectionEnabled")
    """Whether deletion protection is enabled in this cluster."""

    multi_region_properties: Optional[MultiRegionProperties] = Field(default=UNSET, alias="multiRegionProperties")
    tags: Optional[dict[str, str]] = UNSET
    encryption_details: Optional[EncryptionDetails] = Field(default=UNSET, alias="encryptionDetails")
    endpoint: Optional[str] = UNSET
    """The connection endpoint for the cluster."""


class GetClusterOutputDict(TypedDict):
    identifier: str
    arn: str
    status: StatusGetClusterOutputOrStr
    creation_time: RFC3339DateTime
    deletion_protection_enabled: bool
    multi_region_properties: NotRequired[MultiRegionPropertiesDict]
    tags: NotRequired[dict[str, str]]
    encryption_details: NotRequired[EncryptionDetailsDict]
    endpoint: NotRequired[str]
