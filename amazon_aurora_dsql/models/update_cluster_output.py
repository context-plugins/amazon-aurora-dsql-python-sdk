from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_update_cluster_output import StatusUpdateClusterOutputOrStr


class UpdateClusterOutput(SdkBaseModel):
    identifier: str
    """The ID of the cluster to update."""

    arn: str
    """The ARN of the updated cluster."""

    status: StatusUpdateClusterOutputOrStr
    """The status of the updated cluster."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time of when the cluster was created."""


class UpdateClusterOutputDict(TypedDict):
    identifier: str
    arn: str
    status: StatusUpdateClusterOutputOrStr
    creation_time: RFC3339DateTime
