# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .benefit_type import BenefitType
from .benefit_frequency import BenefitFrequency

__all__ = ["CompanyBenefit", "CompanyContribution", "CompanyContributionTier"]


class CompanyContributionTier(BaseModel):
    match: int

    threshold: int


class CompanyContribution(BaseModel):
    """The company match for this benefit."""

    type: Literal["match", "percent"]
    """Company match type.

    Supported values: "match" (a formula with tiers) or "percent" (a flat percent of
    pay).
    """

    amount: Optional[int] = None
    """Percent of pay in basis points, where 100 = 1%.

    Required when type=percent. Not used for type=match.
    """

    tiers: Optional[List[CompanyContributionTier]] = None
    """Required when type=match. Not used for type=percent."""


class CompanyBenefit(BaseModel):
    benefit_id: str
    """The id of the benefit."""

    description: Optional[str] = None

    frequency: Optional[BenefitFrequency] = None
    """The frequency of the benefit deduction/contribution."""

    type: Optional[BenefitType] = None
    """Type of benefit."""

    company_contribution: Optional[CompanyContribution] = None
    """The company match for this benefit."""
