"""Data formatters for export."""

import json
import csv
import yaml
from pathlib import Path
from typing import List, Dict, Any
from abc import ABC, abstractmethod


class Formatter(ABC):
    """Base class for data formatters."""
    
    @abstractmethod
    def write(self, data: List[Dict[str, Any]], output_path: Path) -> None:
        """Write data to file.
        
        Args:
            data: List of data dictionaries
            output_path: Path to output file
        """
        pass


class JSONFormatter(Formatter):
    """JSON formatter."""
    
    def write(self, data: List[Dict[str, Any]], output_path: Path) -> None:
        """Write data as JSON."""
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=2)


class CSVFormatter(Formatter):
    """CSV formatter."""
    
    def write(self, data: List[Dict[str, Any]], output_path: Path) -> None:
        """Write data as CSV."""
        if not data:
            return
        
        # Flatten nested dictionaries
        flat_data = [self._flatten_dict(item) for item in data]
        
        with open(output_path, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=flat_data[0].keys())
            writer.writeheader()
            writer.writerows(flat_data)
    
    def _flatten_dict(self, d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
        """Flatten nested dictionary."""
        items = []
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(self._flatten_dict(v, new_key, sep=sep).items())
            else:
                items.append((new_key, v))
        return dict(items)


class YAMLFormatter(Formatter):
    """YAML formatter."""
    
    def write(self, data: List[Dict[str, Any]], output_path: Path) -> None:
        """Write data as YAML."""
        with open(output_path, 'w') as f:
            yaml.dump(data, f, default_flow_style=False)


def get_formatter(format_type: str) -> Formatter:
    """Get formatter instance by type.
    
    Args:
        format_type: Format type (json, csv, yaml)
        
    Returns:
        Formatter instance
        
    Raises:
        ValueError: If format type is unsupported
    """
    formatters = {
        'json': JSONFormatter(),
        'csv': CSVFormatter(),
        'yaml': YAMLFormatter()
    }
    
    if format_type not in formatters:
        raise ValueError(f"Unsupported format: {format_type}")
    
    return formatters[format_type]
