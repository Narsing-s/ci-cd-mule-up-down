# Health Audit

The `MuleSoft CloudHub 2.0 Health Audit` workflow is a read-only inventory and state check.

## Run the Audit

Open **Actions → MuleSoft CloudHub 2.0 Health Audit → Run workflow**, select an environment, and run it.

The workflow:

- Validates three Environment secrets.
- Authenticates with Anypoint Platform.
- Resolves the exact requested Anypoint environment.
- Lists applications in the environment.
- Checks desired and deployment state.
- Publishes an application-by-application report.

## Result Meaning

An application is marked `RUNNING` only when:

- Desired state is `STARTED`
- Deployment state is `APPLIED`

Other combinations are marked for review. The audit does not test an HTTP endpoint or execute a business transaction.

## Safety Boundary

The audit does not start, stop, deploy, restart, or modify applications or environment configuration. It is not an alerting system and does not run on a schedule.
