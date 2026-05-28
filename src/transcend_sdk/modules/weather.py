"""Weather module – current, forecast, alerts, and route weather."""

from __future__ import annotations

from typing import Any, Optional

from transcend_sdk.models import (
    WeatherAlert,
    WeatherAlertsResponse,
    WeatherCurrent,
    WeatherForecastHour,
    WeatherForecastResponse,
    WeatherRouteRequest,
    WeatherRouteResponse,
)
from transcend_sdk.modules._base import BaseModule


class WeatherModule(BaseModule):
    """Interact with the /weather/ endpoints."""

    # -- current ------------------------------------------------------------

    def current(self, lat: float, lon: float) -> WeatherCurrent:
        data = self._get("/weather/current", params={"lat": lat, "lon": lon})
        return WeatherCurrent(
            temperature=data.get("temperature", 0),
            humidity=data.get("humidity", 0),
            wind_speed=data.get("wind_speed", 0),
            description=data.get("description", ""),
            icon=data.get("icon"),
            raw=data,
        )

    async def acurrent(self, lat: float, lon: float) -> WeatherCurrent:
        data = await self._aget("/weather/current", params={"lat": lat, "lon": lon})
        return WeatherCurrent(
            temperature=data.get("temperature", 0),
            humidity=data.get("humidity", 0),
            wind_speed=data.get("wind_speed", 0),
            description=data.get("description", ""),
            icon=data.get("icon"),
            raw=data,
        )

    # -- forecast -----------------------------------------------------------

    def forecast(self, lat: float, lon: float) -> WeatherForecastResponse:
        data = self._get("/weather/forecast", params={"lat": lat, "lon": lon})
        hourly = [
            WeatherForecastHour(
                datetime=h.get("datetime", ""),
                temperature=h.get("temperature", 0),
                humidity=h.get("humidity", 0),
                wind_speed=h.get("wind_speed", 0),
                description=h.get("description", ""),
                icon=h.get("icon"),
            )
            for h in data.get("hourly", [])
        ]
        return WeatherForecastResponse(
            location=data.get("location", {"lat": lat, "lon": lon}),
            hourly=hourly,
            raw=data,
        )

    async def aforecast(self, lat: float, lon: float) -> WeatherForecastResponse:
        data = await self._aget("/weather/forecast", params={"lat": lat, "lon": lon})
        hourly = [
            WeatherForecastHour(
                datetime=h.get("datetime", ""),
                temperature=h.get("temperature", 0),
                humidity=h.get("humidity", 0),
                wind_speed=h.get("wind_speed", 0),
                description=h.get("description", ""),
                icon=h.get("icon"),
            )
            for h in data.get("hourly", [])
        ]
        return WeatherForecastResponse(
            location=data.get("location", {"lat": lat, "lon": lon}),
            hourly=hourly,
            raw=data,
        )

    # -- alerts -------------------------------------------------------------

    def alerts(self, lat: float, lon: float) -> WeatherAlertsResponse:
        data = self._get("/weather/alerts/current", params={"lat": lat, "lon": lon})
        alerts = [
            WeatherAlert(
                id=a.get("id", ""),
                title=a.get("title", ""),
                severity=a.get("severity", ""),
                description=a.get("description", ""),
                start=a.get("start"),
                end=a.get("end"),
            )
            for a in data.get("alerts", [])
        ]
        return WeatherAlertsResponse(alerts=alerts, raw=data)

    async def aalerts(self, lat: float, lon: float) -> WeatherAlertsResponse:
        data = await self._aget("/weather/alerts/current", params={"lat": lat, "lon": lon})
        alerts = [
            WeatherAlert(
                id=a.get("id", ""),
                title=a.get("title", ""),
                severity=a.get("severity", ""),
                description=a.get("description", ""),
                start=a.get("start"),
                end=a.get("end"),
            )
            for a in data.get("alerts", [])
        ]
        return WeatherAlertsResponse(alerts=alerts, raw=data)

    # -- route weather ------------------------------------------------------

    def route_weather(self, polyline: str, datetime: Optional[str] = None) -> WeatherRouteResponse:
        body: dict[str, Any] = {"polyline": polyline}
        if datetime is not None:
            body["datetime"] = datetime
        data = self._post("/weather/route", json=body)
        return WeatherRouteResponse(segments=data.get("segments", []), raw=data)

    async def aroute_weather(self, polyline: str, datetime: Optional[str] = None) -> WeatherRouteResponse:
        body: dict[str, Any] = {"polyline": polyline}
        if datetime is not None:
            body["datetime"] = datetime
        data = await self._apost("/weather/route", json=body)
        return WeatherRouteResponse(segments=data.get("segments", []), raw=data)
