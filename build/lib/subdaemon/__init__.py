"""
SubDaemon - Professional Subdomain Enumeration CLI Tool
Package initialization
"""

__version__ = "1.0.0"
__author__ = "mohammed-shanid"
__email__ = "hackerdude5488@gmail.com"
__description__ = "Professional subdomain enumeration tool for security assessments"

# Version info
VERSION = "1.0.0"
BUILD = "stable"

# Package metadata
PACKAGE_NAME = "subdaemon"
PACKAGE_URL = "https://github.com/mohammed-shanid/subdeamon"
ISSUES_URL = "https://github.com/mohammed-shanid/subdeamon/issues"

from subdaemon.core.enumerator import SubdomainEnumerator

__all__ = [
    "__version__",
    "__author__",
    "SubdomainEnumerator",
    "PACKAGE_NAME",
    "PACKAGE_URL",
]
