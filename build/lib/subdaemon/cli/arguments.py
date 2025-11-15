"""
SubDaemon CLI - Arguments Parser
Handles all command-line arguments
"""

import argparse
from subdaemon import __version__


def create_parser():
    """Create and configure argument parser"""
    
    parser = argparse.ArgumentParser(
        prog='subdaemon',
        description='🔍 Professional subdomain enumeration tool for security assessments',
        epilog="""
Examples:
  # Basic enumeration
  subdaemon example.com -w wordlist.txt
  
  # Fast DNS-only scan
  subdaemon example.com -w wordlist.txt --dns-only -t 300
  
  # Aggressive scan with custom delay
  subdaemon example.com -w wordlist.txt -t 200 --delay 0.05
  
  # Resume interrupted scan
  subdaemon example.com -w wordlist.txt --resume
  
  # Use configuration file
  subdaemon --config pentest.ini

For more information, visit: https://github.com/mohammed-shanid/subdeamon
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    # POSITIONAL ARGUMENTS
    parser.add_argument(
        'domain',
        nargs='?',
        help='Target domain to enumerate (e.g., example.com)'
    )
    
    # INPUT/OUTPUT OPTIONS
    input_group = parser.add_argument_group('Input/Output Options')
    
    input_group.add_argument(
        '-w', '--wordlist',
        required=False,
        help='Path to wordlist file (required unless using --config)'
    )
    
    input_group.add_argument(
        '-o', '--output',
        default='discovered_subdomains.txt',
        help='Output file name (default: discovered_subdomains.txt)'
    )
    
    # PERFORMANCE OPTIONS
    perf_group = parser.add_argument_group('Performance Options')
    
    perf_group.add_argument(
        '-t', '--threads',
        type=int,
        default=50,
        metavar='N',
        help='Number of concurrent threads (default: 50)'
    )
    
    perf_group.add_argument(
        '-T', '--timeout',
        type=int,
        default=5,
        metavar='SEC',
        help='HTTP request timeout in seconds (default: 5)'
    )
    
    perf_group.add_argument(
        '--delay',
        type=float,
        default=0.1,
        metavar='SEC',
        help='Delay between requests in seconds (default: 0.1)'
    )
    
    # ENUMERATION MODE OPTIONS
    mode_group = parser.add_argument_group('Enumeration Mode Options')
    
    mode_group.add_argument(
        '--dns-only',
        action='store_true',
        help='Only perform DNS resolution (fastest mode)'
    )
    
    mode_group.add_argument(
        '--resume',
        action='store_true',
        help='Resume from previous scan checkpoint'
    )
    
    # SECURITY OPTIONS
    security_group = parser.add_argument_group('Security Options')
    
    security_group.add_argument(
        '--verify-ssl',
        action='store_true',
        help='Verify SSL certificates (default: disabled)'
    )
    
    # DISPLAY OPTIONS
    display_group = parser.add_argument_group('Display Options')
    
    display_group.add_argument(
        '--no-progress',
        action='store_true',
        help='Disable progress bar'
    )
    
    display_group.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Verbose output (debug logging)'
    )
    
    # CONFIGURATION OPTIONS
    config_group = parser.add_argument_group('Configuration Options')
    
    config_group.add_argument(
        '--config',
        metavar='FILE',
        help='Load configuration from INI file'
    )
    
    # INFORMATION OPTIONS
    info_group = parser.add_argument_group('Information Options')
    
    info_group.add_argument(
        '--version',
        action='version',
        version=f'%(prog)s {__version__}',
        help='Show program version'
    )
    
    return parser


def validate_arguments(args):
    """Validate parsed arguments"""
    
    errors = []
    
    # Check domain if not using config
    if not args.config and not args.domain:
        errors.append("Domain or --config is required")
    
    # Check wordlist if not using config
    if not args.config and not args.wordlist:
        errors.append("Wordlist (-w) or --config is required")
    
    # Validate thread count
    if args.threads < 1 or args.threads > 500:
        errors.append(f"Threads must be 1-500, got {args.threads}")
    
    # Validate timeout values
    if args.timeout < 1:
        errors.append(f"Timeout must be >= 1, got {args.timeout}")
    
    # Validate delay
    if args.delay < 0:
        errors.append(f"Delay cannot be negative, got {args.delay}")
    
    return errors
