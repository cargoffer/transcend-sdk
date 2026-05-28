"""Pay module – pricing plans and checkout sessions."""

from __future__ import annotations

from typing import Any, Optional

from transcend_sdk.models import (
    CheckoutSessionRequest,
    CheckoutSessionResponse,
    PricingPlan,
)
from transcend_sdk.modules._base import BaseModule


class PayModule(BaseModule):
    """Interact with the /pay/ endpoints."""

    # -- pricing plans ------------------------------------------------------

    def pricing_plans(self) -> list[PricingPlan]:
        data = self._get("/pay/pricing-plans")
        items = data if isinstance(data, list) else data.get("plans", [])
        return [
            PricingPlan(
                id=p.get("id", ""),
                name=p.get("name", ""),
                price=p.get("price", 0),
                currency=p.get("currency", "EUR"),
                interval=p.get("interval"),
                features=p.get("features", []),
                raw=p,
            )
            for p in items
        ]

    async def apricing_plans(self) -> list[PricingPlan]:
        data = await self._aget("/pay/pricing-plans")
        items = data if isinstance(data, list) else data.get("plans", [])
        return [
            PricingPlan(
                id=p.get("id", ""),
                name=p.get("name", ""),
                price=p.get("price", 0),
                currency=p.get("currency", "EUR"),
                interval=p.get("interval"),
                features=p.get("features", []),
                raw=p,
            )
            for p in items
        ]

    # -- checkout session ---------------------------------------------------

    def create_checkout_session(
        self,
        plan_id: str,
        *,
        success_url: Optional[str] = None,
        cancel_url: Optional[str] = None,
    ) -> CheckoutSessionResponse:
        body: dict[str, Any] = {"plan_id": plan_id}
        if success_url is not None:
            body["success_url"] = success_url
        if cancel_url is not None:
            body["cancel_url"] = cancel_url
        data = self._post("/pay/create-checkout-session", json=body)
        return CheckoutSessionResponse(
            session_id=data.get("session_id", ""),
            url=data.get("url", ""),
            raw=data,
        )

    async def acreate_checkout_session(
        self,
        plan_id: str,
        *,
        success_url: Optional[str] = None,
        cancel_url: Optional[str] = None,
    ) -> CheckoutSessionResponse:
        body: dict[str, Any] = {"plan_id": plan_id}
        if success_url is not None:
            body["success_url"] = success_url
        if cancel_url is not None:
            body["cancel_url"] = cancel_url
        data = await self._apost("/pay/create-checkout-session", json=body)
        return CheckoutSessionResponse(
            session_id=data.get("session_id", ""),
            url=data.get("url", ""),
            raw=data,
        )
