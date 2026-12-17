# Environments and Secrets

GitHub Environment names and Anypoint environment names serve different purposes:

- GitHub Environment: `dev`, `qa`, `sandbox`, `design`, or `prod`
- Anypoint Environment: the exact name visible to the Connected App

The environment name used in a workflow dispatch selects GitHub secrets and protection rules. Lifecycle and audit workflows resolve the corresponding Anypoint environment.

## Lifecycle and Audit Secrets

Store these in the matching GitHub Environment:

- `ANYPOINT_CLIENT_ID`
- `ANYPOINT_CLIENT_SECRET`
- `ANYPOINT_ORG_ID`

## Deployment Secrets

Studio-free deployment also uses:

- `ANYPOINT_ENVIRONMENT`
- `ANYPOINT_TARGET`

## Optional SMTP Secrets

Add SMTP values at repository or Environment scope:

| Secret | Required | Purpose |
|---|---:|---|
| `SMTP_HOST` | Yes | SMTP server hostname |
| `SMTP_PORT` | Yes | SMTP port, commonly `587` or `465` |
| `SMTP_USERNAME` | Yes | SMTP account username |
| `SMTP_PASSWORD` | Yes | SMTP password or app password |
| `MAIL_TO` | Recommended | Default report recipient |
| `MAIL_FROM` | No | Sender address |

`NOTIFICATION_EMAIL` is supported as a fallback for `MAIL_TO`.

Use a provider app password instead of a regular account password when that provider requires one.
