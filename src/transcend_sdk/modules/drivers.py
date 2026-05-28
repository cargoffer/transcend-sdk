"""Drivers module – position, daily limits, compliance."""

from __future__ import annotations

from typing import Any

from transcend_sdk.models import (
    DriverCompliance,
    DriverDailyLimit,
    DriverPosition,
)
from transcend_sdk.modules._base import BaseModule


class DriversModule(BaseModule):
    """Interact with the /drivers/ endpoints."""

    # -- position -----------------------------------------------------------

    def position(self, driver_id: str) -> DriverPosition:
        data = self._get(f"/drivers/{driver_id}/position")
        return DriverPosition(
            driver_id=data.get("driver_id", driver_id),
            lat=data.get("lat", 0),
            lon=data.get("lon", 0),
            heading=data.get("heading"),
            speed=data.get("speed"),
            timestamp=data.get("timestamp"),
            raw=data,
        )

    async def aposition(self, driver_id: str) -> DriverPosition:
        data = await self._aget(f"/drivers/{driver_id}/position")
        return DriverPosition(
            driver_id=data.get("driver_id", driver_id),
            lat=data.get("lat", 0),
            lon=data.get("lon", 0),
            heading=data.get("heading"),
            speed=data.get("speed"),
            timestamp=data.get("timestamp"),
            raw=data,
        )

    # -- daily limits -------------------------------------------------------

    def daily_limits(self, driver_id: str) -> DriverDailyLimit:
        data = self._get(f"/drivers/{driver_id}/hours")
        return DriverDailyLimit(
            driver_id=data.get("driver_id", driver_id),
            driving_time=data.get("driving_time"),
            rest_time=data.get("rest_time"),
            remaining_drive=data.get("remaining_drive"),
            raw=data,
        )

    async def adaily_limits(self, driver_id: str) -> DriverDailyLimit:
        data = await self._aget(f"/drivers/{driver_id}/hours")
        return DriverDailyLimit(
            driver_id=data.get("driver_id", driver_id),
            driving_time=data.get("driving_time"),
            rest_time=data.get("rest_time"),
            remaining_drive=data.get("remaining_drive"),
            raw=data,
        )

    # -- compliance ---------------------------------------------------------

    def compliance(self, driver_id: str) -> DriverCompliance:
        data = self._get(f"/drivers/{driver_id}/compliance")
        return DriverCompliance(
            driver_id=data.get("driver_id", driver_id),
            compliant=data.get("compliant", False),
            violations=data.get("violations", []),
            raw=data,
        )

    async def acompliance(self, driver_id: str) -> DriverCompliance:
        data = await self._aget(f"/drivers/{driver_id}/compliance")
        return DriverCompliance(
            driver_id=data.get("driver_id", driver_id),
            compliant=data.get("compliant", False),
            violations=data.get("violations", []),
            raw=data,
        )
