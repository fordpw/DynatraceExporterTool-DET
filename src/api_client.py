"""Dynatrace API client."""

import logging
from typing import Dict, Any, List
import requests


logger = logging.getLogger(__name__)


class DynatraceAPIClient:
    """Client for interacting with the Dynatrace API."""
    
    def __init__(self, base_url: str, api_token: str):
        """Initialize the API client.
        
        Args:
            base_url: Base URL for the Dynatrace environment
            api_token: API token for authentication
        """
        self.base_url = base_url.rstrip('/')
        self.api_token = api_token
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Api-Token {api_token}',
            'Content-Type': 'application/json'
        })
        
    def get_entities(self, entity_type: str, **params) -> List[Dict[str, Any]]:
        """Get entities of a specific type.
        
        Args:
            entity_type: Type of entity to retrieve
            **params: Additional query parameters
            
        Returns:
            List of entity dictionaries
        """
        url = f"{self.base_url}/api/v2/entities"
        params['entitySelector'] = f"type({entity_type})"
        
        logger.debug(f"Fetching entities: {entity_type}")
        response = self.session.get(url, params=params)
        response.raise_for_status()
        
        data = response.json()
        entities = data.get('entities', [])
        
        # Handle pagination
        while 'nextPageKey' in data:
            params['nextPageKey'] = data['nextPageKey']
            response = self.session.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            entities.extend(data.get('entities', []))
            
        return entities
    
    def get_metrics(self, metric_selector: str, **params) -> Dict[str, Any]:
        """Get metrics data.
        
        Args:
            metric_selector: Metric selector string
            **params: Additional query parameters
            
        Returns:
            Metrics data dictionary
        """
        url = f"{self.base_url}/api/v2/metrics/query"
        params['metricSelector'] = metric_selector
        
        logger.debug(f"Fetching metrics: {metric_selector}")
        response = self.session.get(url, params=params)
        response.raise_for_status()
        
        return response.json()
