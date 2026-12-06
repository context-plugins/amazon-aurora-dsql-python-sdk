from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutClusterPolicyOutput(SdkBaseModel):
    policy_version: str = Field(alias="policyVersion")
    """The version of the policy after it has been updated or created."""


class PutClusterPolicyOutputDict(TypedDict):
    policy_version: str
