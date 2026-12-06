from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_delete_cluster_output import StatusDeleteClusterOutputOrStr


class DeleteClusterOutput(SdkBaseModel):
    identifier: str
    """The ID of the deleted cluster."""

    arn: str
    """The ARN of the deleted cluster."""

    status: StatusDeleteClusterOutputOrStr
    """The status of the cluster."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time of when the cluster was created."""


class DeleteClusterOutputDict(TypedDict):
    identifier: str
    arn: str
    status: StatusDeleteClusterOutputOrStr
    creation_time: RFC3339DateTime
