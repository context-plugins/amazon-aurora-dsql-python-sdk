from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClusterSummary(SdkBaseModel):
    identifier: str
    """The ID of the cluster."""

    arn: str
    """The ARN of the cluster."""


class ClusterSummaryDict(TypedDict):
    identifier: str
    arn: str
