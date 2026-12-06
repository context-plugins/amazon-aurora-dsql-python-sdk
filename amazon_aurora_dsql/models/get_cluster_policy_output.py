from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetClusterPolicyOutput(SdkBaseModel):
    policy: str
    """The resource-based policy document attached to the cluster, returned as a JSON string."""

    policy_version: str = Field(alias="policyVersion")
    """The version of the policy document. This version number is incremented each time the policy is updated."""


class GetClusterPolicyOutputDict(TypedDict):
    policy: str
    policy_version: str
