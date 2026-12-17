# Troubleshooting

## Missing Secret

Symptom: the workflow reports a missing GitHub Environment secret.

Check:

1. The exact secret name.
2. The selected GitHub Environment.
3. Required reviewer approvals.
4. Whether a repository secret should be used instead.

Secret names are case-sensitive.

## Anypoint Authentication Failed

Check that:

- The Connected App is active.
- `ANYPOINT_CLIENT_ID` and `ANYPOINT_CLIENT_SECRET` are correct.
- The Connected App is authorized in the correct Anypoint organization.
- The Connected App has the required scopes and permissions.

Do not place credentials in workflow inputs or committed files.

## Environment Not Found

The workflow could not match a requested GitHub Environment name to an Anypoint environment visible to the Connected App.

Confirm the exact Anypoint environment name and Connected App visibility.

## Workflow Dispatch 404

Check:

- The GitHub repository and fork are correct.
- The workflow file exists on the selected branch.
- The workflow is enabled.
- The token has Actions read and write permission.
- The token has repository Contents read permission for UI operations.

## GitHub 401 or 403

A 401 or 403 commonly means an expired, invalid, or insufficiently privileged fine-grained token. Generate a new token and grant access only to the required repository and permissions.

## Email Was Not Delivered

A successful workflow run does not prove SMTP delivery.

Check:

- SMTP configuration and recipient.
- Provider authentication requirements.
- Spam or quarantine folders.
- Workflow logs for the notification step.

The email step does not replace or block lifecycle operations.
