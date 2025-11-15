#!/usr/bin/env python3
"""
SubDaemon - Advanced Subdomain Enumeration Core
Efficient implementation with all CLI features
"""

import logging
import random
import socket
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from threading import Lock
from time import sleep, time
from typing import List, Optional, Set, Tuple

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import urllib3

# Suppress SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Try to import dnspython for better DNS performance
try:
    import dns.resolver
    DNS_AVAILABLE = True
except ImportError:
    DNS_AVAILABLE = False

# Configuration
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
]

VALID_STATUS_CODES = {200, 201, 204, 301, 302, 303, 307, 308, 401, 403, 405, 500, 502, 503}


class SubdomainEnumerator:
    """
    Efficient subdomain enumeration with DNS-first strategy
    """
    
    def __init__(self, domain, wordlist, output, threads=50,
                 timeout=5, verify_ssl=False, delay=0.1, verbose=False,
                 dns_only=False, show_progress=True, quiet=False, resume=False):
        """
        Initialize SubdomainEnumerator
        
        Args:
            domain: Target domain
            wordlist: Path to wordlist file
            output: Output file path
            threads: Number of concurrent threads
            timeout: Request timeout in seconds
            verify_ssl: Verify SSL certificates
            delay: Delay between requests
            verbose: Enable verbose logging
            dns_only: Only perform DNS resolution
            show_progress: Show progress bar
            quiet: Suppress output
            resume: Resume from previous run
        """
        self.domain = domain.lower().strip()
        self.wordlist = wordlist
        self.output = output
        self.threads = threads
        self.timeout = timeout
        self.verify_ssl = verify_ssl
        self.delay = delay
        self.verbose = verbose
        self.dns_only = dns_only
        self.show_progress = show_progress
        self.quiet = quiet
        self.resume = resume
        
        # State management
        self.found_subdomains = set()
        self.checked_subdomains = set()
        self.lock = Lock()
        self.start_time = time()
        
        # Statistics
        self.stats = {
            'total': 0,
            'checked': 0,
            'found': 0,
            'dns_resolved': 0
        }
        
        # Setup
        self._setup_logging()
        self._setup_session()
        
        self.logger = logging.getLogger(__name__)
        self.logger.debug("SubDaemon initialized")
    
    def _setup_logging(self):
        """Configure logging"""
        level = logging.DEBUG if self.verbose else logging.INFO
        
        if not self.quiet:
            logging.basicConfig(
                level=level,
                format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
        else:
            logging.basicConfig(level=logging.ERROR)
    
    def _setup_session(self):
        """Create requests session with connection pooling"""
        self.session = requests.Session()
        
        retry_strategy = Retry(
            total=2,
            backoff_factor=0.3,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET"]
        )
        
        adapter = HTTPAdapter(
            max_retries=retry_strategy,
            pool_connections=self.threads,
            pool_maxsize=self.threads * 2
        )
        
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
    
    def cleanup(self):
        """Clean up resources"""
        if hasattr(self, 'session'):
            self.session.close()
    
    def get_headers(self):
        """Generate random headers"""
        return {
            'User-Agent': random.choice(USER_AGENTS),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Connection': 'keep-alive',
        }
    
    def resolve_dns(self, hostname: str) -> Tuple[Optional[str], Optional[str]]:
        """
        Resolve DNS with IPv4 and IPv6 support
        Returns: (ipv4, ipv6) tuple
        """
        ipv4, ipv6 = None, None
        
        if DNS_AVAILABLE:
            try:
                resolver = dns.resolver.Resolver()
                resolver.timeout = 2
                resolver.lifetime = 2
                
                # Try IPv4
                try:
                    answers = resolver.resolve(hostname, 'A')
                    if answers:
                        ipv4 = str(answers[0])
                except Exception:
                    pass
                
                # Try IPv6
                try:
                    answers = resolver.resolve(hostname, 'AAAA')
                    if answers:
                        ipv6 = str(answers[0])
                except Exception:
                    pass
                    
            except Exception as e:
                self.logger.debug(f"DNS resolution failed for {hostname}: {e}")
        else:
            # Fallback to socket
            try:
                ipv4 = socket.gethostbyname(hostname)
            except socket.gaierror:
                pass
        
        if ipv4 or ipv6:
            with self.lock:
                self.stats['dns_resolved'] += 1
        
        return ipv4, ipv6
    
    def check_http(self, full_domain: str, protocol: str) -> Optional[int]:
        """Check HTTP/HTTPS endpoint"""
        url = f"{protocol}://{full_domain}"
        response = None
        
        try:
            # Try HEAD first, fallback to GET
            for method in ['HEAD', 'GET']:
                try:
                    if method == 'HEAD':
                        response = self.session.head(
                            url,
                            timeout=self.timeout,
                            verify=self.verify_ssl,
                            allow_redirects=True,
                            headers=self.get_headers()
                        )
                    else:
                        response = self.session.get(
                            url,
                            timeout=self.timeout,
                            verify=self.verify_ssl,
                            allow_redirects=True,
                            headers=self.get_headers(),
                            stream=True
                        )
                    
                    if response.status_code in VALID_STATUS_CODES:
                        return response.status_code
                    
                    break  # HEAD worked, don't try GET
                    
                except requests.exceptions.RequestException:
                    if method == 'GET':
                        raise
                    continue
                finally:
                    if response:
                        response.close()
                        
        except requests.exceptions.RequestException as e:
            self.logger.debug(f"Request error {url}: {e}")
        
        return None
    
    def check_subdomain(self, subdomain: str):
        """Main subdomain checking logic"""
        if self.delay > 0:
            sleep(self.delay)
        
        try:
            full_domain = f"{subdomain}.{self.domain}"
            
            # Step 1: DNS Resolution (fast filter)
            ipv4, ipv6 = self.resolve_dns(full_domain)
            
            if not ipv4 and not ipv6:
                with self.lock:
                    self.stats['checked'] += 1
                return
            
            self.logger.debug(f"DNS resolved: {full_domain} -> {ipv4}")
            
            # DNS-only mode
            if self.dns_only:
                with self.lock:
                    self.found_subdomains.add(full_domain)
                    self.stats['found'] += 1
                    self.stats['checked'] += 1
                
                if not self.quiet and not self.show_progress:
                    print(f"[+] {full_domain} -> {ipv4}")
                
                return
            
            # Step 2: HTTP/HTTPS checks
            protocols_found = []
            for protocol in ['https', 'http']:
                status_code = self.check_http(full_domain, protocol)
                if status_code:
                    protocols_found.append((protocol, status_code))
            
            # Store if any protocol works
            if protocols_found:
                with self.lock:
                    self.found_subdomains.add(full_domain)
                    self.stats['found'] += 1
                
                if not self.quiet and not self.show_progress:
                    proto_str = ', '.join([f"{p[0]}:{p[1]}" for p in protocols_found])
                    print(f"[+] {full_domain} [{proto_str}]")
                
                self.logger.info(f"Found: {full_domain}")
            
        except Exception as e:
            self.logger.error(f"Error checking {subdomain}: {e}")
        finally:
            with self.lock:
                self.stats['checked'] += 1
                if self.resume:
                    self.checked_subdomains.add(subdomain)
    
    def load_wordlist(self) -> List[str]:
        """Load wordlist efficiently"""
        try:
            wordlist_path = Path(self.wordlist)
            
            if not wordlist_path.exists():
                raise FileNotFoundError(f"Wordlist not found: {self.wordlist}")
            
            seen = set()
            wordlist = []
            
            with open(wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    line = line.strip().lower()
                    
                    if not line or line.startswith('#'):
                        continue
                    
                    if line not in seen:
                        seen.add(line)
                        wordlist.append(line)
            
            self.logger.info(f"Loaded {len(wordlist)} unique subdomains")
            return wordlist
            
        except Exception as e:
            self.logger.error(f"Error loading wordlist: {e}")
            raise
    
    def print_progress(self):
        """Print progress information"""
        if not self.show_progress or self.quiet:
            return
        
        elapsed = time() - self.start_time
        rate = self.stats['checked'] / elapsed if elapsed > 0 else 0
        percent = (self.stats['checked'] / self.stats['total'] * 100) if self.stats['total'] > 0 else 0
        
        progress = (
            f"\rProgress: {self.stats['checked']}/{self.stats['total']} ({percent:.1f}%) | "
            f"Found: {self.stats['found']} | "
            f"DNS: {self.stats['dns_resolved']} | "
            f"Rate: {rate:.1f}/s"
        )
        
        sys.stdout.write(f"{progress:<100}")
        sys.stdout.flush()
    
    def run(self):
        """Execute subdomain enumeration"""
        try:
            # Load wordlist
            wordlist = self.load_wordlist()
            self.stats['total'] = len(wordlist)
            
            if self.stats['total'] == 0:
                self.logger.warning("Empty wordlist!")
                return
            
            mode = "DNS-only" if self.dns_only else "Full HTTP/HTTPS"
            self.logger.info(f"Starting {mode} enumeration for {self.domain}")
            self.logger.info(f"Using {self.threads} threads with {self.delay}s delay")
            
            # Execute enumeration
            with ThreadPoolExecutor(max_workers=self.threads) as executor:
                futures = {
                    executor.submit(self.check_subdomain, subdomain): subdomain 
                    for subdomain in wordlist
                }
                
                for future in as_completed(futures):
                    try:
                        future.result()
                        self.print_progress()
                    except Exception as e:
                        subdomain = futures[future]
                        self.logger.error(f"Error processing {subdomain}: {e}")
            
            if self.show_progress:
                print()  # New line after progress
            
            self.save_results()
            self.print_summary()
            
        except KeyboardInterrupt:
            print("\n\n[!] Interrupted by user")
            self.save_results()
            self.print_summary()
        except Exception as e:
            self.logger.error(f"Fatal error: {e}")
            raise
        finally:
            self.cleanup()
    
    def save_results(self):
        """Save discovered subdomains"""
        if not self.found_subdomains:
            self.logger.warning("No subdomains found")
            return
        
        try:
            output_path = Path(self.output)
            
            with self.lock:
                with open(output_path, 'w', encoding='utf-8') as f:
                    for subdomain in sorted(self.found_subdomains):
                        f.write(f"{subdomain}\n")
                
                self.logger.info(f"Results saved to {output_path.absolute()}")
                
        except Exception as e:
            self.logger.error(f"Error saving results: {e}")
    
    def print_summary(self):
        """Print enumeration summary"""
        if self.quiet:
            return
        
        elapsed = time() - self.start_time
        
        print(f"\n{'='*70}")
        print(f"ENUMERATION COMPLETE")
        print(f"{'='*70}")
        print(f"Total Checked: {self.stats['checked']}/{self.stats['total']}")
        print(f"DNS Resolved: {self.stats['dns_resolved']}")
        print(f"Subdomains Found: {self.stats['found']}")
        print(f"Time Elapsed: {elapsed:.2f}s")
        
        if elapsed > 0:
            print(f"Average Rate: {self.stats['checked']/elapsed:.2f} checks/second")
        
        print(f"Results File: {Path(self.output).absolute()}")
        print(f"{'='*70}\n")


def main():
    """Main entry point for standalone usage"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='SubDaemon - Advanced Subdomain Enumeration Tool'
    )
    parser.add_argument('domain', help='Target domain')
    parser.add_argument('-w', '--wordlist', required=True,
                        help='Path to wordlist file')
    parser.add_argument('-o', '--output', default='discovered_subdomains.txt',
                        help='Output file name')
    parser.add_argument('-t', '--threads', type=int, default=50,
                        help='Number of worker threads')
    parser.add_argument('-T', '--timeout', type=int, default=5,
                        help='Request timeout in seconds')
    parser.add_argument('--verify-ssl', action='store_true',
                        help='Verify SSL certificates')
    parser.add_argument('--delay', type=float, default=0.1,
                        help='Delay between requests (seconds)')
    parser.add_argument('--dns-only', action='store_true',
                        help='Only perform DNS resolution')
    parser.add_argument('--no-progress', action='store_true',
                        help='Disable progress bar')
    parser.add_argument('-q', '--quiet', action='store_true',
                        help='Quiet mode')
    parser.add_argument('--resume', action='store_true',
                        help='Resume from previous run')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Verbose output')
    
    args = parser.parse_args()
    
    try:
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
        
        enumerator.run()
        
    except KeyboardInterrupt:
        print("\n[!] Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
