# Calculate Toll Costs

Estimate toll expenses for your route.

## Why Calculate Tolls?

- Budget trips accurately
- Compare routes by cost
- Factor into delivery pricing

## Quick Example

```python
from transcend_sdk import TranscendClient

client = TranscendClient(api_key="YOUR_KEY")

# Calculate tolls
tolls = client.tolls.calculate(
    origin={"lat": 40.42, "lon": -3.70},      # Madrid
    destination={"lat": 41.39, "lon": 2.17},   # Barcelona
    vehicle_category="car",
)

print(f"Total: {tolls.total_cost} EUR")
print(f"Toll points: {len(tolls.tolls)}")

for toll in tolls.tolls:
    print(f"  • {toll.name}: {toll.price} EUR")

client.close()
```

## Output

```
Total: 24.50 EUR
Toll points: 6
  • AP-2: 4.50 EUR
  • AP-7: 12.00 EUR
  • ...
```

## Vehicle Categories

| Category | Description |
|----------|-------------|
| `car` | Standard passenger vehicle |
| `truck_axle_2` | 2-axle truck |
| `truck_axle_3` | 3-axle truck |
| `truck_axle_4` | 4+ axle truck |
| `motorcycle` | Motorcycle |

## Response Fields

| Field | Type | Description |
|-------|------|-------------|
| total_cost | float | Total toll amount |
| currency | str | EUR, USD, etc. |
| tolls | list[TollLocation] | Individual toll points |
| raw | dict | Full API response |

## Pro Tip

Combine with route to get full picture:

```python
# Get route + tolls together
route = client.route.calculate(
    origin_lat=40.42, origin_lon=-3.70,
    destiny_lat=41.39, destiny_lon=2.17,
)

tolls = client.tolls.calculate(
    origin={"lat": route.polyline},  # Use polyline start
    destination={"lat": 41.39, "lon": 2.17},
    vehicle_category="car",
)

print(f"Journey: {route.distance/1000}km, {tolls.total_cost}€ tolls")