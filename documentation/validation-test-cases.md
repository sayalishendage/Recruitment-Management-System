# Validation Test Cases

This document records the expected results, observed results, and evidence for selected validation tests.

## Test Case 1: T04 - Missing Input File

- **Expected Result:** The program should display an error when the input file does not exist.
- **Observed Result:** The program displayed `ERROR: missing.csv not found!`
- **Evidence:** `../evidence/T04-missing-file.png`
- **Status:** Pass

## Test Case 2: T05 - Empty Field

- **Expected Result:** The program should identify an empty required field and display an error.
- **Observed Result:** The program displayed `ERROR: Row 2: role is empty.`
- **Evidence:**
  - `../evidence/T05-empty-field1.png`
  - `../evidence/T05-empty-field2.png`
- **Status:** Pass

## Test Case 3: T06 - Duplicate Application ID

- **Expected Result:** The program should identify duplicate application IDs and display an error.
- **Observed Result:** The program identified a duplicate application ID and displayed an error.
- **Evidence:**
  - `../evidence/T06-duplicate-id1.png`
  - `../evidence/T06-duplicate-id2.png`
- **Status:** Pass