<!--
  MuleSoft API Start / Stop Control
  Modern project README
-->

<div align="center">

# ⚡ MuleSoft API Control Center

### CloudHub 2.0 lifecycle operations. Simplified with GitHub Actions.

**Start · Stop · Verify · Notify**

Manage individual MuleSoft applications or perform environment-wide operations from one controlled workflow — with execution visibility and optional email reporting.

<br/>

<a href="https://github.com/Narsing-s/ci-cd-mule-up-down/actions">
  <img src="https://img.shields.io/badge/GitHub_Actions-Automation-2088FF?style=for-the-badge&logo=githubactions&logoColor=white" alt="GitHub Actions"/>
</a>
<a href="https://github.com/Narsing-s/ci-cd-mule-up-down/blob/main/LICENSE">
  <img src="https://img.shields.io/badge/License-Apache--2.0-16A34A?style=for-the-badge" alt="Apache License 2.0"/>
</a>
<a href="https://github.com/Narsing-s/ci-cd-mule-up-down">
  <img src="https://img.shields.io/badge/Platform-CloudHub%202.0-00A1E0?style=for-the-badge" alt="CloudHub 2.0"/>
</a>
<a href="https://github.com/Narsing-s/ci-cd-mule-up-down/stargazers">
  <img src="https://img.shields.io/github/stars/Narsing-s/ci-cd-mule-up-down?style=for-the-badge&logo=github&label=Stars" alt="GitHub stars"/>
</a>

<br/><br/>

<a href="https://github.com/Narsing-s/ci-cd-mule-up-down/fork"><strong>🍴 Fork this project</strong></a>
&nbsp; · &nbsp;
<a href="https://github.com/Narsing-s/ci-cd-mule-up-down/issues"><strong>🐛 Report an issue</strong></a>
&nbsp; · &nbsp;
<a href="https://github.com/Narsing-s/ci-cd-mule-up-down/actions"><strong>▶ Open Actions</strong></a>

</div>

---

## ✨ The idea

A lightweight **MuleSoft operations control center** built on GitHub Actions.

Instead of manually navigating through environments to manage application runtime state, select an operation, choose the target environment, and let the workflow execute and verify the requested action.

> **Your platform. Your credentials. Your control.**  
> This project follows a Bring Your Own Credentials (BYOC) model. Fork it and configure your own Anypoint Platform access. The upstream repository does not receive your credentials.

## 🚀 Capability overview

| Capability | What it gives you |
|---|---|
| 🧰 **Studio-free API delivery** | Scaffold Mule API source in GitHub, build with Maven, publish to Exchange, and deploy to CloudHub 2.0. |
| 🎯 **Targeted control** | Start or stop a selected application, including comma-separated application targets. |
| 🌐 **Bulk operations** | Start or stop all discovered applications in the selected environment. |
| 🧭 **Environment selection** | Run operations for Dev, QA, Sandbox, Design, or Production. |
| 🔍 **State awareness** | Check current desired and deployment states before and after an operation. |
| ⚙️ **Concurrent processing** | Process multiple applications without waiting for each one sequentially. |
| 📋 **Execution reporting** | Capture application names, IDs, final states, results, and failures. |
| 📧 **Email notifications** | Send an HTML execution summary through configurable SMTP. |
| 🛡️ **Production protection** | Use GitHub Environment approvals and required reviewers. |
| 🔐 **Credential isolation** | Keep each user's Anypoint and SMTP credentials in their own GitHub settings. |

<details>
<summary><strong>📌 Project boundary — what this workflow does</strong></summary>

This project manages the runtime state of **existing CloudHub 2.0 deployments** and now also includes separate Studio-free workflows to scaffold Mule API source projects, build and test them with Maven, publish application assets to Exchange, and deploy published assets to CloudHub 2.0. Existing lifecycle operations remain separate and unchanged.

</details>

## 🧩 How the control flow works

```mermaid
flowchart TD
    A([GitHub Actions]) --> B[Choose operation]
    B --> C{Start or Stop}
    C --> D[Choose scope]
    D --> E{Application or Bulk}
    E --> F[Select environment]
    F --> G[Load GitHub Environment secrets]
    G --> H[Authenticate with Anypoint Platform]
    H --> I[Discover target applications]
    I --> J[Execute lifecycle operation]
    J --> K[Verify desired and deployment state]
    K --> L[Build per-application results]
    L --> M[Publish workflow summary]
    L --> N[Send email report when SMTP is configured]
```

