#!/bin/bash
#
# SubDaemon - Complete Project Structure Setup Script
# Creates all directories and files needed for the CLI tool
#
# Usage: bash setup.sh
#

set -e

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║          SubDaemon CLI Tool - Project Setup Script             ║"
echo "║        Professional Subdomain Enumeration Tool                 ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Color codes for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get current directory
PROJECT_ROOT="$(pwd)"
PROJECT_NAME="subdaemon"

echo -e "${BLUE}[*]${NC} Creating project structure for ${YELLOW}${PROJECT_NAME}${NC}..."
echo ""

# Create main project directory
echo -e "${BLUE}[*]${NC} Creating root directories..."
mkdir -p "${PROJECT_NAME}"
mkdir -p "${PROJECT_NAME}/cli"
mkdir -p "${PROJECT_NAME}/core"
mkdir -p "${PROJECT_NAME}/utils"
mkdir -p "${PROJECT_NAME}/output"
mkdir -p "${PROJECT_NAME}/dns"
mkdir -p tests
mkdir -p docs
mkdir -p wordlists
mkdir -p .github/workflows

echo -e "${GREEN}[✓]${NC} Root directories created"
echo ""

# Create __init__.py files for packages
echo -e "${BLUE}[*]${NC} Creating Python package files..."
touch "${PROJECT_NAME}/__init__.py"
touch "${PROJECT_NAME}/cli/__init__.py"
touch "${PROJECT_NAME}/core/__init__.py"
touch "${PROJECT_NAME}/utils/__init__.py"
touch "${PROJECT_NAME}/output/__init__.py"
touch "${PROJECT_NAME}/dns/__init__.py"

echo -e "${GREEN}[✓]${NC} Package files created"
echo ""

# Create test files
echo -e "${BLUE}[*]${NC} Creating test directories and files..."
touch tests/__init__.py
touch tests/test_cli.py
touch tests/test_core.py
touch tests/test_dns.py

echo -e "${GREEN}[✓]${NC} Test files created"
echo ""

# Create documentation files
echo -e "${BLUE}[*]${NC} Creating documentation files..."
touch docs/USAGE.md
touch docs/CONTRIBUTING.md
touch docs/ARCHITECTURE.md
touch docs/API.md

echo -e "${GREEN}[✓]${NC} Documentation files created"
echo ""

# Create wordlist directory
echo -e "${BLUE}[*]${NC} Creating wordlist directory..."
touch wordlists/top-100.txt
touch wordlists/README.md

echo -e "${GREEN}[✓]${NC} Wordlist directory created"
echo ""

# Create GitHub workflows
echo -e "${BLUE}[*]${NC} Creating GitHub workflows..."
touch .github/workflows/tests.yml
touch .github/workflows/lint.yml

echo -e "${GREEN}[✓]${NC} GitHub workflows created"
echo ""

# Print final structure
echo -e "${BLUE}[*]${NC} Final project structure:"
echo ""
cat << 'EOF'
subdaemon/                          (Main Package)
├── __init__.py
├── cli/                            (CLI Interface)
│   ├── __init__.py
│   ├── main.py                     (CLI Entry Point)
│   ├── arguments.py                (Argument Parser)
│   └── formatter.py                (Output Formatting)
├── core/                           (Core Logic)
│   ├── __init__.py
│   ├── enumerator.py              (Main Enumeration)
│   ├── scanner.py                 (Scanner Logic)
│   └── stats.py                   (Statistics Tracking)
├── dns/                            (DNS Utilities)
│   ├── __init__.py
│   ├── resolver.py                (DNS Resolution)
│   └── cache.py                   (DNS Caching)
├── http/                           (HTTP Utilities)
│   ├── __init__.py
│   ├── checker.py                 (HTTP Checking)
│   └── headers.py                 (Headers Management)
├── output/                         (Output Handlers)
│   ├── __init__.py
│   ├── text.py                    (Text Output)
│   ├── json_output.py             (JSON Output)
│   └── report.py                  (Detailed Report)
├── utils/                          (Utilities)
│   ├── __init__.py
│   ├── logger.py                  (Logging)
│   ├── validators.py              (Input Validation)
│   └── config.py                  (Configuration)

tests/                              (Unit Tests)
├── __init__.py
├── test_cli.py
├── test_core.py
└── test_dns.py

docs/                               (Documentation)
├── USAGE.md
├── CONTRIBUTING.md
├── ARCHITECTURE.md
└── API.md

wordlists/                          (Sample Wordlists)
├── README.md
└── top-100.txt

.github/workflows/                  (CI/CD)
├── tests.yml
└── lint.yml

[Root Files]
├── __main__.py                     (CLI Entry)
├── setup.py                        (Package Setup)
├── requirements.txt                (Dependencies)
├── requirements-dev.txt            (Dev Dependencies)
├── README.md                       (Main Documentation)
├── LICENSE                         (MIT License)
├── .gitignore                      (Git Ignore)
├── CHANGELOG.md                    (Version History)
├── config.example.ini              (Config Template)
├── install.sh                      (Installation Script)
└── setup_project.sh                (Project Setup)

EOF

echo ""
echo -e "${GREEN}[✓]${NC} Project structure created successfully!"
echo ""

# Print next steps
echo "╔════════════════════════════════════════════════════════════════╗"
echo "║                      NEXT STEPS                                 ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""
echo -e "${YELLOW}1.${NC} Copy your subdomain_enumerator.py content to:"
echo -e "   ${BLUE}${PROJECT_NAME}/core/enumerator.py${NC}"
echo ""
echo -e "${YELLOW}2.${NC} Create CLI files (main.py, arguments.py, etc.) in:"
echo -e "   ${BLUE}${PROJECT_NAME}/cli/${NC}"
echo ""
echo -e "${YELLOW}3.${NC} Set up Python virtual environment:"
echo -e "   ${BLUE}python3 -m venv venv${NC}"
echo -e "   ${BLUE}source venv/bin/activate${NC}"
echo ""
echo -e "${YELLOW}4.${NC} Install in development mode:"
echo -e "   ${BLUE}pip install -e .${NC}"
echo ""
echo -e "${YELLOW}5.${NC} Test the CLI:"
echo -e "   ${BLUE}subdaemon --help${NC}"
echo ""
echo -e "${GREEN}[✓]${NC} Setup complete! Ready to build SubDaemon CLI tool 🚀"
echo ""
