# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from ...._types import SequenceNotStr

__all__ = ["ConfigurationUpdateParams"]


class ConfigurationUpdateParams(TypedDict, total=False):
    completion_status: Required[Literal["complete", "reauth_error", "permissions_error", "error"]]

    type: Required[Literal["data_sync_all"]]

    entity_ids: SequenceNotStr[str]
    """The entity IDs to specify which entities' data to access.

    Provide exactly one entity ID per request; a maximum of one is accepted.
    Required when the connection has more than one entity — omitting it returns a
    `400` `invalid_request_error`. Optional for single-entity connections.
    """