## ⚡ Get started in minutes

### Step 01 — Create your own copy

<div align="center">

<a href="https://github.com/Narsing-s/ci-cd-mule-up-down/fork">
  <img src="https://img.shields.io/badge/FORK_REPOSITORY-181717?style=for-the-badge&logo=github&logoColor=white" alt="Fork repository"/>
</a>

</div>

Fork this repository into your GitHub account or organization. Configure and run the workflow from your own copy.

### Step 02 — Configure GitHub Environments

Navigate to **Settings → Environments** and create the environments you need:

<div align="center">

| 🧪 Development | 🔎 Testing | 📦 Sandbox | 🧰 Design | 🔒 Production |
|:---:|:---:|:---:|:---:|:---:|
| `dev` | `qa` | `sandbox` | `design` | `prod` |

</div>

The environment names must match the workflow's available environment choices.

### Step 03 — Add Anypoint credentials

Create an Anypoint Platform Connected App with only the permissions needed for your operations. Add these as **GitHub Environment secrets**:

| Secret name | Value |
|---|---|
| `ANYPOINT_CLIENT_ID` | Your Connected App client ID |
| `ANYPOINT_CLIENT_SECRET` | Your Connected App client secret |
| `ANYPOINT_ORG_ID` | Your Anypoint organization ID |

Repeat for each environment that needs independent credentials.

### Step 04 — Launch the control center

1. Open the **Actions** tab in your fork.
2. Select **MuleSoft API Start / Stop Control**.
3. Click **Run workflow**.
4. Select the action, scope, and environment.
5. Enter the matching confirmation value.
6. Optionally enter **Notification email** to receive this run's report at a personal address; leave it blank to use the organization's default recipient.
7. Run the workflow and inspect its execution summary.

<a href="https://github.com/Narsing-s/ci-cd-mule-up-down/actions">
  <img src="https://img.shields.io/badge/GO_TO_GITHUB_ACTIONS-Run%20your%20workflow-2F81F7?style=for-the-badge&logo=githubactions&logoColor=white" alt="Go to GitHub Actions"/>
</a>

## 🎛️ Operation reference

| Input | Available values | Description |
|---|---|---|
| **Action** | `start` · `stop` | Desired application operation |
| **Scope** | `application` · `bulk` | One or more named targets, or all discovered apps |
| **Environment** | `dev` · `qa` · `sandbox` · `design` · `prod` | Target GitHub Environment |
| **Application** | Name or ID | Required for application scope; comma-separated targets supported |
| **Confirmation** | `CONFIRM_START` · `CONFIRM_STOP` | Must match the selected action |

### ▶ Start one application

```yaml
action: start
scope: application
environment: prod
application: payment-api
confirm: CONFIRM_START
```

### ⏹ Stop one application

```yaml
action: stop
scope: application
environment: qa
application: customer-api
confirm: CONFIRM_STOP
```

### 🌐 Stop all applications in an environment

```yaml
action: stop
scope: bulk
environment: sandbox
application: ""
confirm: CONFIRM_STOP
```

### Multi-application example

For application scope, the Application field supports comma-separated names or IDs:

```text
customer-api,order-api,payment-api
```

## 📧 Email intelligence

Get an execution report in your inbox after the control workflow completes.

### Configure SMTP secrets

Add these secrets to the GitHub repository or the GitHub Environments used by the workflow:

| Secret | Required | Description |
|---|:---:|---|
| `SMTP_HOST` | Yes | SMTP server hostname |
| `SMTP_PORT` | Yes | SMTP port: commonly `587` or `465` |
| `SMTP_USERNAME` | Yes | SMTP account username |
| `SMTP_PASSWORD` | Yes | SMTP password or provider-generated app password |
| `MAIL_TO` | Recommended | Organization-wide default report recipient; `NOTIFICATION_EMAIL` is supported as fallback |
| `MAIL_FROM` | No | Optional sender address |

Configure SMTP credentials and the default recipient once in each GitHub Environment (or repository Actions secrets). A user running the workflow from **Actions → Run workflow** can optionally enter a one-run `notification_email`; that address receives the report instead of the default. If left blank, the workflow uses `MAIL_TO` and then `NOTIFICATION_EMAIL`. SMTP credentials remain secrets and are never requested as workflow inputs.

### Gmail SMTP example

