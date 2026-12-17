# Start and Stop Operations

The `MuleSoft API Start / Stop Control` workflow controls existing CloudHub 2.0 applications. It does not deploy or create applications.

## Inputs

| Input | Values | Purpose |
|---|---|---|
| `action` | `start`, `stop` | Requested runtime operation |
| `scope` | `application`, `bulk` | Target one or more applications or all discovered applications |
| `environment` | `dev`, `qa`, `sandbox`, `design`, `prod` | GitHub Environment and target selection |
| `application` | Name or application ID | Required for application scope; comma-separated values are accepted |
| `confirm` | `CONFIRM_START`, `CONFIRM_STOP` | Must match the selected action |
| `execute_at` | `YYYY-MM-DDTHH:MM` | Optional Asia/Kolkata scheduled execution time |
| `notification_email` | Email address | Optional one-run report recipient |

## Examples

Start one application:

```text
action=start
scope=application
environment=prod
application=payment-api
confirm=CONFIRM_START
```

Stop multiple applications:

```text
action=stop
scope=application
environment=qa
application=customer-api,order-api,payment-api
confirm=CONFIRM_STOP
```

Stop all discovered applications:

```text
action=stop
scope=bulk
environment=sandbox
application=
confirm=CONFIRM_STOP
```

## Execution and Verification

The workflow:

1. Validates the confirmation and credentials.
2. Optionally waits until `execute_at` in Asia/Kolkata.
3. Authenticates with Anypoint Platform.
4. Resolves the requested environment and target applications.
5. Executes the lifecycle operation.
6. Verifies desired and deployment states.
7. Publishes a run summary and optional HTML email report.

For an operation to be successful, both states must match the requested operation:

| Action | Desired state | Deployment state |
|---|---|---|
| `start` | `STARTED` | `APPLIED` |
| `stop` | `STOPPED` | `APPLIED` |

Production runs remain subject to GitHub Environment approvals.
