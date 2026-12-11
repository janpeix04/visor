import re
from collections.abc import Callable, Sequence
from typing import Any

from fastapi import APIRouter as FastAPIRouter
from fastapi import params
from fastapi.dependencies.models import Dependant
from fastapi.dependencies.utils import get_dependant
from fastapi.routing import APIRoute

from app.core.config import settings

Responses = dict[int | str, dict[str, Any]]


def _collect_responses(dependant: Dependant, seen: set[int] | None = None) -> Responses:
    if seen is None:
        seen = set()

    if id(dependant) in seen:
        return {}
    seen.add(id(dependant))

    spec: Responses = {}
    for sub_dependant in dependant.dependencies:
        spec.update(_collect_responses(sub_dependant, seen))

    spec.update(getattr(dependant.call, "_response_spec", {}))
    return spec


def build_operation_id(route: APIRoute) -> str:
    method = next(iter(route.methods))
    route_path = re.sub(r"\W", "_", route.path_format.removeprefix(settings.API_PREFIX))
    return f"{route_path}_{method}"


class OpenAPIRoute(APIRoute):
    """
    APIRoute that collects `_response_spec` from endpoint dependencies
    and generates clean OpenAPI operation IDs.
    """

    def __init__(
        self,
        path: str,
        endpoint: Callable[..., Any],
        *,
        responses: Responses | None = None,
        dependencies: Sequence[params.Depends] | None = None,
        **kwargs: Any,
    ) -> None:
        seen: set[int] = set()
        collected = _collect_responses(get_dependant(path=path, call=endpoint), seen)

        for dependency in dependencies or ():
            if dependency.dependency:
                collected.update(
                    _collect_responses(
                        get_dependant(path=path, call=dependency.dependency), seen
                    )
                )

        kwargs.setdefault("generate_unique_id_function", build_operation_id)
        super().__init__(
            path,
            endpoint,
            responses={**collected, **(responses or {})},
            dependencies=dependencies,
            **kwargs,
        )


class APIRouter(FastAPIRouter):
    """APIRouter configured to use `OpenAPIRoute` by default."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault("route_class", OpenAPIRoute)
        kwargs.setdefault("generate_unique_id_function", build_operation_id)
        super().__init__(*args, **kwargs)
