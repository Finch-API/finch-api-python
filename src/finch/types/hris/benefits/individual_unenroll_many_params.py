# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from datetime import date
from typing_extensions import Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["IndividualUnenrollManyParams", "Individual"]


class IndividualUnenrollManyParams(TypedDict, total=False):
    entity_ids: SequenceNotStr[str]
    """The entity IDs to specify which entities' data to access.

    Provide exactly one entity ID per request; a maximum of one is accepted.
    Required when the connection has more than one entity — omitting it returns a
    `400` `invalid_request_error`. Optional for single-entity connections.
    """

    individual_ids: SequenceNotStr[str]
    """
    Array of individual_ids to unenroll, without an effective date: each one is
    processed as soon as Finch receives it. To set an effective date, send
    `individuals` instead.
    """

    individuals: Iterable[Individual]
    """Array of individuals to unenroll, each with an optional effective date.

    Sending the same `individual_id` twice with different dates returns 400.
    """


class Individual(TypedDict, total=False):
    individual_id: Required[str]
    """Finch id of the individual to unenroll"""

    effective_date: Annotated[Union[str, date, None], PropertyInfo(format="iso8601")]
    """The date the unenrollment takes effect.

    Missing, null, today or a past date means now. On automated integrations, when
    every individual in the request shares one future date, the unenrollment is held
    until 00:00 UTC on that date. When a request mixes dates, the due-now
    individuals run right away and the future-dated ones become assisted tasks, as
    with enroll; sandbox integrations return 400 instead. On assisted integrations,
    Finch starts work on the effective date. Automated integrations that process
    requests synchronously return 400 for a future date.
    """
