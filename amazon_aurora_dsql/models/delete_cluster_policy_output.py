from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteClusterPolicyOutput(SdkBaseModel):
    policy_version: str = Field(alias="policyVersion")
    """The version of the policy that was deleted."""


class DeleteClusterPolicyOutputDict(TypedDict):
    policy_version: str
