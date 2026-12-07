# MuleSoft API Start / Stop Control

<p align="center">
  <strong>Control your CloudHub 2.0 applications with GitHub Actions.</strong><br/>
  Start, stop, verify, and receive execution reports — using your own Anypoint credentials.
</p>

<p align="center">
  <a href="https://github.com/Narsing-s/ci-cd-mule-up-down/actions"><img src="https://img.shields.io/github/actions/workflow/status/Narsing-s/ci-cd-mule-up-down/mule-api-control.yml?branch=main&label=control%20workflow" alt="Control workflow status"></a>
  <a href="https://github.com/Narsing-s/ci-cd-mule-up-down/blob/main/LICENSE"><img src="https://img.shields.io/github/license/Narsing-s/ci-cd-mule-up-down" alt="MIT License"></a>
  <a href="https://github.com/Narsing-s/ci-cd-mule-up-down"><img src="https://img.shields.io/github/stars/Narsing-s/ci-cd-mule-up-down?style=social" alt="GitHub stars"></a>
</p>

> **Bring Your Own Credentials (BYOC):** fork or copy this project into your own GitHub repository and configure your own Anypoint Platform credentials. This upstream repository does not need or receive your MuleSoft credentials.

---

## Overview

A free, open-source GitHub Actions control plane for managing the runtime state of **existing MuleSoft CloudHub 2.0 applications**. Run operations manually from the GitHub Actions interface, select an environment, and review the result for each API.

### Highlights

- **Single API control** — start or stop one application, or provide a comma-separated list.
- **Bulk environment control** — start or stop all discovered applications in the selected environment.
- **Multiple environments** — Dev, QA, Sandbox, Design, and Production.
- **State-aware execution** — checks current desired and deployment states before acting.
- **Post-operation verification** — verifies the resulting application state.
- **Parallel bulk processing** — processes applications concurrently.
- **Per-API results** — reports application names, IDs, final states, and failures.
- **Email notifications** — sends an HTML execution report after the control workflow completes, when SMTP settings are configured.
- **Production safeguards** — supports GitHub Environment protection and required reviewers.
- **Credential isolation** — each user manages their own secrets in their own GitHub repository.

> This project manages the start/stop state of existing deployments. It does **not** deploy new application artifacts.

## How it works

```text
GitHub Actions — Run workflow
          |
          v
Choose action, scope, and environment
          |
          v
GitHub Environment secrets
          |
          v
Authenticate with your Anypoint Platform
          |
          v
Discover target CloudHub 2.0 applications
          |
          v
Start / Stop + state verification
          |
          +------> Per-API execution summary
          |
          +------> Email report (SMTP configured)
```

## Quick start

### 1. Fork the repository

Fork this repository into your own GitHub account or organization:

