from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_pipe_error import CreatePipeErrorBody, create_pipe_error_mapper
from ..errors.delete_pipe_error import DeletePipeErrorBody, delete_pipe_error_mapper
from ..errors.describe_pipe_error import DescribePipeErrorBody, describe_pipe_error_mapper
from ..errors.list_pipes_error import ListPipesErrorBody, list_pipes_error_mapper
from ..errors.start_pipe_error import StartPipeErrorBody, start_pipe_error_mapper
from ..errors.stop_pipe_error import StopPipeErrorBody, stop_pipe_error_mapper
from ..errors.update_pipe_error import UpdatePipeErrorBody, update_pipe_error_mapper
from ..models.create_pipe_response import CreatePipeResponse
from ..models.delete_pipe_response import DeletePipeResponse
from ..models.describe_pipe_response import DescribePipeResponse
from ..models.list_pipes_response import ListPipesResponse
from ..models.start_pipe_response import StartPipeResponse
from ..models.stop_pipe_response import StopPipeResponse
from ..models.update_pipe_response import UpdatePipeResponse
from ..models.v1_pipes_request import V1PipesRequest, V1PipesRequestDict
from ..models.v1_pipes_request_update_pipe import V1PipesRequestUpdatePipe, V1PipesRequestUpdatePipeDict
from ..server.server import Server


