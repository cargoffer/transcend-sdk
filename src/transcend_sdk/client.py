"""TranscendClient – the main entry point for the TRANSCEND SDK."""

from __future__ import annotations

import httpx
from typing import Optional

from transcend_sdk.modules.route import RouteModule
from transcend_sdk.modules.weather import WeatherModule
from transcend_sdk.modules.traffic import TrafficModule
from transcend_sdk.modules.tolls import TollsModule
from transcend_sdk.modules.stations import StationsModule
from transcend_sdk.modules.poi import POIModule
from transcend_sdk.modules.vehicles import VehiclesModule
from transcend_sdk.modules.drivers import DriversModule
from transcend_sdk.modules.pay import PayModule

DEFAULT_BASE_URL = "https://back.transcend.cargoffer.com"


class TranscendClient:
    """Synchronous and async client for the TRANSCEND API.

    Parameters
    ----------
    api_key : str
        Bearer token used in the ``Authorization`` header.
    base_url : str, optional
        Override the default API base URL.

    Examples
    --------
    >>> from transcend_sdk import TranscendClient
    >>> client = TranscendClient(api_key="YOUR_TOKEN")
    >>> route = client.route.calculate(40.42, -3.70, 41.39, 2.17)
    """

    def __init__(self, api_key: str, base_url: str = DEFAULT_BASE_URL) -> None:
        self._api_key = api_key
        self._base_url = base_url.rstrip("/")

        headers = {
            "x-api-key": self._api_key,
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        self._http = httpx.Client(headers=headers, timeout=30.0)
        self._async_http = httpx.AsyncClient(headers=headers, timeout=30.0)

    # -- module properties --------------------------------------------------

    @property
    def route(self) -> RouteModule:
        return RouteModule(self._http, self._async_http, self._base_url)

    @property
    def weather(self) -> WeatherModule:
        return WeatherModule(self._http, self._async_http, self._base_url)

    @property
    def traffic(self) -> TrafficModule:
        return TrafficModule(self._http, self._async_http, self._base_url)

    @property
    def tolls(self) -> TollsModule:
        return TollsModule(self._http, self._async_http, self._base_url)

    @property
    def stations(self) -> StationsModule:
        return StationsModule(self._http, self._async_http, self._base_url)

    @property
    def poi(self) -> POIModule:
        return POIModule(self._http, self._async_http, self._base_url)

    @property
    def vehicles(self) -> VehiclesModule:
        return VehiclesModule(self._http, self._async_http, self._base_url)

    @property
    def drivers(self) -> DriversModule:
        return DriversModule(self._http, self._async_http, self._base_url)

    @property
    def pay(self) -> PayModule:
        return PayModule(self._http, self._async_http, self._base_url)

    # -- lifecycle ----------------------------------------------------------

    def close(self) -> None:
        """Close the underlying HTTP clients."""
        self._http.close()

    async def aclose(self) -> None:
        """Close the underlying async HTTP client."""
        await self._async_http.aclose()
        self._http.close()

    def __enter__(self) -> "TranscendClient":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()

    async def __aenter__(self) -> "TranscendClient":
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.aclose()
