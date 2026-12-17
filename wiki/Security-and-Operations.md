# Security and Operations

## Credential Model

This repository follows a bring-your-own-credentials model:

- MuleSoft credentials stay in each user's GitHub secrets.
- SMTP credentials stay in that user's repository or Environment.
- The browser UI does not persist GitHub or MuleSoft credentials.
- Credentials are never added to source files or workflow inputs.

## Least Privilege

Create a Connected App with only the permissions required for the workflows used. Use separate environments and credentials where practical. Restrict repository write access and workflow dispatch permissions.

## Production Protection

For production:

- Use the `prod` GitHub Environment.
- Require one or more reviewers.
- Restrict deployment branches.
- Configure lower-privilege credentials for dev, QA, sandbox, and design.
- Review the application, scope, action, and confirmation before approval.

## Reporting and Verification

Do not interpret a workflow as successful based on one state value alone. Verify both desired state and deployment state.

Deployment workflows can publish assets and consume paid runtime capacity. Explicit approval is required, and final replica and deployment state should be checked in Runtime Manager.

## Repository Validation

Before merging changes, run:

```bash
node --check app.js
python3 scripts/validate_project.py
```

Check changed workflow YAML syntax and update documentation for any input, secret, permission, or operational behavior change.
