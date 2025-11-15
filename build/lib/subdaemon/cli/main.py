#!/usr/bin/env python3
"""
SubDaemon CLI - Main Entry Point
"""

import sys
from subdaemon.core.enumerator import SubdomainEnumerator


def print_banner():
    """Print ASCII banner"""
    banner = """
    ╔═══════════════════════════════════════════════════════════╗
    ║                                                           ║
    ║              🔍 SubDaemon CLI Tool v1.0.0                  ║
    ║                                                           ║
    ║     Professional Subdomain Enumeration & Discovery       ║
    ║                                                           ║
    ║  DNS-First • Multi-threaded • IPv6 Support • Stealthy   ║
    ║                                                           ║
    ║  GitHub: https://github.com/yourusername/subdaemon      ║
    ║                                                           ║
    ╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def main():
    """Main CLI entry point"""
    import argparse
    import logging
    
    # Print banner
    print_banner()
    
    # Parse arguments
    parser = argparse.ArgumentParser(
        description='SubDaemon - Professional Subdomain Enumeration',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument('domain', help='Target domain')
    parser.add_argument('-w', '--wordlist', required=True,
                        help='Path to wordlist file')
    parser.add_argument('-o', '--output', default='discovered_subdomains.txt',
                        help='Output file name')
    parser.add_argument('-t', '--threads', type=int, default=50,
                        help='Number of threads (default: 50)')
    parser.add_argument('-T', '--timeout', type=int, default=5,
                        help='Timeout in seconds (default: 5)')
    parser.add_argument('--verify-ssl', action='store_true',
                        help='Verify SSL certificates')
    parser.add_argument('--delay', type=float, default=0.1,
                        help='Delay between requests (default: 0.1)')
    parser.add_argument('--dns-only', action='store_true',
                        help='Only perform DNS resolution (faster)')
    parser.add_argument('--no-progress', action='store_true',
                        help='Disable progress bar')
    parser.add_argument('-q', '--quiet', action='store_true',
                        help='Quiet mode')
    parser.add_argument('--resume', action='store_true',
                        help='Resume from previous run')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Verbose output')
    
    args = parser.parse_args()
    
    # Configure logging
    logger = logging.getLogger('subdaemon')
    logger.debug(f"SubDaemon v1.0.0 initialized")
    logger.debug(f"Target domain: {args.domain}")
    logger.debug(f"Wordlist: {args.wordlist}")
    logger.debug(f"Threads: {args.threads}")
    logger.debug(f"Mode: {'DNS-only' if args.dns_only else 'Full'}")
    
    try:
        # Create enumerator with all parameters
        enumerator = SubdomainEnumerator(
            domain=args.domain,
            wordlist=args.wordlist,
            output=args.output,
            threads=args.threads,
            timeout=args.timeout,
            verify_ssl=args.verify_ssl,
            delay=args.delay,
            verbose=args.verbose,
            dns_only=args.dns_only,              # ✅ Now supported
            show_progress=not args.no_progress,  # ✅ Now supported
            quiet=args.quiet,                    # ✅ Now supported
            resume=args.resume                   # ✅ Now supported
        )
        
        # Run enumeration
        enumerator.run()
        
        sys.exit(0)
        
    except KeyboardInterrupt:
        print("\n\n[!] Interrupted by user")
        sys.exit(0)
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
