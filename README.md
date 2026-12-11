# CITE SENTRY — Citation Integrity Checker

Checks source identifiers, URL syntax, and whether answer sentences contain citation markers.

## Features
- Recognize [S1], [S2] source labels.
- Detect unknown source IDs and malformed URLs.
- Flag sentences without citation markers.
- Report structural integrity without claiming to verify source truth.

## Run
```bash
python -m unittest discover -s tests -v
python main.py check samples/response.json
```
Python 3.10+, standard library only. Author: Anike-Moses Melie Jesse. MIT License.
