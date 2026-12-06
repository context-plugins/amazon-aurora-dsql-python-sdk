from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetVpcEndpointServiceNameOutput(SdkBaseModel):
    service_name: str = Field(alias="serviceName")
    """The VPC endpoint service name."""

    cluster_vpc_endpoint: Optional[str] = Field(default=UNSET, alias="clusterVpcEndpoint")
    """The VPC connection endpoint for the cluster."""


class GetVpcEndpointServiceNameOutputDict(TypedDict):
    service_name: str
    cluster_vpc_endpoint: NotRequired[str]
