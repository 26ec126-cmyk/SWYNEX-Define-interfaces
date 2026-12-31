# SWYNEX-Define-interfaces

**Swynex Embedded Systems Internship — Curriculum V2 / Task 01**  
**Project:** Simulated Sensor Monitor — Virtual Sensor Interface Specification

## Overview
This repository defines the logical data interface, field contracts, engineering units, and validation rules for the simulated Sensor Monitor project. All inputs used here are synthetic practice records; no real hardware or credentials are used.

## Repository Structure
- `INTERFACE-SPEC.md` — Complete virtual sensor interface specification, units, and constraints.
- `validate_interface.py` — Python script that validates records against the specification.
- `input/` — Unmodified original inputs (`practice-data.csv`, `data-dictionary.csv`, `mock-input.json`).
- `tests/` — Synthetic edge-case inputs (`synthetic-edge-cases.csv`) and validation results (`validation-results.csv`).
- `evidence/` — Captured terminal output log from running the validator (`validation-log.txt`).

## Tools & Setup
- **Language:** Python 3 (standard library only: `csv`, `re`, `datetime`)
- **Run Validation:**
  ```bash
  python validate_interface.py

