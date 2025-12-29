# DynatraceExportTool-DET

A Python-based tool for exporting data from Dynatrace monitoring platform. This tool allows you to extract entities, metrics, and other monitoring data from your Dynatrace environment in various formats (JSON, CSV, YAML).

## Features

- Export Dynatrace entities (hosts, services, applications, etc.)
- Support for multiple export formats (JSON, CSV, YAML)
- Configurable via YAML or JSON configuration files
- Pagination handling for large datasets
- Command-line interface for easy automation
- Extensible architecture for custom formatters

## Prerequisites

- Python 3.8 or higher
- Dynatrace environment URL
- Dynatrace API token with appropriate permissions:
  - `entities.read`
  - `metrics.read`

## Installation

### From Source

1. Clone the repository:
```bash
git clone https://github.com/yourusername/DynatraceExportTool-DET.git
cd DynatraceExportTool-DET
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install the package:
```bash
pip install -e .
```

## Configuration

1. Copy the example configuration file:
```bash
cp config/config.example.yaml config/config.yaml
```

2. Edit `config/config.yaml` with your Dynatrace details:
```yaml
dynatrace:
  url: "https://your-environment.dynatrace.com"
  api_token: "your-api-token-here"

export:
  entities:
    - HOST
    - SERVICE
    - APPLICATION
```

## Usage

### Basic Usage

Export data using default settings (JSON format):
```bash
dynatrace-export -c config/config.yaml
```

### Specify Output Directory

```bash
dynatrace-export -c config/config.yaml -o /path/to/output
```

### Export in Different Formats

Export as CSV:
```bash
dynatrace-export -c config/config.yaml --format csv
```

Export as YAML:
```bash
dynatrace-export -c config/config.yaml --format yaml
```

### Verbose Logging

Enable detailed logging for troubleshooting:
```bash
dynatrace-export -c config/config.yaml -v
```

## Command-Line Options

```
usage: DynatraceExportTool [-h] -c CONFIG [-o OUTPUT] [-v] [--format {json,csv,yaml}]

Export data from Dynatrace

optional arguments:
  -h, --help            show this help message and exit
  -c CONFIG, --config CONFIG
                        Path to configuration file
  -o OUTPUT, --output OUTPUT
                        Output directory for exported data
  -v, --verbose         Enable verbose logging
  --format {json,csv,yaml}
                        Export format
```

## Project Structure

```
DynatraceExportTool-DET/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── main.py               # CLI entry point
│   ├── exporter.py           # Main exporter logic
│   ├── api_client.py         # Dynatrace API client
│   ├── config.py             # Configuration management
│   └── formatters.py         # Output formatters
├── tests/
│   ├── __init__.py
│   └── test_config.py        # Configuration tests
├── config/
│   └── config.example.yaml   # Example configuration
├── docs/                     # Documentation
├── requirements.txt          # Python dependencies
├── setup.py                  # Package setup
├── pytest.ini                # Test configuration
├── .gitignore
└── README.md
```

## Development

### Running Tests

```bash
pytest
```

### Running Tests with Coverage

```bash
pip install pytest-cov
pytest --cov=src tests/
```

## Entity Types

Common Dynatrace entity types you can export:

- `HOST` - Monitored hosts
- `SERVICE` - Services and microservices
- `APPLICATION` - Applications
- `PROCESS_GROUP` - Process groups
- `PROCESS_GROUP_INSTANCE` - Process group instances
- `SYNTHETIC_TEST` - Synthetic monitors
- `HTTP_CHECK` - HTTP monitors

## Troubleshooting

### Authentication Errors

If you encounter authentication errors:
- Verify your API token is correct
- Ensure the token has required permissions
- Check that the Dynatrace URL is correct (include `https://`)

### No Data Exported

If no data is exported:
- Verify entity types exist in your environment
- Check the export configuration in your config file
- Enable verbose logging with `-v` flag

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on the GitHub repository.
