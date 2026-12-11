# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ... import _legacy_response
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from ...types.jobs import manual_retrieve_params
from ..._base_client import make_request_options
from ...types.jobs.manual_async_job import ManualAsyncJob

__all__ = ["Manual", "AsyncManual"]


class Manual(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ManualWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Finch-API/finch-api-python#accessing-raw-response-data-eg-headers
        """
        return ManualWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ManualWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Finch-API/finch-api-python#with_streaming_response
        """
        return ManualWithStreamingResponse(self)

    def retrieve(
        self,
        job_id: str,
        *,
        entity_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManualAsyncJob:
        """Check the status and outcome of a job by `job_id`.

        This includes all deductions
        jobs including those for both automated and assisted integrations. `finch_code`
        is not only for errors. A successful individual result (`201` or `200`) may
        include `finch_code: pending_employer_approval` when the payroll system may
        still require an admin to approve the deduction change. The job `status` stays
        `complete`. Finch does not send a later confirmation. To confirm the change took
        effect, read the enrollment back until it matches the requested change.

        Args:
          entity_ids: The entity IDs to specify which entities' data to access. Provide exactly one
              entity ID per request; a maximum of one is accepted. Required when the
              connection has more than one entity — omitting it returns a `400`
              `invalid_request_error`. Optional for single-entity connections.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return self._get(
            path_template("/jobs/manual/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"entity_ids": entity_ids}, manual_retrieve_params.ManualRetrieveParams),
                security={"bearer_auth": True},
            ),
            cast_to=ManualAsyncJob,
        )


class AsyncManual(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncManualWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Finch-API/finch-api-python#accessing-raw-response-data-eg-headers
        """
        return AsyncManualWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncManualWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Finch-API/finch-api-python#with_streaming_response
        """
        return AsyncManualWithStreamingResponse(self)

    async def retrieve(
        self,
        job_id: str,
        *,
        entity_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ManualAsyncJob:
        """Check the status and outcome of a job by `job_id`.

        This includes all deductions
        jobs including those for both automated and assisted integrations. `finch_code`
        is not only for errors. A successful individual result (`201` or `200`) may
        include `finch_code: pending_employer_approval` when the payroll system may
        still require an admin to approve the deduction change. The job `status` stays
        `complete`. Finch does not send a later confirmation. To confirm the change took
        effect, read the enrollment back until it matches the requested change.

        Args:
          entity_ids: The entity IDs to specify which entities' data to access. Provide exactly one
              entity ID per request; a maximum of one is accepted. Required when the
              connection has more than one entity — omitting it returns a `400`
              `invalid_request_error`. Optional for single-entity connections.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not job_id:
            raise ValueError(f"Expected a non-empty value for `job_id` but received {job_id!r}")
        return await self._get(
            path_template("/jobs/manual/{job_id}", job_id=job_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"entity_ids": entity_ids}, manual_retrieve_params.ManualRetrieveParams
                ),
                security={"bearer_auth": True},
            ),
            cast_to=ManualAsyncJob,
        )


class ManualWithRawResponse:
    def __init__(self, manual: Manual) -> None:
        self._manual = manual

        self.retrieve = _legacy_response.to_raw_response_wrapper(
            manual.retrieve,
        )


class AsyncManualWithRawResponse:
    def __init__(self, manual: AsyncManual) -> None:
        self._manual = manual

        self.retrieve = _legacy_response.async_to_raw_response_wrapper(
            manual.retrieve,
        )


class ManualWithStreamingResponse:
    def __init__(self, manual: Manual) -> None:
        self._manual = manual

        self.retrieve = to_streamed_response_wrapper(
            manual.retrieve,
        )


class AsyncManualWithStreamingResponse:
    def __init__(self, manual: AsyncManual) -> None:
        self._manual = manual

        self.retrieve = async_to_streamed_response_wrapper(
            manual.retrieve,
        )
