SubDaemon

🔍 Professional subdomain enumeration CLI tool for security assessments

SubDaemon is a high-performance, DNS-first subdomain enumeration tool designed for security professionals, bug bounty hunters, and penetration testers.
✨ Features

    DNS-First Strategy - Fast filtering via DNS resolution before HTTP checks

    Multi-threaded - Configurable thread pool (1-500 threads)

    IPv4/IPv6 Support - Full DNS resolution support

    Multiple Outputs - TXT, JSON, and detailed report formats

    Resume Capability - Continue interrupted scans

    Configuration Files - Save common settings in INI files

    Rate Limiting - Configurable delays for stealth

    Professional CLI - Works from anywhere with subdaemon command

🚀 Quick Start

bash
# Install
pip install -e .

# Basic scan
subdaemon example.com -w wordlist.txt

# Fast DNS-only mode
subdaemon example.com -w wordlist.txt --dns-only

# Verbose output
subdaemon example.com -w wordlist.txt -v

📋 Usage Examples

bash
# Help
subdaemon --help
subdaemon --examples

# Standard enumeration
subdaemon example.com -w wordlist.txt -t 100

# Aggressive scan
subdaemon example.com -w wordlist.txt -t 200 --delay 0.05

# DNS-only (fastest)
subdaemon example.com -w wordlist.txt --dns-only -t 300

# Resume scan
subdaemon example.com -w wordlist.txt --resume

# Use config file
subdaemon --config pentest.ini

📦 Installation
From Source

bash
git clone https://github.com/yourusername/subdaemon.git
cd subdaemon
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -e .

From PyPI (Coming Soon)

bash
pip install subdaemon

🔧 Requirements

    Python 3.8+

    requests

    urllib3

    dnspython

    tqdm

📊 Output Formats

SubDaemon automatically generates three output files:

    discovered_subdomains.txt - Plain text (for tools)

    discovered_subdomains.json - Structured data

    discovered_subdomains.report.txt - Human-readable report

🎯 Command Options
Option	Description
-w, --wordlist	Wordlist file (required)
-o, --output	Output filename
-t, --threads	Number of threads (1-500)
-T, --timeout	HTTP timeout (seconds)
--delay	Delay between requests
--dns-only	Only DNS resolution
--resume	Resume from checkpoint
--verify-ssl	Verify SSL certificates
-v, --verbose	Verbose output
--config	Configuration file
🛠️ Development

bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
pytest

# Format code
black subdaemon/

# Lint code
flake8 subdaemon/

📝 License

MIT License - see LICENSE file for details
🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests.
⚠️ Disclaimer

This tool is for authorized security testing only. Unauthorized access to computer systems is illegal.

Built for your cybersecurity career. 🛡️
