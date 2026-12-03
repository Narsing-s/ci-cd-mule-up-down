# Advanced operations and verification

This repository adds operational visibility and automated repository checks without replacing the existing MuleSoft Start/Stop control experience.

## Existing control workflow

The existing **MuleSoft API Start / Stop Control** workflow remains the source of truth for application lifecycle operations. Its inputs, GitHub Environment names, secret names, confirmations, scheduling input, control-results latest files, and frontend contract are retained.

Each completed control run now also writes an immutable analytics snapshot:

\`control-results/<environment>/history/run-<github-run-id>.json\`

The existing \`control-results/<environment>/latest.json\` file continues to be updated for the current UI. Historical snapshots are additive and are not used to drive or authorize operations.

## Read-only CloudHub 2.0 health audit

Run **Actions → MuleSoft CloudHub 2.0 Health Audit → Run workflow** and select the target environment.

The audit:
- Uses that GitHub Environment's existing \`ANYPOINT_CLIENT_ID\`, \`ANYPOINT_CLIENT_SECRET\`, and \`ANYPOINT_ORG_ID\` secrets.
- Verifies Anypoint authentication and resolves the exact Anypoint environment.
- Lists applications and inspects desired state and deployment state.
- Limits inspection concurrency to six applications.
- Publishes an application-by-application report in the GitHub Actions run summary.

**Safety boundary:** this workflow is read-only. It does not start, stop, deploy, restart, or modify applications or environment configuration. A result of \`RUNNING\` means desired state is \`STARTED\` and deployment state is \`APPLIED\`; other combinations are marked for review. This is a platform-state audit, not an application HTTP endpoint or business-transaction health probe.

The selected GitHub Environment's protection rules still apply, including production reviewers if configured.

## Repository quality gates

The **Repository Quality Gates** workflow runs on pull requests, pushes to \`main\` and \`feat/**\`, and manual dispatch. It checks:
- JavaScript syntax with Node.js.
- Existing HTML IDs against the IDs referenced by \`app.js\`.
- Responsive viewport metadata and CSS media queries.
- Compatibility markers for existing workflow inputs, secrets, confirmation values, and analytics output.
- YAML syntax for the workflow files.

The checks use built-in runner tools and do not require a package manager, dependency installation, or a database.

## Operational limitations and follow-up

- The health audit is manually dispatched; it does not silently schedule repeated checks or generate alerts.
- The current browser UI continues to display the latest analytics snapshot. Historical snapshots are retained in the repository for inspection; no existing UI was changed.
- Application-level HTTP health checks require endpoint URLs, authentication, and expected response contracts. Those are intentionally not guessed or fabricated.
- Scheduled lifecycle operations continue to use the existing \`execute_at\` input and existing GitHub Actions workflow. Long-term recurring schedules and cancellation controls are not introduced by this additive patch.
- No production Start/Stop run is triggered by repository validation.

## Validation

Before merging, confirm the quality-gate workflow passes. Then manually run the read-only audit against a non-production environment with valid GitHub Environment secrets. Production Start/Stop behavior should be tested only through the existing approval-protected workflow and an authorized operational change.
