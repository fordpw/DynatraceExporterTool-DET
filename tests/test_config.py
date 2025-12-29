"""Tests for configuration management."""

import pytest
from pathlib import Path
import tempfile
import json

from src.config import load_config, validate_config


def test_load_json_config():
    """Test loading JSON configuration."""
    config_data = {
        "dynatrace": {
            "url": "https://example.dynatrace.com",
            "api_token": "test_token"
        }
    }
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        json.dump(config_data, f)
        temp_path = Path(f.name)
    
    try:
        config = load_config(temp_path)
        assert config == config_data
    finally:
        temp_path.unlink()


def test_validate_config_missing_fields():
    """Test config validation with missing fields."""
    with pytest.raises(ValueError, match="Missing required config field"):
        validate_config({})
    
    with pytest.raises(ValueError, match="Missing required field: dynatrace.url"):
        validate_config({"dynatrace": {"api_token": "test"}})


def test_validate_config_valid():
    """Test config validation with valid config."""
    config = {
        "dynatrace": {
            "url": "https://example.dynatrace.com",
            "api_token": "test_token"
        }
    }
    
    # Should not raise
    validate_config(config)
