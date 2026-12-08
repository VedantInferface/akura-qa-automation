# Akura QA Automation

## Overview

This repository contains the centralized QA automation framework for the Akura healthcare application.

The framework is designed to support automated testing across multiple application layers, including UI automation, API automation, and performance testing.

The initial implementation focuses on UI automation using **Python, Playwright, and Pytest**.

## Project Scope

### 1. UI Automation
- Login and authentication workflows.
- Role-based access validation.
- Study List validation.
- Tenant selection and access.
- 2D medical image viewer validation.
- 3D medical image viewer validation.
- Viewer controls and toggle functionality.
- Clot and obstruction-related functionality.
- Sign-out and session management.

## Application User Roles

The Akura application supports the following user roles:

1. Akura Admin
2. Tenant Admin
3. Clinician

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python     | Programming language |
| Playwright | UI automation |
| Pytest     | Test execution |
| Allure     | Test reporting |
| PyYAML     | Test data and configuration |

## Framework Architecture

The repository follows a modular architecture to ensure reusability, scalability, and maintainability.

- Page Object Model (POM)
- Reusable test fixtures
- Centralized configuration
- Environment-based test execution
- Data-driven testing
- Logging and screenshot capture
- Automated test reporting

## Getting Started

### Clone Repository

```bash
git clone <repository-url>
cd akura-qa-automation
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Playwright Browser

```bash
playwright install chromium
```

### Execute UI Tests

```bash
pytest ui_automation/tests -v
```

## Configuration

Application URLs and test credentials should be maintained through environment variables.

Refer to `.env.example` for the required configuration.

Never commit actual credentials or sensitive healthcare information.

## Reporting

Test execution reports, screenshots, and logs will be generated for debugging and result analysis.

## Future Enhancements

- API automation integration.
- Performance testing integration.
- CI/CD pipeline integration.
- Parallel test execution.
- Cross-browser testing.
- Enhanced Allure reporting.

## Repository Maintenance

This repository is intended for centralized QA automation development and continuous improvement of the Akura application testing framework.