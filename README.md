# Task 1: Map Sensor Flow (simulated energy monitoring)

## Input
practice-data.csv (supplied). Fields: timestamp, sensor_id, watts (W), voltage (V), status.

## Flow
Simulated sensor -> Gateway -> Validation -> Storage (CSV) -> Display. See architecture.png.

## Setup
Python 3. Put practice-data.csv beside sensor_flow.py and run: python sensor_flow.py

## Output
- test_results.csv: 3 synthetic test cases (expected vs observed)
- working_output.csv: original rows plus check_result column

## Assumptions
- Sensor and ESP32/MQTT gateway are conceptual; the script reads the CSV directly.
- watts and voltage must be numbers, 0 or more.
- Missing values are flagged, never filled in.

## Limitations
- No real hardware, network or live dashboard; display is a printed summary.
- No upper limits or timestamp format checks.
