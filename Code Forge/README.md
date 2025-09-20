# Multi-Agent Code Optimizer

A comprehensive code analysis and optimization system using Google ADK with 4 specialized agents that work together to provide code optimization, security analysis, documentation, and testing.

## Overview

This multi-agent system analyzes code and provides comprehensive improvements through four specialized agents:

1. **Code Optimizer Agent** - Analyzes code for performance optimizations, refactoring opportunities, and best practices
2. **Security Agent** - Performs comprehensive security analysis and vulnerability assessment
3. **Documentation Agent** - Creates detailed documentation for all changes and improvements
4. **Testing Agent** - Creates test suites and validates that optimized code works the same as original code

## Features

- **Performance Optimization**: Identifies inefficient algorithms, suggests caching strategies, and recommends parallel processing opportunities
- **Security Analysis**: Comprehensive vulnerability assessment including authentication, input validation, data protection, and cryptography
- **Code Quality**: Refactoring suggestions, code duplication elimination, and architecture improvements
- **Documentation**: Complete documentation for changes, API updates, user guides, and migration instructions
- **Testing**: Functional, integration, performance, security, and regression testing with validation

## Installation

1. Clone the repository
2. Install dependencies:
   `ash
   pip install -r requirements.txt
   `
3. Set up environment variables:
   `ash
   # For local development
   export GOOGLE_API_KEY="your-api-key"
   
   # For Cloud Run (recommended)
   export GOOGLE_GENAI_USE_VERTEXAI=True
   `

## Usage

### CLI Interface

Run the code optimizer from command line:

`ash
# Interactive mode
python cli.py

# With code as argument
python cli.py "your code here"
`

### Web Interface

Deploy to Cloud Run for web access:

`ash
# Deploy to Cloud Run
./deploy.sh
`

## Agent Workflow

1. **Code Analysis**: The orchestrator agent analyzes the provided code structure and functionality
2. **Optimization**: Code optimizer agent identifies performance and quality improvements
3. **Security Check**: Security agent performs comprehensive vulnerability assessment
4. **Documentation**: Documentation agent creates comprehensive documentation for all changes
5. **Testing**: Testing agent creates and validates test suites to ensure functionality preservation
6. **Synthesis**: Final comprehensive report with all improvements and implementation plan

## Output

The system provides a comprehensive report including:

- **Executive Summary**: Overview of all improvements and changes
- **Code Optimization Report**: Detailed optimization recommendations
- **Security Analysis Report**: Security vulnerabilities and fixes
- **Documentation Report**: Complete documentation for changes
- **Testing Report**: Test results and validation
- **Implementation Plan**: Step-by-step implementation guide
- **Risk Assessment**: Potential risks and mitigation strategies

## Requirements

- Python 3.8+
- Google ADK
- Google Cloud Project (for Vertex AI)
- Required Python packages (see requirements.txt)

## Deployment

The system is designed to run on Google Cloud Run with Vertex AI integration for optimal performance and scalability.

## Contributing

This is a workshop project for Google ADK. Feel free to extend and improve the agents for your specific use cases.
