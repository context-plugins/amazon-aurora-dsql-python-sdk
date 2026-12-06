from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MultiRegionProperties(SdkBaseModel):
    witness_region: Optional[str] = Field(default=UNSET, alias="witnessRegion")
    """The Region that serves as the witness region for a multi-Region cluster. The witness Region helps maintain
    cluster consistency and quorum."""

    clusters: Optional[list[str]] = UNSET
    """The set of peered clusters that form the multi-Region cluster configuration. Each peered cluster represents a
    database instance in a different Region."""


class MultiRegionPropertiesDict(TypedDict):
    witness_region: NotRequired[str]
    clusters: NotRequired[list[str]]
