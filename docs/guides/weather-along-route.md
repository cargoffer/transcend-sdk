# Weather Along Route

Learn how to get weather data along your planned route.

## Use Case

Before a long trip, check weather conditions along the entire route to anticipate:
- Rain, fog, wind
- Temperature changes
- Weather alerts

## Step-by-Step

```python
from transcend_sdk import TranscendClient

client = TranscendClient(api_key="YOUR_KEY")

# First, get a route
route = client.route.calculate(
    origin_lat=40.4168, origin_lon=-3.7038,
    destiny_lat=41.3874, destiny_lon=2.1686,
)

# Get weather along the route
weather = client.weather.route_weather(
    polyline=route.polyline,
    datetime="2026-05-28T10:00:00Z"
)

# Weather for each segment
for segment in weather.segments:
    print(f"📍 {segment.get('location', 'N/A')}")
    print(f"   🌡️ {segment.get('temperature', '?')}°C")
    print(f"   ☁️ {segment.get('description', 'N/A')}")

client.close()
```

## Response

```json
{
  "segments": [
    {"location": "Madrid", "temperature": 18, "description": "Clear"},
    {"location": "Aragon", "temperature": 16, "description": "Partly cloudy"},
    {"location": "Catalonia", "temperature": 20, "description": "Rain"}
  ]
}
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| polyline | str | Yes | Encoded polyline from route |
| datetime | str | No | ISO 8601 datetime (default: now) |

## Tips

- Get route first using `client.route.calculate()`
- Use the returned `polyline` directly
- Check forecast 24-48 hours ahead for planning