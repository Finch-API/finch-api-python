# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

from ..._types import SequenceNotStr
from .benefit_type import BenefitType
from .benefit_frequency import BenefitFrequency

__all__ = ["BenefitCreateParams", "CompanyContribution", "CompanyContributionTier"]


class BenefitCreateParams(TypedDict, total=False):
    entity_ids: SequenceNotStr[str]
    """The entity IDs to specify which entities' data to access.

    Provide exactly one entity ID per request; a maximum of one is accepted.
    Required when the connection has more than one entity — omitting it returns a
    `400` `invalid_request_error`. Optional for single-entity connections.
    """

    company_contribution: Optional[CompanyContribution]
    """The company match for this benefit."""

    description: str
    """Name of the benefit as it appears in the provider and pay statements.

    Recommend limiting this to <30 characters due to limitations in specific
    providers (e.g. Justworks).
    """

    frequency: Optional[BenefitFrequency]
    """The frequency of the benefit deduction/contribution."""

    type: Optional[BenefitType]
    """Type of benefit."""


class CompanyContributionTier(TypedDict, total=False):
    match: Required[int]

    threshold: Required[int]


class CompanyContribution(TypedDict, total=False):
    """The company match for this benefit."""

    type: Required[Literal["match", "percent"]]
    """Company match type.

    Supported values: "match" (a formula with tiers) or "percent" (a flat percent of
    pay).
    """

    amount: int
    """Percent of pay in basis points, where 100 = 1%.

    Required when type=percent. Not used for type=match.
    """

    tiers: Iterable[CompanyContributionTier]
    """Required when type=match. Not used for type=percent."""
