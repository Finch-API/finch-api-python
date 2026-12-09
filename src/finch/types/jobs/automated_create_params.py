# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from ..._types import SequenceNotStr

__all__ = ["AutomatedCreateParams", "DataSyncAll", "W4FormEmployeeSync", "W4FormEmployeeSyncParams"]


class DataSyncAll(TypedDict, total=False):
    type: Required[Literal["data_sync_all"]]
    """The type of job to start."""

    entity_ids: SequenceNotStr[str]
    """The entity IDs to specify which entities' data to access.

    Provide exactly one entity ID per request; a maximum of one is accepted.
    Required when the connection has more than one entity — omitting it returns a
    `400` `invalid_request_error`. Optional for single-entity connections.
    """


class W4FormEmployeeSync(TypedDict, total=False):
    params: Required[W4FormEmployeeSyncParams]

    type: Required[Literal["w4_form_employee_sync"]]
    """The type of job to start."""

    entity_ids: SequenceNotStr[str]
    """The entity IDs to specify which entities' data to access.

    Provide exactly one entity ID per request; a maximum of one is accepted.
    Required when the connection has more than one entity — omitting it returns a
    `400` `invalid_request_error`. Optional for single-entity connections.
    """


class W4FormEmployeeSyncParams(TypedDict, total=False):
    individual_id: Required[str]
    """The unique ID of the individual for W-4 data sync."""


AutomatedCreateParams: TypeAlias = Union[DataSyncAll, W4FormEmployeeSync]
