from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .multi_region_properties import MultiRegionProperties, MultiRegionPropertiesDict


class ClusterRequest(SdkBaseModel):
    deletion_protection_enabled: Optional[bool] = Field(default=UNSET, alias="deletionProtectionEnabled")
    """If enabled, you can't delete your cluster. You must first disable this property before you can delete your
    cluster."""

    kms_encryption_key: Optional[str] = Field(default=UNSET, alias="kmsEncryptionKey")
    """The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an
    existing key or have Amazon Web Services create a default key for you."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key and value pairs to use to tag your cluster."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully, the subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the Amazon Web Services SDK
    automatically generates one."""

    multi_region_properties: Optional[MultiRegionProperties] = Field(default=UNSET, alias="multiRegionProperties")
    policy: Optional[str] = UNSET
    """An optional resource-based policy document in JSON format that defines access permissions for the cluster."""

    bypass_policy_lockout_safety_check: Optional[bool] = Field(default=UNSET, alias="bypassPolicyLockoutSafetyCheck")
    """An optional field that controls whether to bypass the lockout prevention check. When set to true, this parameter
    allows you to apply a policy that might lock you out of the cluster. Use with caution."""


class ClusterRequestDict(TypedDict):
    deletion_protection_enabled: NotRequired[bool]
    kms_encryption_key: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
    multi_region_properties: NotRequired[MultiRegionPropertiesDict]
    policy: NotRequired[str]
    bypass_policy_lockout_safety_check: NotRequired[bool]
