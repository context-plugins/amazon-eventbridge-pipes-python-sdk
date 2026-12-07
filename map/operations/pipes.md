<!-- Generated file — do not edit; regenerated with the SDK. -->

# Pipes — operations

Accessor: `client.pipes` · Source: `amazon_eventbridge_pipes/apis/pipes.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pipes.create_pipe

- **Route**: `POST /v1/pipes/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def create_pipe(name: str, *, body: V1PipesRequest | V1PipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `CreatePipeResponse`
- **Returns (raw)**: `ApiResult[CreatePipeResponse, CreatePipeErrorBody]`
- **Error**: `CreatePipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `NotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1PipesRequest` | `amazon_eventbridge_pipes/models/v1_pipes_request.py` |
| `V1PipesRequestDict` | `amazon_eventbridge_pipes/models/v1_pipes_request.py` |
| `CreatePipeResponse` | `amazon_eventbridge_pipes/models/create_pipe_response.py` |
| `CreatePipeErrorBody` | `amazon_eventbridge_pipes/errors/create_pipe_error.py` |
| `ValidationException` | `amazon_eventbridge_pipes/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_eventbridge_pipes/models/service_quota_exceeded_exception.py` |
| `NotFoundException` | `amazon_eventbridge_pipes/models/not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_pipes/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_pipes/models/throttling_exception.py` |
| `InternalException` | `amazon_eventbridge_pipes/models/internal_exception.py` |

### client.pipes.delete_pipe

- **Route**: `DELETE /v1/pipes/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_pipe(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DeletePipeResponse`
- **Returns (raw)**: `ApiResult[DeletePipeResponse, DeletePipeErrorBody]`
- **Error**: `DeletePipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `NotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePipeResponse` | `amazon_eventbridge_pipes/models/delete_pipe_response.py` |
| `DeletePipeErrorBody` | `amazon_eventbridge_pipes/errors/delete_pipe_error.py` |
| `ValidationException` | `amazon_eventbridge_pipes/models/validation_exception.py` |
| `NotFoundException` | `amazon_eventbridge_pipes/models/not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_pipes/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_pipes/models/throttling_exception.py` |
| `InternalException` | `amazon_eventbridge_pipes/models/internal_exception.py` |

### client.pipes.describe_pipe

- **Route**: `GET /v1/pipes/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def describe_pipe(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `DescribePipeResponse`
- **Returns (raw)**: `ApiResult[DescribePipeResponse, DescribePipeErrorBody]`
- **Error**: `DescribePipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `NotFoundException` [404] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribePipeResponse` | `amazon_eventbridge_pipes/models/describe_pipe_response.py` |
| `DescribePipeErrorBody` | `amazon_eventbridge_pipes/errors/describe_pipe_error.py` |
| `ValidationException` | `amazon_eventbridge_pipes/models/validation_exception.py` |
| `NotFoundException` | `amazon_eventbridge_pipes/models/not_found_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_pipes/models/throttling_exception.py` |
| `InternalException` | `amazon_eventbridge_pipes/models/internal_exception.py` |

### client.pipes.list_pipes

- **Route**: `GET /v1/pipes`
- **Auth**: `sigv4`
- **Signature**: `def list_pipes(*, name_prefix: str | None = None, desired_state: str | None = None, current_state: str | None = None, source_prefix: str | None = None, target_prefix: str | None = None, next_token: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `name_prefix` — query `NamePrefix` · `desired_state` — query `DesiredState` · `current_state` — query `CurrentState` · `source_prefix` — query `SourcePrefix` · `target_prefix` — query `TargetPrefix` · `next_token` — query `NextToken` · `limit` — query `Limit`
- **Returns (parsed)**: `ListPipesResponse`
- **Returns (raw)**: `ApiResult[ListPipesResponse, ListPipesErrorBody]`
- **Error**: `ListPipesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPipesResponse` | `amazon_eventbridge_pipes/models/list_pipes_response.py` |
| `ListPipesErrorBody` | `amazon_eventbridge_pipes/errors/list_pipes_error.py` |
| `ValidationException` | `amazon_eventbridge_pipes/models/validation_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_pipes/models/throttling_exception.py` |
| `InternalException` | `amazon_eventbridge_pipes/models/internal_exception.py` |

### client.pipes.start_pipe

- **Route**: `POST /v1/pipes/{Name}/start`
- **Auth**: `sigv4`
- **Signature**: `def start_pipe(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `StartPipeResponse`
- **Returns (raw)**: `ApiResult[StartPipeResponse, StartPipeErrorBody]`
- **Error**: `StartPipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `NotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartPipeResponse` | `amazon_eventbridge_pipes/models/start_pipe_response.py` |
| `StartPipeErrorBody` | `amazon_eventbridge_pipes/errors/start_pipe_error.py` |
| `ValidationException` | `amazon_eventbridge_pipes/models/validation_exception.py` |
| `NotFoundException` | `amazon_eventbridge_pipes/models/not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_pipes/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_pipes/models/throttling_exception.py` |
| `InternalException` | `amazon_eventbridge_pipes/models/internal_exception.py` |

### client.pipes.stop_pipe

- **Route**: `POST /v1/pipes/{Name}/stop`
- **Auth**: `sigv4`
- **Signature**: `def stop_pipe(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `StopPipeResponse`
- **Returns (raw)**: `ApiResult[StopPipeResponse, StopPipeErrorBody]`
- **Error**: `StopPipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `NotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopPipeResponse` | `amazon_eventbridge_pipes/models/stop_pipe_response.py` |
| `StopPipeErrorBody` | `amazon_eventbridge_pipes/errors/stop_pipe_error.py` |
| `ValidationException` | `amazon_eventbridge_pipes/models/validation_exception.py` |
| `NotFoundException` | `amazon_eventbridge_pipes/models/not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_pipes/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_pipes/models/throttling_exception.py` |
| `InternalException` | `amazon_eventbridge_pipes/models/internal_exception.py` |

### client.pipes.update_pipe

- **Route**: `PUT /v1/pipes/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_pipe(name: str, *, body: V1PipesRequestUpdatePipe | V1PipesRequestUpdatePipeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdatePipeResponse`
- **Returns (raw)**: `ApiResult[UpdatePipeResponse, UpdatePipeErrorBody]`
- **Error**: `UpdatePipeErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `NotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1PipesRequestUpdatePipe` | `amazon_eventbridge_pipes/models/v1_pipes_request_update_pipe.py` |
| `V1PipesRequestUpdatePipeDict` | `amazon_eventbridge_pipes/models/v1_pipes_request_update_pipe.py` |
| `UpdatePipeResponse` | `amazon_eventbridge_pipes/models/update_pipe_response.py` |
| `UpdatePipeErrorBody` | `amazon_eventbridge_pipes/errors/update_pipe_error.py` |
| `ValidationException` | `amazon_eventbridge_pipes/models/validation_exception.py` |
| `NotFoundException` | `amazon_eventbridge_pipes/models/not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_pipes/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_pipes/models/throttling_exception.py` |
| `InternalException` | `amazon_eventbridge_pipes/models/internal_exception.py` |

