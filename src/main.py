"""Main entry point for the Dynatrace Export Tool."""

import argparse
import logging
import sys
from pathlib import Path

from .exporter import DynatraceExporter
from .config import load_config


def setup_logging(verbose: bool = False) -> None:
    """Configure logging for the application."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description='Export data from Dynatrace',
        prog='DynatraceExportTool'
    )
    
    parser.add_argument(
        '-c', '--config',
        type=Path,
        required=True,
        help='Path to configuration file'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=Path,
        default=Path('output'),
        help='Output directory for exported data'
    )
    
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose logging'
    )
    
    parser.add_argument(
        '--format',
        choices=['json', 'csv', 'yaml'],
        default='json',
        help='Export format'
    )
    
    return parser.parse_args()


def main() -> int:
    """Main application entry point."""
    args = parse_args()
    setup_logging(args.verbose)
    
    logger = logging.getLogger(__name__)
    logger.info("Starting Dynatrace Export Tool")
    
    try:
        # Load configuration
        config = load_config(args.config)
        logger.info(f"Loaded configuration from {args.config}")
        
        # Initialize exporter
        exporter = DynatraceExporter(config)
        
        # Perform export
        logger.info(f"Exporting data to {args.output}")
        exporter.export(
            output_dir=args.output,
            export_format=args.format
        )
        
        logger.info("Export completed successfully")
        return 0
        
    except Exception as e:
        logger.error(f"Export failed: {e}", exc_info=args.verbose)
        return 1


if __name__ == '__main__':
    sys.exit(main())
