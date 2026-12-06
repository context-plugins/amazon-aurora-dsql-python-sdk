from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .multi_region_properties import MultiRegionProperties, MultiRegionPropertiesDict


class ClusterRequestUpdateCluster(SdkBaseModel):
    deletion_protection_enabled: Optional[bool] = Field(default=UNSET, alias="deletionProtectionEnabled")
    """Specifies whether to enable deletion protection in your cluster."""

    kms_encryption_key: Optional[str] = Field(default=UNSET, alias="kmsEncryptionKey")
    """The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an
    existing key or have Amazon Web Services create a default key for you. To switch to the key owned by Amazon Web
    Services, specify the reserved value AWS_OWNED_KMS_KEY."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully. The subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the Amazon Web Services SDK
    automatically generates one."""

    multi_region_properties: Optional[MultiRegionProperties] = Field(default=UNSET, alias="multiRegionProperties")


class ClusterRequestUpdateClusterDict(TypedDict):
    deletion_protection_enabled: NotRequired[bool]
    kms_encryption_key: NotRequired[str]
    client_token: NotRequired[str]
    multi_region_properties: NotRequired[MultiRegionPropertiesDict]
