# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

DynatraceExportTool-DET is a Python CLI tool for exporting monitoring data (entities and metrics) from Dynatrace environments. It supports multiple output formats (JSON, CSV, YAML) and uses the Dynatrace v2 API with automatic pagination handling.

**Key Technologies**: Python 3.8+, requests library, PyYAML

## Development Commands

### Setup
```pwsh
# Create virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Install package in editable mode
pip install -e .
```

### Testing
```pwsh
# Run all tests
pytest

# Run with coverage
pip install pytest-cov
pytest --cov=src tests/

# Run specific test file
pytest tests/test_config.py

# Run specific test function
pytest tests/test_config.py::test_load_json_config

# Run with verbose output
pytest -v
```

### Running the Tool
```pwsh
# Basic usage
dynatrace-export -c config/config.yaml

# With custom output directory
dynatrace-export -c config/config.yaml -o output/

# Different formats
dynatrace-export -c config/config.yaml --format csv
dynatrace-export -c config/config.yaml --format yaml

# Verbose logging for debugging
dynatrace-export -c config/config.yaml -v
```

## Architecture

### Core Design Pattern
The tool follows a **layered architecture** with clear separation of concerns:

1. **CLI Layer** (`main.py`) - Argument parsing, logging setup, orchestration
2. **Export Layer** (`exporter.py`) - Business logic coordinator
3. **API Layer** (`api_client.py`) - Dynatrace API communication with session management
4. **Configuration Layer** (`config.py`) - Config loading and validation for YAML/JSON
5. **Formatting Layer** (`formatters.py`) - Strategy pattern for output formats

### Key Architectural Patterns

**Strategy Pattern for Formatters**:
- Abstract base class `Formatter` defines the interface
- Concrete implementations: `JSONFormatter`, `CSVFormatter`, `YAMLFormatter`
- Factory function `get_formatter()` returns appropriate formatter instance
- Adding new formats requires: creating new Formatter subclass + registering in factory

**API Client with Pagination**:
- `DynatraceAPIClient` uses `requests.Session` for connection pooling and header management
- Automatic pagination handling in `get_entities()` by following `nextPageKey` tokens
- All requests include `Api-Token` authentication header

**Configuration Management**:
- Supports both YAML and JSON formats (detected by file extension)
- Two-step process: load file → validate structure
- Validation checks for required nested fields: `dynatrace.url` and `dynatrace.api_token`

### Data Flow
1. `main.py` loads config and creates `DynatraceExporter` instance
2. `DynatraceExporter.__init__()` creates `DynatraceAPIClient` with credentials
3. `export()` method iterates through configured entity types
4. For each entity: API client fetches data → formatter writes to file
5. Output files named: `{ENTITY_TYPE}.{format}` (e.g., `HOST.json`)

### Important Dynatrace API Details
- **Base URL format**: Must include protocol (https://), trailing slash is stripped in client
- **Entity selector**: Uses `type(ENTITY_TYPE)` format for filtering
- **API version**: Uses v2 endpoints (`/api/v2/entities`, `/api/v2/metrics/query`)
- **Pagination**: Response includes `nextPageKey` when more data available

### Configuration Structure
```yaml
dynatrace:
  url: "https://{environment-id}.live.dynatrace.com"
  api_token: "{token}"  # Requires entities.read + metrics.read permissions

export:
  entities: [HOST, SERVICE, APPLICATION]  # Entity type list
  metrics: ["builtin:host.cpu.usage"]     # Optional metrics list
```

### Extension Points
- **New output formats**: Subclass `Formatter` in `formatters.py` and add to factory
- **New data sources**: Add methods to `DynatraceAPIClient` for additional API endpoints
- **CSV flattening logic**: Modify `CSVFormatter._flatten_dict()` for nested structure handling

## File Organization
- `src/` - All source code modules
- `config/` - Configuration files (copy `config.example.yaml` to `config.yaml`)
- `tests/` - pytest test files (prefix `test_*.py`)
- `output/` - Default export directory (created automatically)

## Secrets Handling
API tokens should only be stored in `config/config.yaml` which is gitignored. Never commit tokens to version control.