[**Fork ci-cd-mule-up-down**](https://github.com/Narsing-s/ci-cd-mule-up-down/fork)

All operations and credentials will then run from your copy.

### 2. Create GitHub Environments

In your fork, open **Settings → Environments** and create the environments you use:

```text
dev
qa
sandbox
design
prod
```

You can configure only the environments you need, provided the workflow input and environment names remain aligned.

### 3. Add Anypoint Platform secrets

Create an Anypoint Platform Connected App with the permissions required for your intended operations. Add these as **GitHub Environment secrets** in each relevant environment:

| Secret | Purpose |
|---|---|
| `ANYPOINT_CLIENT_ID` | Connected App client ID |
| `ANYPOINT_CLIENT_SECRET` | Connected App client secret |
| `ANYPOINT_ORG_ID` | Anypoint organization ID |

Use separate credentials for different environments when appropriate. Follow least-privilege access.

### 4. Run the workflow

Open **Actions → MuleSoft API Start / Stop Control → Run workflow**.

Choose the action, scope, and environment, then enter the confirmation value that matches the action.

## Workflow inputs

| Input | Values / purpose |
|---|---|
| Action | `start` or `stop` |
| Scope | `application` or `bulk` |
| Environment | `dev`, `qa`, `sandbox`, `design`, or `prod` |
| Application | Application name/ID; supports comma-separated targets for application scope |
| Confirmation | `CONFIRM_START` or `CONFIRM_STOP`, matching the selected action |

### Example: stop one API in QA

```text
action      = stop
scope       = application
environment = qa
application = customer-api
confirm     = CONFIRM_STOP
```

### Example: start one API in Production

```text
action      = start
scope       = application
environment = prod
application = payment-api
confirm     = CONFIRM_START
```

### Example: stop all APIs in Sandbox

```text
action      = stop
scope       = bulk
environment = sandbox
application = [leave blank]
confirm     = CONFIRM_STOP
```

## Email notifications

The control workflow can send an HTML email report after execution. Configure SMTP credentials as **GitHub Actions secrets** in your repository or, preferably, in the GitHub Environments used by the workflow.

| Secret | Description |
|---|---|
| `SMTP_HOST` | SMTP server hostname |
| `SMTP_PORT` | SMTP port; commonly `587` for STARTTLS or `465` for SSL |
| `SMTP_USERNAME` | SMTP account username |
| `SMTP_PASSWORD` | SMTP password or provider-generated app password |
| `MAIL_TO` | Recipient email address; `NOTIFICATION_EMAIL` is supported as a fallback |
| `MAIL_FROM` | Optional sender address |

**Gmail example**

For a Gmail account, use:

```text
SMTP_HOST = smtp.gmail.com
SMTP_PORT = 587
SMTP_USERNAME = your Gmail address
SMTP_PASSWORD = your Google App Password
MAIL_TO = recipient email address
```

Generate an App Password from [Google App Passwords](https://myaccount.google.com/apppasswords). Google may require 2-Step Verification to be enabled. Use the generated app password, not your normal Gmail password.

The report includes details such as:

- Start or stop operation
- Selected environment and execution scope
- Requested application names
- Per-application names and IDs
- Final states and individual results
- Overall workflow status and execution totals
- GitHub Actions run link and triggering user

If SMTP settings or a recipient are not configured, the notification step is skipped; the workflow's application-control logic remains independent of email delivery. A successful workflow run does not by itself prove that an email was delivered — verify the SMTP configuration and recipient.

## CloudHub 2.0 state verification

CloudHub 2.0 reports deployment state separately from the application's desired runtime state. The workflow checks both rather than treating a deployment state such as `APPLIED` as proof that an application is running.

- A start is considered successful when the desired state is `STARTED` and deployment state is `APPLIED`.
- A stop is considered successful when the desired state is `STOPPED` and deployment state is `APPLIED`.
- Failed or unverified application results are reported as failures rather than being represented as successful state changes.

## Security

Security is built around the bring-your-own-credentials model:

- Keep Anypoint and SMTP credentials in GitHub Secrets or GitHub Environment secrets.
- Never commit credentials, tokens, app passwords, or private environment data.
- Use separate credentials for Dev, QA, and Production where possible.
- Configure **Required reviewers** for the `prod` GitHub Environment to require approval before production operations.
- Limit repository write and Actions permissions to trusted users.
- Use least-privilege Connected App permissions.
- Treat workflow logs and email reports as operational information; review them before sharing.

Anyone with sufficient permission to modify or run workflows in your repository may be able to trigger operations using the credentials available to that workflow. Protect repository access and production approvals.

## Requirements

- A GitHub repository with GitHub Actions enabled.
- A MuleSoft Anypoint Platform organization.
- An Anypoint Platform Connected App with the required permissions.
- Existing CloudHub 2.0 applications to manage.
- SMTP credentials and a recipient address if email notifications are required.

## Documentation

- [MuleSoft Anypoint CLI — CloudHub 2.0 apps](https://docs.mulesoft.com/anypoint-cli/latest/cloudhub2-apps)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [GitHub Environments and deployment protection](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)

## Project scope

This repository is an operational control workflow, not a deployment pipeline. It is intended for teams that need a transparent way to start or stop existing CloudHub 2.0 applications from GitHub Actions without using a centrally hosted credential service or database.

## Contributing

Contributions from MuleSoft developers, platform engineers, and GitHub Actions users are welcome.

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
- Use the issue templates to report reproducible bugs or suggest improvements.
- Review the [Code of Conduct](CODE_OF_CONDUCT.md) and [Security Policy](SECURITY.md).
- Never include credentials, tokens, customer data, or private environment details in issues or pull requests.

If this project helps you, consider starring the repository, watching for updates, sharing feedback, or contributing improvements.

## License

Released under the [MIT License](LICENSE).
