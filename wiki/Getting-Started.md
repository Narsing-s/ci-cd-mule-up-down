# Getting Started

## Fork the Repository

1. Fork `Narsing-s/ci-cd-mule-up-down` into a personal or organization account.
2. Open **Settings → Environments** in the fork.
3. Create the environments required for your Anypoint Platform: `dev`, `qa`, `sandbox`, `design`, and/or `prod`.
4. Enable GitHub Actions if it is disabled in the fork.

The workflow names in this repository are:

- `MuleSoft API Start / Stop Control`
- `MuleSoft CloudHub 2.0 Deploy (Studio-free)`
- `MuleSoft CloudHub 2.0 Health Audit`
- `Repository Quality Gates`

## Create an Anypoint Connected App

Create a Connected App under the Anypoint organization that owns the target applications. Grant only the permissions needed for:

- Anypoint authentication
- Environment visibility
- CloudHub 2.0 application listing and lifecycle operations
- Exchange publishing and CloudHub 2.0 deployment, if deployment is used

For Studio-free deployment, the Mule Maven Plugin also requires the `connectedAppClientId`, `connectedAppClientSecret`, and `connectedAppGrantType=client_credentials` authentication parameters.

## Configure GitHub Secrets

Add the lifecycle and audit credentials to each GitHub Environment:

| Secret | Purpose |
|---|---|
| `ANYPOINT_CLIENT_ID` | Connected App client ID |
| `ANYPOINT_CLIENT_SECRET` | Connected App client secret |
| `ANYPOINT_ORG_ID` | Anypoint organization ID |

Use additional deployment secrets:

| Secret | Purpose |
|---|---|
| `ANYPOINT_ENVIRONMENT` | Exact Anypoint environment name |
| `ANYPOINT_TARGET` | Exact CloudHub 2.0 target or space name |

## Protect Production

Configure required reviewers and deployment branch rules on the `prod` GitHub Environment. Require a review before secrets are released to a production workflow run. Keep repository write access restricted.

## Launch a Workflow

1. Open **Actions**.
2. Select the workflow.
3. Choose **Run workflow**.
4. Select the branch and required inputs.
5. Review the run summary and logs.