```ini
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-account@gmail.com
SMTP_PASSWORD=your-google-app-password
MAIL_TO=your-recipient@example.com
```

<a href="https://myaccount.google.com/apppasswords">
  <img src="https://img.shields.io/badge/Google-Create%20App%20Password-EA4335?style=for-the-badge&logo=google&logoColor=white" alt="Create Google App Password"/>
</a>

Use a Google App Password (not your regular Gmail password). Google may require 2-Step Verification to be enabled.

### What the report contains

- Operation performed — **START** or **STOP**
- Selected environment and execution scope
- Requested API/application names
- Per-application names and IDs
- Final desired/deployment states and results
- Success/failure totals and overall workflow status
- Triggering GitHub user, timestamp, and Actions run link

<details>
<summary><strong>⚠️ Email delivery notes</strong></summary>

The email step is designed not to replace or interfere with the application-control operation. If SMTP configuration or the recipient is missing, the notification step is skipped. A completed workflow does not prove an email reached the inbox; check the workflow log, SMTP configuration, and spam folder when validating delivery.

</details>

## 🔍 State verification

CloudHub 2.0 exposes an application's desired runtime state separately from its deployment state. The workflow checks both values.

| Requested operation | Expected desired state | Expected deployment state |
|---|---|---|
| **START** | `STARTED` | `APPLIED` |
| **STOP** | `STOPPED` | `APPLIED` |

An application is not reported as successful merely because its deployment state is `APPLIED`. Failed or unverified results remain visible in the execution report.

## 🔐 Security by design

<div align="center">

**Bring Your Own Credentials · Least Privilege · Environment Isolation**

</div>

- Store credentials in GitHub Secrets or GitHub Environment secrets — never in source code.
- Use separate credentials for separate environments where practical.
- Restrict repository write access and workflow execution permissions.
- Configure **Required reviewers** on the `prod` Environment for human approval.
- Give Connected Apps only the permissions they need.
- Never publish tokens, passwords, customer information, or sensitive logs.

**Important:** people with sufficient permission to modify or run workflows in your repository may be able to trigger operations using the credentials available to those workflows. Protect repository access and production approvals.

## 🧰 Requirements

| Requirement | Details |
|---|---|
| GitHub | Repository with GitHub Actions enabled |
| MuleSoft | Anypoint Platform organization |
| Authentication | Connected App and required permissions |
| Runtime | Existing CloudHub 2.0 applications |
| Notifications | SMTP account and recipient (optional) |

## 📚 Useful links

<div align="center">

| Resource | Link |
|---|---|
| Studio-free deployment guide | [Create and deploy APIs without Studio](docs/STUDIO-FREE-DEPLOYMENT.md) |
| Project wiki | [Setup, operations, security, and troubleshooting](https://github.com/Narsing-s/ci-cd-mule-up-down/wiki) |
| Repository | [Browse source code](https://github.com/Narsing-s/ci-cd-mule-up-down) |
| Workflow runs | [View GitHub Actions](https://github.com/Narsing-s/ci-cd-mule-up-down/actions) |
| Issues | [Report a bug or request a feature](https://github.com/Narsing-s/ci-cd-mule-up-down/issues) |
| CloudHub 2.0 CLI | [MuleSoft documentation](https://docs.mulesoft.com/anypoint-cli/latest/cloudhub2-apps) |
| GitHub Environments | [Deployment protection guide](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) |

</div>

## 🤝 Contribute

Have an idea to improve MuleSoft operations? Contributions are welcome.

- Read [CONTRIBUTING.md](CONTRIBUTING.md).
- Open an issue with clear reproduction steps or a feature proposal.
- Follow the [Code of Conduct](CODE_OF_CONDUCT.md).
- Review the [Security Policy](SECURITY.md).
- Keep credentials and customer data out of issues and pull requests.

If this project is useful, consider giving it a ⭐, sharing it with the MuleSoft community, or contributing an improvement.

## 📄 License

Distributed under the [Apache License, Version 2.0](LICENSE) (`Apache-2.0`). Commercial and organizational use, modification, and redistribution are permitted subject to the license terms. See the full license for the patent grant, notice, warranty disclaimer, and limitation of liability.

---

<div align="center">

### Built for simpler, safer MuleSoft operations.

**Automate the action. Verify the state. Know the result.**

<sub>Open source · GitHub Actions · MuleSoft CloudHub 2.0</sub>

</div>
