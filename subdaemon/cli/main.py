#!/usr/bin/env python3
"""
SubDaemon CLI - Main Entry Point
Professional Subdomain Enumeration Framework
Author: mohammed-shanid
"""

import sys
import logging
from subdaemon.core.enumerator import SubdomainEnumerator


class Colors:
    """ANSI color codes for terminal output"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    ENDC = '\033[0m'
    
    @staticmethod
    def disable():
        """Disable colors (for piping/logging)"""
        Colors.RED = ''
        Colors.GREEN = ''
        Colors.YELLOW = ''
        Colors.BLUE = ''
        Colors.MAGENTA = ''
        Colors.CYAN = ''
        Colors.WHITE = ''
        Colors.BOLD = ''
        Colors.UNDERLINE = ''
        Colors.ENDC = ''


def print_banner():
    """Elite hacker-style ASCII banner"""
    banner = f"""{Colors.RED}
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║    {Colors.YELLOW}░██████╗██╗░░░██╗██████╗░██████╗░░█████╗░███████╗███╗░░░███╗░█████╗░███╗░░██╗{Colors.RED}  ║
║    {Colors.YELLOW}██╔════╝██║░░░██║██╔══██╗██╔══██╗██╔══██╗██╔════╝████╗░████║██╔══██╗████╗░██║{Colors.RED}  ║
║    {Colors.YELLOW}╚█████╗░██║░░░██║██████╦╝██║░░██║███████║█████╗░░██╔████╔██║██║░░██║██╔██╗██║{Colors.RED}  ║
║    {Colors.YELLOW}░╚═══██╗██║░░░██║██╔══██╗██║░░██║██╔══██║██╔══╝░░██║╚██╔╝██║██║░░██║██║╚████║{Colors.RED}  ║
║    {Colors.YELLOW}██████╔╝╚██████╔╝██████╦╝██████╔╝██║░░██║███████╗██║░╚═╝░██║╚█████╔╝██║░╚███║{Colors.RED}  ║
║    {Colors.YELLOW}╚═════╝░░╚═════╝░╚═════╝░╚═════╝░╚═╝░░╚═╝╚══════╝╚═╝░░░░░╚═╝░╚════╝░╚═╝░░╚══╝{Colors.RED}  ║
║                                                                          ║
║  {Colors.CYAN}┌────────────────────────────────────────────────────────────────────┐{Colors.RED}  ║
║  {Colors.CYAN}│{Colors.GREEN}      [ AUTOMATED SUBDOMAIN RECONNAISSANCE FRAMEWORK ]          {Colors.CYAN}│{Colors.RED}  ║
║  {Colors.CYAN}└────────────────────────────────────────────────────────────────────┘{Colors.RED}  ║
║                                                                          ║
║  {Colors.GREEN}[+]{Colors.WHITE} Version      : {Colors.CYAN}v1.0.0 - Production Release{Colors.RED}                          ║
║  {Colors.GREEN}[+]{Colors.WHITE} Author       : {Colors.YELLOW}mohammed-shanid{Colors.RED}                                       ║
║  {Colors.GREEN}[+]{Colors.WHITE} GitHub       : {Colors.BLUE}github.com/mohammed-shanid/subdeamon{Colors.RED}                 ║
║  {Colors.GREEN}[+]{Colors.WHITE} Mode         : {Colors.YELLOW}DNS-First Enumeration{Colors.RED}                                  ║
║  {Colors.GREEN}[+]{Colors.WHITE} Features     : {Colors.GREEN}Multi-Thread | IPv6 | Stealth{Colors.RED}                  ║
║  {Colors.GREEN}[+]{Colors.WHITE} Status       : {Colors.GREEN}⚡ READY FOR RECON{Colors.RED}                                        ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝
{Colors.ENDC}"""
    print(banner)


def print_usage_hint():
    """Print quick usage hint"""
    hint = f"""
{Colors.CYAN}[•]{Colors.WHITE} Quick Start:
    {Colors.GREEN}subdaemon{Colors.WHITE} target.com {Colors.YELLOW}-w{Colors.WHITE} wordlist.txt {Colors.YELLOW}--dns-only{Colors.WHITE}
    {Colors.GREEN}subdaemon{Colors.WHITE} target.com {Colors.YELLOW}-w{Colors.WHITE} wordlist.txt {Colors.YELLOW}-t{Colors.WHITE} 100 {Colors.YELLOW}-v{Colors.WHITE}

