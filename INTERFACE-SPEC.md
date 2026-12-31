# Virtual Sensor Monitor — Interface Specification

## 1. Overview
This specification defines the logical data interface, field contracts, units, and validation constraints for the simulated **Sensor Monitor** project (Swynex Embedded Systems Internship, Curriculum V2 / Task 01).

All inputs used in this specification are synthetic practice records (`practice-data.csv` and `mock-input.json`). No real hardware or production credentials are referenced.

## 2. Field Contract & Units

| Field | Data Type | Format / Allowed Values | Unit (Assigned Assumption) | Nullable | Description |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `sample_id` | String | Regex: `^SAMPLE-\d{4}$` | None (identifier) | No | Unique synthetic sample identifier; must be preserved as text. |
| `timestamp` | String | ISO-8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`) | UTC timestamp | No | Time the virtual sensor sample was recorded. |
| `sensor` | Enum (String) | `voltage`, `current`, `temperature` | None | No | Virtual sensor channel identifier. |
| `value` | Numeric (int/float) | Finite number; must match sensor bounds | See Section 3 | No | Measured/simulated reading from the sensor channel. |
| `threshold` | Numeric (int/float) | Finite number; must match sensor bounds | See Section 3 | No | Configured alert limit using the same unit as `value`. |
| `status` | Enum (String) | `open`, `pending`, `closed` | None | No | Workflow/alert state associated with the sample record. |

## 3. Sensor-Specific Units & Constraints (Assumed)
Because `data-dictionary.csv` does not define physical units, the following standard engineering units and operating bounds are defined as **interface assumptions**:

| Sensor | Unit | Symbol | Valid Operating Range | Constraint |
| :--- | :--- | :---: | :---: | :--- |
| `voltage` | Volts (DC) | `V` | `0` to `100` V | `value >= 0`, `threshold > 0` |
| `current` | Milliamperes | `mA` | `0` to `100` mA | `value >= 0`, `threshold > 0` |
| `temperature` | Degrees Celsius | `°C` | `-20` to `120` °C | `value` within range, `threshold > 0` |

## 4. Processing Rules & Error Handling
1. **Preserve identifiers:** `sample_id` must remain a string (do not cast to integer).
2. **No silent imputation:** Missing, null, or empty required fields must **not** be silently replaced with `0` or defaults. Records must be rejected with a validation error log.
3. **Threshold comparison:** A reading is considered over-threshold when `value > threshold` (evaluated only when both fields share the same unit and pass type/range validation).
4. **Strict enum enforcement:** Any `sensor` or `status` value outside the documented enums must fail validation.

## 5. Assumptions & Limitations
* **Assumptions:** Data is synthetic; `value` and `threshold` share the same unit per sensor; timestamps are strictly UTC (`Z`).
* **Limitations:** No sensor calibration curves, ADC bit-resolution/quantization error, or hardware bus framing (I2C/SPI/UART) are defined in this version, as this task focuses on the logical data interface.