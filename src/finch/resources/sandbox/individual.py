# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal

import httpx

from ... import _legacy_response
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from ..._base_client import make_request_options
from ...types.sandbox import individual_update_params
from ...types.location_param import LocationParam
from ...types.sandbox.individual_update_response import IndividualUpdateResponse

__all__ = ["Individual", "AsyncIndividual"]


class Individual(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> IndividualWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Finch-API/finch-api-python#accessing-raw-response-data-eg-headers
        """
        return IndividualWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IndividualWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Finch-API/finch-api-python#with_streaming_response
        """
        return IndividualWithStreamingResponse(self)

    def update(
        self,
        individual_id: str,
        *,
        entity_ids: SequenceNotStr[str] | Omit = omit,
        dob: Optional[str] | Omit = omit,
        emails: Optional[Iterable[individual_update_params.Email]] | Omit = omit,
        encrypted_ssn: Optional[str] | Omit = omit,
        ethnicity: Optional[
            Literal[
                "asian",
                "white",
                "black_or_african_american",
                "native_hawaiian_or_pacific_islander",
                "american_indian_or_alaska_native",
                "hispanic_or_latino",
                "two_or_more_races",
                "decline_to_specify",
            ]
        ]
        | Omit = omit,
        first_name: Optional[str] | Omit = omit,
        gender: Optional[Literal["female", "male", "other", "decline_to_specify"]] | Omit = omit,
        last_name: Optional[str] | Omit = omit,
        marital_status: Optional[Literal["single", "married", "divorced", "widowed", "domestic_partner", "unknown"]]
        | Omit = omit,
        middle_name: Optional[str] | Omit = omit,
        phone_numbers: Optional[Iterable[Optional[individual_update_params.PhoneNumber]]] | Omit = omit,
        preferred_name: Optional[str] | Omit = omit,
        residence: Optional[LocationParam] | Omit = omit,
        ssn: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IndividualUpdateResponse:
        """
        Update sandbox individual

        Args:
          entity_ids: The entity IDs to specify which entities' data to access. Provide exactly one
              entity ID per request; a maximum of one is accepted. Required when the
              connection has more than one entity — omitting it returns a `400`
              `invalid_request_error`. Optional for single-entity connections.

          encrypted_ssn: Social Security Number of the individual in **encrypted** format. This field is
              only available with the `ssn` scope enabled and the
              `options: { include: ['ssn'] }` param set in the body.

          ethnicity: The EEOC-defined ethnicity of the individual.

          first_name: The legal first name of the individual.

          gender: The gender of the individual.

          last_name: The legal last name of the individual.

          marital_status: The employee's marital status, used for beneficiary designation and spousal
              consent workflows.

          middle_name: The legal middle name of the individual.

          preferred_name: The preferred name of the individual.

          residence

          ssn: Social Security Number of the individual. This field is only available with the
              `ssn` scope enabled and the `options: { include: ['ssn'] }` param set in the
              body.
              [Click here to learn more about enabling the SSN field](/developer-resources/Enable-SSN-Field).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not individual_id:
            raise ValueError(f"Expected a non-empty value for `individual_id` but received {individual_id!r}")
        return self._put(
            path_template("/sandbox/individual/{individual_id}", individual_id=individual_id),
            body=maybe_transform(
                {
                    "dob": dob,
                    "emails": emails,
                    "encrypted_ssn": encrypted_ssn,
                    "ethnicity": ethnicity,
                    "first_name": first_name,
                    "gender": gender,
                    "last_name": last_name,
                    "marital_status": marital_status,
                    "middle_name": middle_name,
                    "phone_numbers": phone_numbers,
                    "preferred_name": preferred_name,
                    "residence": residence,
                    "ssn": ssn,
                },
                individual_update_params.IndividualUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"entity_ids": entity_ids}, individual_update_params.IndividualUpdateParams),
                security={"bearer_auth": True},
            ),
            cast_to=IndividualUpdateResponse,
        )


class AsyncIndividual(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncIndividualWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Finch-API/finch-api-python#accessing-raw-response-data-eg-headers
        """
        return AsyncIndividualWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIndividualWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Finch-API/finch-api-python#with_streaming_response
        """
        return AsyncIndividualWithStreamingResponse(self)

    async def update(
        self,
        individual_id: str,
        *,
        entity_ids: SequenceNotStr[str] | Omit = omit,
        dob: Optional[str] | Omit = omit,
        emails: Optional[Iterable[individual_update_params.Email]] | Omit = omit,
        encrypted_ssn: Optional[str] | Omit = omit,
        ethnicity: Optional[
            Literal[
                "asian",
                "white",
                "black_or_african_american",
                "native_hawaiian_or_pacific_islander",
                "american_indian_or_alaska_native",
                "hispanic_or_latino",
                "two_or_more_races",
                "decline_to_specify",
            ]
        ]
        | Omit = omit,
        first_name: Optional[str] | Omit = omit,
        gender: Optional[Literal["female", "male", "other", "decline_to_specify"]] | Omit = omit,
        last_name: Optional[str] | Omit = omit,
        marital_status: Optional[Literal["single", "married", "divorced", "widowed", "domestic_partner", "unknown"]]
        | Omit = omit,
        middle_name: Optional[str] | Omit = omit,
        phone_numbers: Optional[Iterable[Optional[individual_update_params.PhoneNumber]]] | Omit = omit,
        preferred_name: Optional[str] | Omit = omit,
        residence: Optional[LocationParam] | Omit = omit,
        ssn: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IndividualUpdateResponse:
        """
        Update sandbox individual

        Args:
          entity_ids: The entity IDs to specify which entities' data to access. Provide exactly one
              entity ID per request; a maximum of one is accepted. Required when the
              connection has more than one entity — omitting it returns a `400`
              `invalid_request_error`. Optional for single-entity connections.

          encrypted_ssn: Social Security Number of the individual in **encrypted** format. This field is
              only available with the `ssn` scope enabled and the
              `options: { include: ['ssn'] }` param set in the body.

          ethnicity: The EEOC-defined ethnicity of the individual.

          first_name: The legal first name of the individual.

          gender: The gender of the individual.

          last_name: The legal last name of the individual.

          marital_status: The employee's marital status, used for beneficiary designation and spousal
              consent workflows.

          middle_name: The legal middle name of the individual.

          preferred_name: The preferred name of the individual.

          residence

          ssn: Social Security Number of the individual. This field is only available with the
              `ssn` scope enabled and the `options: { include: ['ssn'] }` param set in the
              body.
              [Click here to learn more about enabling the SSN field](/developer-resources/Enable-SSN-Field).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not individual_id:
            raise ValueError(f"Expected a non-empty value for `individual_id` but received {individual_id!r}")
        return await self._put(
            path_template("/sandbox/individual/{individual_id}", individual_id=individual_id),
            body=await async_maybe_transform(
                {
                    "dob": dob,
                    "emails": emails,
                    "encrypted_ssn": encrypted_ssn,
                    "ethnicity": ethnicity,
                    "first_name": first_name,
                    "gender": gender,
                    "last_name": last_name,
                    "marital_status": marital_status,
                    "middle_name": middle_name,
                    "phone_numbers": phone_numbers,
                    "preferred_name": preferred_name,
                    "residence": residence,
                    "ssn": ssn,
                },
                individual_update_params.IndividualUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"entity_ids": entity_ids}, individual_update_params.IndividualUpdateParams
                ),
                security={"bearer_auth": True},
            ),
            cast_to=IndividualUpdateResponse,
        )


class IndividualWithRawResponse:
    def __init__(self, individual: Individual) -> None:
        self._individual = individual

        self.update = _legacy_response.to_raw_response_wrapper(
            individual.update,
        )


class AsyncIndividualWithRawResponse:
    def __init__(self, individual: AsyncIndividual) -> None:
        self._individual = individual

        self.update = _legacy_response.async_to_raw_response_wrapper(
            individual.update,
        )


class IndividualWithStreamingResponse:
    def __init__(self, individual: Individual) -> None:
        self._individual = individual

        self.update = to_streamed_response_wrapper(
            individual.update,
        )


class AsyncIndividualWithStreamingResponse:
    def __init__(self, individual: AsyncIndividual) -> None:
        self._individual = individual

        self.update = async_to_streamed_response_wrapper(
            individual.update,
        )
