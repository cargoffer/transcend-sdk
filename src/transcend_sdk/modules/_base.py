"""Base class for all API modules."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    import httpx


class BaseModule:
    """Base module that holds a reference to the shared httpx.Client."""

    _client: httpx.Client
    _async_client: httpx.AsyncClient
    _base_url: str

    def __init__(self, client: httpx.Client, async_client: httpx.AsyncClient, base_url: str) -> None:
        self._client = client
        self._async_client = async_client
        self._base_url = base_url

    def _url(self, path: str) -> str:
        return f"{self._base_url}{path}"

    # -- sync helpers -------------------------------------------------------

    def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        resp = self._client.get(self._url(path), params=params)
        resp.raise_for_status()
        return resp.json()

    def _post(self, path: str, json: dict[str, Any] | None = None) -> Any:
        resp = self._client.post(self._url(path), json=json)
        resp.raise_for_status()
        return resp.json()

    # -- async helpers ------------------------------------------------------

    async def _aget(self, path: str, params: dict[str, Any] | None = None) -> Any:
        resp = await self._async_client.get(self._url(path), params=params)
        resp.raise_for_status()
        return resp.json()

    async def _apost(self, path: str, json: dict[str, Any] | None = None) -> Any:
        resp = await self._async_client.post(self._url(path), json=json)
        resp.raise_for_status()
        return resp.json()
