from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClusterPolicyRequest(SdkBaseModel):
    policy: str
    """The resource-based policy document to attach to the cluster. This should be a valid JSON policy document that
    defines permissions and conditions."""

    bypass_policy_lockout_safety_check: Optional[bool] = Field(default=UNSET, alias="bypassPolicyLockoutSafetyCheck")
    """A flag that allows you to bypass the policy lockout safety check. When set to true, this parameter allows you to
    apply a policy that might lock you out of the cluster. Use with caution."""

    expected_policy_version: Optional[str] = Field(default=UNSET, alias="expectedPolicyVersion")
    """The expected version of the current policy. This parameter ensures that you're updating the correct version of
    the policy and helps prevent concurrent modification conflicts."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")


class ClusterPolicyRequestDict(TypedDict):
    policy: str
    bypass_policy_lockout_safety_check: NotRequired[bool]
    expected_policy_version: NotRequired[str]
    client_token: NotRequired[str]
