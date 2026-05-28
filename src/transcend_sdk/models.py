"""Data models for the TRANSCEND SDK."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Optional


# ---------------------------------------------------------------------------
# Generic
# ---------------------------------------------------------------------------

@dataclass
class LatLng:
    """Latitude / longitude pair."""

    lat: float
    lon: float


@dataclass
class TollLocation:
    name: str
    lat: float
    lon: float
    price: float


# ---------------------------------------------------------------------------
# Route
# ---------------------------------------------------------------------------

@dataclass
class RouteRequest:
    origin_lat: float
    origin_lon: float
    destiny_lat: float
    destiny_lon: float
    waypoints: Optional[str] = None
    vehicle_type: Optional[str] = None
    avoid_tolls: Optional[bool] = None
    date: Optional[str] = None


@dataclass
class RouteStep:
    instruction: str
    distance: float
    duration: float
    maneuver: Optional[dict[str, Any]] = None


@dataclass
class RouteLeg:
    distance: float
    duration: float
    steps: list[RouteStep] = field(default_factory=list)


@dataclass
class RouteResponse:
    distance: float
    duration: float
    polyline: str
    legs: list[RouteLeg] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Weather
# ---------------------------------------------------------------------------

@dataclass
class WeatherCurrent:
    temperature: float
    humidity: float
    wind_speed: float
    description: str
    icon: Optional[str] = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class WeatherForecastHour:
    datetime: str
    temperature: float
    humidity: float
    wind_speed: float
    description: str
    icon: Optional[str] = None


@dataclass
class WeatherForecastResponse:
    location: LatLng
    hourly: list[WeatherForecastHour] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class WeatherAlert:
    id: str
    title: str
    severity: str
    description: str
    start: Optional[str] = None
    end: Optional[str] = None


@dataclass
class WeatherAlertsResponse:
    alerts: list[WeatherAlert] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class WeatherRouteRequest:
    polyline: str
    datetime: Optional[str] = None


@dataclass
class WeatherRouteResponse:
    segments: list[dict[str, Any]] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Traffic
# ---------------------------------------------------------------------------

@dataclass
class TrafficIncident:
    id: str
    type: str
    description: str
    lat: float
    lon: float
    severity: Optional[str] = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class TrafficNearbyResponse:
    incidents: list[TrafficIncident] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class TrafficAlongPathRequest:
    polyline: str


@dataclass
class TrafficRadarItem:
    id: str
    lat: float
    lon: float
    speed_limit: Optional[float] = None
    type: Optional[str] = None
    raw: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Tolls
# ---------------------------------------------------------------------------

@dataclass
class TollCalculationRequest:
    origin: dict[str, Any]
    destination: dict[str, Any]
    vehicle_category: Optional[str] = None


@dataclass
class TollCalculation:
    total_cost: float
    currency: str
    tolls: list[TollLocation] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class TollOperator:
    id: str
    name: str
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class TollHighway:
    id: str
    name: str
    operator_id: Optional[str] = None
    raw: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Stations
# ---------------------------------------------------------------------------

@dataclass
class FuelStation:
    id: str
    name: str
    brand: Optional[str] = None
    lat: float = 0.0
    lon: float = 0.0
    fuel_type: Optional[str] = None
    price: Optional[float] = None
    address: Optional[str] = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class StationsNearbyResponse:
    stations: list[FuelStation] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class BestPrice:
    fuel_type: str
    price: float
    station: Optional[FuelStation] = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class BestPricesResponse:
    prices: list[BestPrice] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# POI
# ---------------------------------------------------------------------------

@dataclass
class POI:
    id: str
    name: str
    type: str
    lat: float
    lon: float
    address: Optional[str] = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class POISearchResponse:
    results: list[POI] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Vehicles
# ---------------------------------------------------------------------------

@dataclass
class VehicleBrand:
    id: str
    name: str
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class VehicleModel:
    id: str
    name: str
    brand_id: Optional[str] = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class VehicleType:
    id: str
    name: str
    raw: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Drivers
# ---------------------------------------------------------------------------

@dataclass
class DriverPosition:
    driver_id: str
    lat: float
    lon: float
    heading: Optional[float] = None
    speed: Optional[float] = None
    timestamp: Optional[str] = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class DriverDailyLimit:
    driver_id: str
    driving_time: Optional[float] = None
    rest_time: Optional[float] = None
    remaining_drive: Optional[float] = None
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class DriverCompliance:
    driver_id: str
    compliant: bool
    violations: list[dict[str, Any]] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


# ---------------------------------------------------------------------------
# Pay
# ---------------------------------------------------------------------------

@dataclass
class PricingPlan:
    id: str
    name: str
    price: float
    currency: str
    interval: Optional[str] = None
    features: list[str] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class CheckoutSessionRequest:
    plan_id: str
    success_url: Optional[str] = None
    cancel_url: Optional[str] = None


@dataclass
class CheckoutSessionResponse:
    session_id: str
    url: str
    raw: dict[str, Any] = field(default_factory=dict)
