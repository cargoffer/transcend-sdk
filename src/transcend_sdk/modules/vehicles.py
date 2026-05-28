"""Vehicles module – brands, models, types."""

from __future__ import annotations

from typing import Any

from transcend_sdk.models import VehicleBrand, VehicleModel, VehicleType
from transcend_sdk.modules._base import BaseModule


class VehiclesModule(BaseModule):
    """Interact with the /vehicles/ endpoints."""

    # -- brands -------------------------------------------------------------

    def brands(self) -> list[VehicleBrand]:
        data = self._get("/vehicles/brands")
        items = data if isinstance(data, list) else data.get("brands", [])
        return [
            VehicleBrand(id=b.get("id", ""), name=b.get("name", ""), raw=b)
            for b in items
        ]

    async def abrands(self) -> list[VehicleBrand]:
        data = await self._aget("/vehicles/brands")
        items = data if isinstance(data, list) else data.get("brands", [])
        return [
            VehicleBrand(id=b.get("id", ""), name=b.get("name", ""), raw=b)
            for b in items
        ]

    # -- models -------------------------------------------------------------

    def models(self, brand_id: str) -> list[VehicleModel]:
        data = self._get(f"/vehicles/models/{brand_id}")
        items = data if isinstance(data, list) else data.get("models", [])
        return [
            VehicleModel(
                id=m.get("id", ""),
                name=m.get("name", ""),
                brand_id=m.get("brand_id"),
                raw=m,
            )
            for m in items
        ]

    async def amodels(self, brand_id: str) -> list[VehicleModel]:
        data = await self._aget(f"/vehicles/models/{brand_id}")
        items = data if isinstance(data, list) else data.get("models", [])
        return [
            VehicleModel(
                id=m.get("id", ""),
                name=m.get("name", ""),
                brand_id=m.get("brand_id"),
                raw=m,
            )
            for m in items
        ]

    # -- types --------------------------------------------------------------

    def types(self) -> list[VehicleType]:
        data = self._get("/vehicles/types")
        items = data if isinstance(data, list) else data.get("types", [])
        return [
            VehicleType(id=t.get("id", ""), name=t.get("name", ""), raw=t)
            for t in items
        ]

    async def atypes(self) -> list[VehicleType]:
        data = await self._aget("/vehicles/types")
        items = data if isinstance(data, list) else data.get("types", [])
        return [
            VehicleType(id=t.get("id", ""), name=t.get("name", ""), raw=t)
            for t in items
        ]
