from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kinesis_target_definition import KinesisTargetDefinition, KinesisTargetDefinitionDict


class TargetDefinition(SdkBaseModel):
    """Exactly one member is set."""

    kinesis: Optional[KinesisTargetDefinition] = UNSET


class TargetDefinitionDict(TypedDict):
    kinesis: NotRequired[KinesisTargetDefinitionDict]
