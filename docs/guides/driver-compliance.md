# Driver Compliance

Monitor driver hours and legal compliance.

## Quick Example

```python
from transcend_sdk import TranscendClient

client = TranscendClient(api_key="YOUR_KEY")

# Check if driver is compliant
compliance = client.drivers.compliance("drv_001")

print(f"Driver: {compliance.driver_id}")
print(f"Compliant: {'✅ Yes' if compliance.compliant else '❌ No'}")

for violation in compliance.violations:
    print(f"  ⚠️ {violation}")

client.close()
```

## Three Main Checks

### 1. Position

```python
pos = client.drivers.position("drv_001")
print(f"📍 {pos.lat}, {pos.lon}")
print(f"🧭 Heading: {pos.heading}°")
```

### 2. Daily Limits

```python
limits = client.drivers.daily_limits("drv_001")
print(f"⏱️ Driven: {limits.driving_time}h")
print(f"😴 Rest: {limits.rest_time}h")
print(f"⏳ Remaining: {limits.remaining_drive}h")
```

### 3. Compliance

```python
compliance = client.drivers.compliance("drv_001")
print(f"✅ Compliant" if compliance.compliant else "❌ Violations")
```

## Response

| Field | Type | Description |
|-------|------|-------------|
| driver_id | str | Driver ID |
| compliant | bool | Overall compliance |
| violations | list | List of violations |

## Use Cases

- **Fleet management**: Check all drivers at shift start
- **Dispatch**: Only assign compliant drivers
- **Auditing**: Generate compliance reports