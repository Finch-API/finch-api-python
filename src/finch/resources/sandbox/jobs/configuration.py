# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from .... import _legacy_response
from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from ...._base_client import make_request_options
from ....types.sandbox.jobs import configuration_update_params, configuration_retrieve_params
from ....types.sandbox.jobs.sandbox_job_configuration import SandboxJobConfiguration
from ....types.sandbox.jobs.configuration_retrieve_response import ConfigurationRetrieveResponse

__all__ = ["Configuration", "AsyncConfiguration"]


class Configuration(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ConfigurationWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Finch-API/finch-api-python#accessing-raw-response-data-eg-headers
        """
        return ConfigurationWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ConfigurationWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Finch-API/finch-api-python#with_streaming_response
        """
        return ConfigurationWithStreamingResponse(self)

    def retrieve(
        self,
        *,
        entity_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConfigurationRetrieveResponse:
        """
        Get configurations for sandbox jobs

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
        return self._get(
            "/sandbox/jobs/configuration",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"entity_ids": entity_ids}, configuration_retrieve_params.ConfigurationRetrieveParams
                ),
                security={"bearer_auth": True},
            ),
            cast_to=ConfigurationRetrieveResponse,
        )

    def update(
        self,
        *,
        completion_status: Literal["complete", "reauth_error", "permissions_error", "error"],
        type: Literal["data_sync_all"],
        entity_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxJobConfiguration:
        """
        Update configurations for sandbox jobs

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
        return self._put(
            "/sandbox/jobs/configuration",
            body=maybe_transform(
                {
                    "completion_status": completion_status,
                    "type": type,
                },
                configuration_update_params.ConfigurationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"entity_ids": entity_ids}, configuration_update_params.ConfigurationUpdateParams
                ),
                security={"bearer_auth": True},
            ),
            cast_to=SandboxJobConfiguration,
        )


class AsyncConfiguration(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncConfigurationWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/Finch-API/finch-api-python#accessing-raw-response-data-eg-headers
        """
        return AsyncConfigurationWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncConfigurationWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/Finch-API/finch-api-python#with_streaming_response
        """
        return AsyncConfigurationWithStreamingResponse(self)

    async def retrieve(
        self,
        *,
        entity_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ConfigurationRetrieveResponse:
        """
        Get configurations for sandbox jobs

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
        return await self._get(
            "/sandbox/jobs/configuration",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"entity_ids": entity_ids}, configuration_retrieve_params.ConfigurationRetrieveParams
                ),
                security={"bearer_auth": True},
            ),
            cast_to=ConfigurationRetrieveResponse,
        )

    async def update(
        self,
        *,
        completion_status: Literal["complete", "reauth_error", "permissions_error", "error"],
        type: Literal["data_sync_all"],
        entity_ids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SandboxJobConfiguration:
        """
        Update configurations for sandbox jobs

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
        return await self._put(
            "/sandbox/jobs/configuration",
            body=await async_maybe_transform(
                {
                    "completion_status": completion_status,
                    "type": type,
                },
                configuration_update_params.ConfigurationUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"entity_ids": entity_ids}, configuration_update_params.ConfigurationUpdateParams
                ),
                security={"bearer_auth": True},
            ),
            cast_to=SandboxJobConfiguration,
        )


class ConfigurationWithRawResponse:
    def __init__(self, configuration: Configuration) -> None:
        self._configuration = configuration

        self.retrieve = _legacy_response.to_raw_response_wrapper(
            configuration.retrieve,
        )
        self.update = _legacy_response.to_raw_response_wrapper(
            configuration.update,
        )


class AsyncConfigurationWithRawResponse:
    def __init__(self, configuration: AsyncConfiguration) -> None:
        self._configuration = configuration

        self.retrieve = _legacy_response.async_to_raw_response_wrapper(
            configuration.retrieve,
        )
        self.update = _legacy_response.async_to_raw_response_wrapper(
            configuration.update,
        )


class ConfigurationWithStreamingResponse:
    def __init__(self, configuration: Configuration) -> None:
        self._configuration = configuration

        self.retrieve = to_streamed_response_wrapper(
            configuration.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            configuration.update,
        )


class AsyncConfigurationWithStreamingResponse:
    def __init__(self, configuration: AsyncConfiguration) -> None:
        self._configuration = configuration

        self.retrieve = async_to_streamed_response_wrapper(
            configuration.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            configuration.update,
        )
