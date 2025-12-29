"""Configuration management."""

import logging
from pathlib import Path
from typing import Dict, Any
import yaml
import json


logger = logging.getLogger(__name__)


def load_config(config_path: Path) -> Dict[str, Any]:
    """Load configuration from file.
    
    Args:
        config_path: Path to configuration file (YAML or JSON)
        
    Returns:
        Configuration dictionary
        
    Raises:
        FileNotFoundError: If config file doesn't exist
        ValueError: If config file format is unsupported or invalid
    """
    config_path = Path(config_path)
    
    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
    
    logger.debug(f"Loading configuration from {config_path}")
    
    with open(config_path, 'r') as f:
        if config_path.suffix in ['.yaml', '.yml']:
            config = yaml.safe_load(f)
        elif config_path.suffix == '.json':
            config = json.load(f)
        else:
            raise ValueError(f"Unsupported config format: {config_path.suffix}")
    
    # Validate required fields
    validate_config(config)
    
    return config


def validate_config(config: Dict[str, Any]) -> None:
    """Validate configuration structure.
    
    Args:
        config: Configuration dictionary
        
    Raises:
        ValueError: If required fields are missing
    """
    required_fields = ['dynatrace']
    
    for field in required_fields:
        if field not in config:
            raise ValueError(f"Missing required config field: {field}")
    
    dynatrace_config = config['dynatrace']
    if 'url' not in dynatrace_config:
        raise ValueError("Missing required field: dynatrace.url")
    if 'api_token' not in dynatrace_config:
        raise ValueError("Missing required field: dynatrace.api_token")