class Pipes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PipesWithRawResponse(client, server, auth)

    def create_pipe(
        self,
        name: str,
        *,
        body: V1PipesRequest | V1PipesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePipeResponse:
        """Create a pipe. Amazon EventBridge Pipes connect event sources to targets and reduces the need for specialized
        knowledge and integration code.

        Args:
            name: The name of the pipe.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.create_pipe(name, body=body, request_options=request_options))

    def delete_pipe(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> DeletePipeResponse:
        """Delete an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in the Amazon
        EventBridge User Guide.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.delete_pipe(name, request_options=request_options))

    def describe_pipe(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribePipeResponse:
        """Get the information about an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in
        the Amazon EventBridge User Guide.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException NotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | NotFoundException | ThrottlingException | InternalException | RawError``."""
        return unwrap(self._with_raw_response.describe_pipe(name, request_options=request_options))

    def list_pipes(
        self,
        *,
        name_prefix: str | None = None,
        desired_state: str | None = None,
        current_state: str | None = None,
        source_prefix: str | None = None,
        target_prefix: str | None = None,
        next_token: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPipesResponse:
        """Get the pipes associated with this account. For more information about pipes, see Amazon EventBridge Pipes in
        the Amazon EventBridge User Guide.

        Args:
            name_prefix: A value that will return a subset of the pipes associated with this account. For example,
                "NamePrefix": "ABC" will return all endpoints with "ABC" in the name.
            desired_state: The state the pipe should be in.
            current_state: The state the pipe is in.
            source_prefix: The prefix matching the pipe source.
            target_prefix: The prefix matching the pipe target.
            next_token: If nextToken is returned, there are more results available. The value of nextToken is a unique
                pagination token for each page. Make the call again using the returned token to retrieve the next page.
                Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired
                pagination token will return an HTTP 400 InvalidToken error.
            limit: The maximum number of pipes to include in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ThrottlingException | InternalException | RawError``."""
        return unwrap(
            self._with_raw_response.list_pipes(
                name_prefix=name_prefix,
                desired_state=desired_state,
                current_state=current_state,
                source_prefix=source_prefix,
                target_prefix=target_prefix,
                next_token=next_token,
                limit=limit,
                request_options=request_options,
            ),
        )

    def start_pipe(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> StartPipeResponse:
        """Start an existing pipe.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.start_pipe(name, request_options=request_options))

    def stop_pipe(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> StopPipeResponse:
        """Stop an existing pipe.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.stop_pipe(name, request_options=request_options))

    def update_pipe(
        self,
        name: str,
        *,
        body: V1PipesRequestUpdatePipe | V1PipesRequestUpdatePipeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePipeResponse:
        """Update an existing pipe. When you call UpdatePipe, EventBridge only the updates fields you have specified in
        the request; the rest remain unchanged. The exception to this is if you modify any Amazon Web Services-service
        specific fields in the SourceParameters, EnrichmentParameters, or TargetParameters objects. For example,
        DynamoDBStreamParameters or EventBridgeEventBusParameters. EventBridge updates the fields in these objects
        atomically as one and overrides existing values. This is by design, and means that if you don't specify an
        optional field in one of these Parameters objects, EventBridge sets that field to its system-default value
        during the update. For more information about pipes, see Amazon EventBridge Pipes in the Amazon EventBridge User
        Guide.

        Args:
            name: The name of the pipe.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(self._with_raw_response.update_pipe(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PipesWithRawResponse:
        return self._with_raw_response


class AsyncPipes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPipesWithRawResponse(client, server, auth)

    async def create_pipe(
        self,
        name: str,
        *,
        body: V1PipesRequest | V1PipesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePipeResponse:
        """Create a pipe. Amazon EventBridge Pipes connect event sources to targets and reduces the need for specialized
        knowledge and integration code.

        Args:
            name: The name of the pipe.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.create_pipe(name, body=body, request_options=request_options))

    async def delete_pipe(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeletePipeResponse:
        """Delete an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in the Amazon
        EventBridge User Guide.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.delete_pipe(name, request_options=request_options))

    async def describe_pipe(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribePipeResponse:
        """Get the information about an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in
        the Amazon EventBridge User Guide.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException NotFoundException ThrottlingException ValidationException ``error`` is
                ``ValidationException | NotFoundException | ThrottlingException | InternalException | RawError``."""
        return unwrap(await self._with_raw_response.describe_pipe(name, request_options=request_options))

    async def list_pipes(
        self,
        *,
        name_prefix: str | None = None,
        desired_state: str | None = None,
        current_state: str | None = None,
        source_prefix: str | None = None,
        target_prefix: str | None = None,
        next_token: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPipesResponse:
        """Get the pipes associated with this account. For more information about pipes, see Amazon EventBridge Pipes in
        the Amazon EventBridge User Guide.

        Args:
            name_prefix: A value that will return a subset of the pipes associated with this account. For example,
                "NamePrefix": "ABC" will return all endpoints with "ABC" in the name.
            desired_state: The state the pipe should be in.
            current_state: The state the pipe is in.
            source_prefix: The prefix matching the pipe source.
            target_prefix: The prefix matching the pipe target.
            next_token: If nextToken is returned, there are more results available. The value of nextToken is a unique
                pagination token for each page. Make the call again using the returned token to retrieve the next page.
                Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired
                pagination token will return an HTTP 400 InvalidToken error.
            limit: The maximum number of pipes to include in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ThrottlingException | InternalException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_pipes(
                name_prefix=name_prefix,
                desired_state=desired_state,
                current_state=current_state,
                source_prefix=source_prefix,
                target_prefix=target_prefix,
                next_token=next_token,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def start_pipe(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StartPipeResponse:
        """Start an existing pipe.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.start_pipe(name, request_options=request_options))

    async def stop_pipe(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopPipeResponse:
        """Stop an existing pipe.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.stop_pipe(name, request_options=request_options))

    async def update_pipe(
        self,
        name: str,
        *,
        body: V1PipesRequestUpdatePipe | V1PipesRequestUpdatePipeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePipeResponse:
        """Update an existing pipe. When you call UpdatePipe, EventBridge only the updates fields you have specified in
        the request; the rest remain unchanged. The exception to this is if you modify any Amazon Web Services-service
        specific fields in the SourceParameters, EnrichmentParameters, or TargetParameters objects. For example,
        DynamoDBStreamParameters or EventBridgeEventBusParameters. EventBridge updates the fields in these objects
        atomically as one and overrides existing values. This is by design, and means that if you don't specify an
        optional field in one of these Parameters objects, EventBridge sets that field to its system-default value
        during the update. For more information about pipes, see Amazon EventBridge Pipes in the Amazon EventBridge User
        Guide.

        Args:
            name: The name of the pipe.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalException NotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | NotFoundException | ConflictException | ThrottlingException |
                InternalException | RawError``."""
        return unwrap(await self._with_raw_response.update_pipe(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPipesWithRawResponse:
        return self._with_raw_response


class PipesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_pipe(
        self,
        name: str,
        *,
        body: V1PipesRequest | V1PipesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePipeResponse, CreatePipeErrorBody]:
        """Create a pipe. Amazon EventBridge Pipes connect event sources to targets and reduces the need for specialized
        knowledge and integration code.

        Args:
            name: The name of the pipe.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/pipes/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PipesRequest | V1PipesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePipeResponse],
            error_mapper=create_pipe_error_mapper,
            request_options=request_options,
        )

    def delete_pipe(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePipeResponse, DeletePipeErrorBody]:
        """Delete an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in the Amazon
        EventBridge User Guide.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/pipes/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePipeResponse],
            error_mapper=delete_pipe_error_mapper,
            request_options=request_options,
        )

    def describe_pipe(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePipeResponse, DescribePipeErrorBody]:
        """Get the information about an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in
        the Amazon EventBridge User Guide.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/pipes/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePipeResponse],
            error_mapper=describe_pipe_error_mapper,
            request_options=request_options,
        )

    def list_pipes(
        self,
        *,
        name_prefix: str | None = None,
        desired_state: str | None = None,
        current_state: str | None = None,
        source_prefix: str | None = None,
        target_prefix: str | None = None,
        next_token: str | None = None,
        limit: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPipesResponse, ListPipesErrorBody]:
        """Get the pipes associated with this account. For more information about pipes, see Amazon EventBridge Pipes in
        the Amazon EventBridge User Guide.

        Args:
            name_prefix: A value that will return a subset of the pipes associated with this account. For example,
                "NamePrefix": "ABC" will return all endpoints with "ABC" in the name.
            desired_state: The state the pipe should be in.
            current_state: The state the pipe is in.
            source_prefix: The prefix matching the pipe source.
            target_prefix: The prefix matching the pipe target.
            next_token: If nextToken is returned, there are more results available. The value of nextToken is a unique
                pagination token for each page. Make the call again using the returned token to retrieve the next page.
                Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired
                pagination token will return an HTTP 400 InvalidToken error.
            limit: The maximum number of pipes to include in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/pipes"),
            query_params=[
                param[str | None]("NamePrefix", name_prefix),
                param[str | None]("DesiredState", desired_state),
                param[str | None]("CurrentState", current_state),
                param[str | None]("SourcePrefix", source_prefix),
                param[str | None]("TargetPrefix", target_prefix),
                param[str | None]("NextToken", next_token),
                param[int | None]("Limit", limit),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPipesResponse],
            error_mapper=list_pipes_error_mapper,
            request_options=request_options,
        )

    def start_pipe(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StartPipeResponse, StartPipeErrorBody]:
        """Start an existing pipe.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/pipes/{Name}/start"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartPipeResponse],
            error_mapper=start_pipe_error_mapper,
            request_options=request_options,
        )

    def stop_pipe(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopPipeResponse, StopPipeErrorBody]:
        """Stop an existing pipe.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/pipes/{Name}/stop"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StopPipeResponse],
            error_mapper=stop_pipe_error_mapper,
            request_options=request_options,
        )

    def update_pipe(
        self,
        name: str,
        *,
        body: V1PipesRequestUpdatePipe | V1PipesRequestUpdatePipeDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePipeResponse, UpdatePipeErrorBody]:
        """Update an existing pipe. When you call UpdatePipe, EventBridge only the updates fields you have specified in
        the request; the rest remain unchanged. The exception to this is if you modify any Amazon Web Services-service
        specific fields in the SourceParameters, EnrichmentParameters, or TargetParameters objects. For example,
        DynamoDBStreamParameters or EventBridgeEventBusParameters. EventBridge updates the fields in these objects
        atomically as one and overrides existing values. This is by design, and means that if you don't specify an
        optional field in one of these Parameters objects, EventBridge sets that field to its system-default value
        during the update. For more information about pipes, see Amazon EventBridge Pipes in the Amazon EventBridge User
        Guide.

        Args:
            name: The name of the pipe.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/pipes/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PipesRequestUpdatePipe | V1PipesRequestUpdatePipeDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePipeResponse],
            error_mapper=update_pipe_error_mapper,
            request_options=request_options,
        )


class AsyncPipesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_pipe(
        self,
        name: str,
        *,
        body: V1PipesRequest | V1PipesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePipeResponse, CreatePipeErrorBody]:
        """Create a pipe. Amazon EventBridge Pipes connect event sources to targets and reduces the need for specialized
        knowledge and integration code.

        Args:
            name: The name of the pipe.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/pipes/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PipesRequest | V1PipesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePipeResponse],
            error_mapper=create_pipe_error_mapper,
            request_options=request_options,
        )

    async def delete_pipe(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePipeResponse, DeletePipeErrorBody]:
        """Delete an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in the Amazon
        EventBridge User Guide.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/pipes/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePipeResponse],
            error_mapper=delete_pipe_error_mapper,
            request_options=request_options,
        )

    async def describe_pipe(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePipeResponse, DescribePipeErrorBody]:
        """Get the information about an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in
        the Amazon EventBridge User Guide.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/pipes/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePipeResponse],
            error_mapper=describe_pipe_error_mapper,
            request_options=request_options,
        )

    async def list_pipes(
        self,
        *,
        name_prefix: str | None = None,
        desired_state: str | None = None,
        current_state: str | None = None,
        source_prefix: str | None = None,
        target_prefix: str | None = None,
        next_token: str | None = None,
        limit: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPipesResponse, ListPipesErrorBody]:
        """Get the pipes associated with this account. For more information about pipes, see Amazon EventBridge Pipes in
        the Amazon EventBridge User Guide.

        Args:
            name_prefix: A value that will return a subset of the pipes associated with this account. For example,
                "NamePrefix": "ABC" will return all endpoints with "ABC" in the name.
            desired_state: The state the pipe should be in.
            current_state: The state the pipe is in.
            source_prefix: The prefix matching the pipe source.
            target_prefix: The prefix matching the pipe target.
            next_token: If nextToken is returned, there are more results available. The value of nextToken is a unique
                pagination token for each page. Make the call again using the returned token to retrieve the next page.
                Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired
                pagination token will return an HTTP 400 InvalidToken error.
            limit: The maximum number of pipes to include in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/pipes"),
            query_params=[
                param[str | None]("NamePrefix", name_prefix),
                param[str | None]("DesiredState", desired_state),
                param[str | None]("CurrentState", current_state),
                param[str | None]("SourcePrefix", source_prefix),
                param[str | None]("TargetPrefix", target_prefix),
                param[str | None]("NextToken", next_token),
                param[int | None]("Limit", limit),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPipesResponse],
            error_mapper=list_pipes_error_mapper,
            request_options=request_options,
        )

    async def start_pipe(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StartPipeResponse, StartPipeErrorBody]:
        """Start an existing pipe.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/pipes/{Name}/start"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartPipeResponse],
            error_mapper=start_pipe_error_mapper,
            request_options=request_options,
        )

    async def stop_pipe(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopPipeResponse, StopPipeErrorBody]:
        """Stop an existing pipe.

        Args:
            name: The name of the pipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/pipes/{Name}/stop"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StopPipeResponse],
            error_mapper=stop_pipe_error_mapper,
            request_options=request_options,
        )

    async def update_pipe(
        self,
        name: str,
        *,
        body: V1PipesRequestUpdatePipe | V1PipesRequestUpdatePipeDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePipeResponse, UpdatePipeErrorBody]:
        """Update an existing pipe. When you call UpdatePipe, EventBridge only the updates fields you have specified in
        the request; the rest remain unchanged. The exception to this is if you modify any Amazon Web Services-service
        specific fields in the SourceParameters, EnrichmentParameters, or TargetParameters objects. For example,
        DynamoDBStreamParameters or EventBridgeEventBusParameters. EventBridge updates the fields in these objects
        atomically as one and overrides existing values. This is by design, and means that if you don't specify an
        optional field in one of these Parameters objects, EventBridge sets that field to its system-default value
        during the update. For more information about pipes, see Amazon EventBridge Pipes in the Amazon EventBridge User
        Guide.

        Args:
            name: The name of the pipe.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/v1/pipes/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1PipesRequestUpdatePipe | V1PipesRequestUpdatePipeDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePipeResponse],
            error_mapper=update_pipe_error_mapper,
            request_options=request_options,
        )