{Colors.CYAN}[•]{Colors.WHITE} For help: {Colors.GREEN}subdaemon --help{Colors.ENDC}
"""
    print(hint)


def main():
    """Main CLI entry point"""
    import argparse
    
    # Parse arguments
    parser = argparse.ArgumentParser(
        description=f'{Colors.GREEN}SubDaemon{Colors.ENDC} - Professional Subdomain Enumeration Framework',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
{Colors.CYAN}Examples:{Colors.ENDC}
  {Colors.GREEN}# Fast DNS-only reconnaissance{Colors.ENDC}
  subdaemon target.com -w wordlist.txt --dns-only -t 300

  {Colors.GREEN}# Full HTTP/HTTPS enumeration with verbose output{Colors.ENDC}
  subdaemon target.com -w wordlist.txt -t 100 -v

  {Colors.GREEN}# Stealth mode with delays{Colors.ENDC}
  subdaemon target.com -w wordlist.txt --delay 0.5

  {Colors.GREEN}# Resume interrupted scan{Colors.ENDC}
  subdaemon target.com -w wordlist.txt --resume

{Colors.YELLOW}Author:{Colors.ENDC} mohammed-shanid
{Colors.YELLOW}GitHub:{Colors.ENDC} https://github.com/mohammed-shanid/subdeamon
        """
    )
    
    # Positional arguments
    parser.add_argument('domain', nargs='?', help='Target domain (e.g., example.com)')
    
    # Required arguments
    required = parser.add_argument_group(f'{Colors.RED}Required Arguments{Colors.ENDC}')
    required.add_argument('-w', '--wordlist', required=False,
                         help='Path to subdomain wordlist file')
    
    # Output options
    output_group = parser.add_argument_group(f'{Colors.CYAN}Output Options{Colors.ENDC}')
    output_group.add_argument('-o', '--output', default='discovered_subdomains.txt',
                             help='Output filename (default: discovered_subdomains.txt)')
    
    # Performance options
    perf_group = parser.add_argument_group(f'{Colors.YELLOW}Performance Options{Colors.ENDC}')
    perf_group.add_argument('-t', '--threads', type=int, default=50,
                           help='Number of concurrent threads (default: 50)')
    perf_group.add_argument('-T', '--timeout', type=int, default=5,
                           help='HTTP timeout in seconds (default: 5)')
    perf_group.add_argument('--delay', type=float, default=0.1,
                           help='Delay between requests in seconds (default: 0.1)')
    
    # Enumeration modes
    mode_group = parser.add_argument_group(f'{Colors.GREEN}Enumeration Modes{Colors.ENDC}')
    mode_group.add_argument('--dns-only', action='store_true',
                           help='DNS resolution only (fastest mode)')
    mode_group.add_argument('--verify-ssl', action='store_true',
                           help='Verify SSL certificates (default: disabled)')
    mode_group.add_argument('--resume', action='store_true',
                           help='Resume from previous checkpoint')
    
    # Display options
    display_group = parser.add_argument_group(f'{Colors.MAGENTA}Display Options{Colors.ENDC}')
    display_group.add_argument('--no-progress', action='store_true',
                              help='Disable progress bar')
    display_group.add_argument('-q', '--quiet', action='store_true',
                              help='Minimal output mode')
    display_group.add_argument('-v', '--verbose', action='store_true',
                              help='Verbose debug output')
    display_group.add_argument('--no-color', action='store_true',
                              help='Disable colored output')
    
    args = parser.parse_args()
    
    # Disable colors if requested
    if args.no_color:
        Colors.disable()
    
    # Show banner if no args or missing required
    if not args.domain or not args.wordlist:
        print_banner()
        if not args.domain and not args.wordlist:
            print_usage_hint()
        else:
            parser.print_help()
        sys.exit(0)
    
    # Configure logging
    log_level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(
        level=log_level,
        format=f'{Colors.CYAN}%(asctime)s{Colors.ENDC} - {Colors.YELLOW}%(name)s{Colors.ENDC} - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    logger = logging.getLogger('subdaemon')
    
    # Print banner in verbose mode
    if args.verbose:
        print_banner()
    
    # Log initialization
    logger.debug(f"{Colors.GREEN}[+]{Colors.ENDC} SubDaemon v1.0.0 initialized")
    logger.debug(f"{Colors.GREEN}[+]{Colors.ENDC} Target domain: {Colors.CYAN}{args.domain}{Colors.ENDC}")
    logger.debug(f"{Colors.GREEN}[+]{Colors.ENDC} Wordlist: {Colors.YELLOW}{args.wordlist}{Colors.ENDC}")
    logger.debug(f"{Colors.GREEN}[+]{Colors.ENDC} Threads: {Colors.CYAN}{args.threads}{Colors.ENDC}")
    logger.debug(f"{Colors.GREEN}[+]{Colors.ENDC} Mode: {Colors.YELLOW}{'DNS-only' if args.dns_only else 'Full HTTP/HTTPS'}{Colors.ENDC}")
    
    try:
        # Print scan header
        if not args.quiet:
            print(f"\n{Colors.CYAN}{'═' * 70}{Colors.ENDC}")
            print(f"{Colors.GREEN}[▶]{Colors.WHITE} Starting enumeration for: {Colors.YELLOW}{args.domain}{Colors.ENDC}")
            print(f"{Colors.GREEN}[▶]{Colors.WHITE} Mode: {Colors.CYAN}{'DNS-only' if args.dns_only else 'Full'}{Colors.ENDC}")
            print(f"{Colors.GREEN}[▶]{Colors.WHITE} Threads: {Colors.CYAN}{args.threads}{Colors.ENDC}")
            print(f"{Colors.CYAN}{'═' * 70}{Colors.ENDC}\n")
        
        # Create enumerator
        enumerator = SubdomainEnumerator(
            domain=args.domain,
            wordlist=args.wordlist,
            output=args.output,
            threads=args.threads,
            timeout=args.timeout,
            verify_ssl=args.verify_ssl,
            delay=args.delay,
            verbose=args.verbose,
            dns_only=args.dns_only,
            show_progress=not args.no_progress,
            quiet=args.quiet,
            resume=args.resume
        )
        
        # Run enumeration
        enumerator.run()
        
        # Success message
        if not args.quiet:
            print(f"\n{Colors.GREEN}[✓]{Colors.WHITE} Enumeration complete! Results saved.{Colors.ENDC}\n")
        
        sys.exit(0)
        
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}[!]{Colors.WHITE} Scan interrupted by user{Colors.ENDC}")
        print(f"{Colors.CYAN}[•]{Colors.WHITE} Partial results may be saved{Colors.ENDC}\n")
        sys.exit(130)
        
    except FileNotFoundError as e:
        print(f"\n{Colors.RED}[✗]{Colors.WHITE} File not found: {e}{Colors.ENDC}\n")
        sys.exit(1)
        
    except Exception as e:
        print(f"\n{Colors.RED}[✗]{Colors.WHITE} Error: {e}{Colors.ENDC}")
        if args.verbose:
            import traceback
            print(f"\n{Colors.YELLOW}[Debug Trace]{Colors.ENDC}")
            traceback.print_exc()
        print()
        sys.exit(1)


if __name__ == '__main__':
    main()
