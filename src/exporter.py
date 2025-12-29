"""Dynatrace data exporter."""

import logging
from pathlib import Path
from typing import Dict, Any, List
import json

from .api_client import DynatraceAPIClient
from .formatters import get_formatter


logger = logging.getLogger(__name__)


class DynatraceExporter:
    """Main exporter class for Dynatrace data."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize the exporter with configuration.
        
        Args:
            config: Configuration dictionary containing API credentials and settings
        """
        self.config = config
        self.api_client = DynatraceAPIClient(
            base_url=config['dynatrace']['url'],
            api_token=config['dynatrace']['api_token']
        )
        
    def export(self, output_dir: Path, export_format: str = 'json') -> None:
        """Export data from Dynatrace.
        
        Args:
            output_dir: Directory to write exported data
            export_format: Format for exported data (json, csv, yaml)
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        formatter = get_formatter(export_format)
        
        # Export entities based on configuration
        for entity_type in self.config.get('export', {}).get('entities', []):
            logger.info(f"Exporting {entity_type}")
            
            try:
                data = self.api_client.get_entities(entity_type)
                output_file = output_dir / f"{entity_type}.{export_format}"
                
                formatter.write(data, output_file)
                logger.info(f"Exported {len(data)} {entity_type} to {output_file}")
                
            except Exception as e:
                logger.error(f"Failed to export {entity_type}: {e}")
                raise
