# Studio-free Deployment

Use the Studio-free workflow to create a Mule project from the included template or deploy a valid Mule Maven project to CloudHub 2.0.

## Create an API Project

Open **Actions → Create Mule API (No Studio) → Run workflow**. Set `CREATE_API_PROJECT`, enter a lowercase API name, and run the workflow.

The workflow creates `apis/<api-name>` from `templates/mule-api` and commits it to the selected branch. It does not overwrite an existing directory.

The starter project exposes `GET /api/hello` on `0.0.0.0:${http.port}`.

## Prepare a Project

A deployable project must contain:

- `pom.xml`
- `mule-artifact.json`
- `src/main/mule`

The POM must include Mule application packaging, the Mule Maven Plugin, CloudHub 2.0 configuration, and required dependencies.

## Configure Deployment Secrets

Add these secrets to the selected GitHub Environment:

| Secret | Purpose |
|---|---|
| `ANYPOINT_CLIENT_ID` | Connected App client ID |
| `ANYPOINT_CLIENT_SECRET` | Connected App secret |
| `ANYPOINT_ORG_ID` | Anypoint organization ID |
| `ANYPOINT_ENVIRONMENT` | Exact Anypoint environment name |
| `ANYPOINT_TARGET` | Exact CloudHub 2.0 target or space name |

## Deploy

Open **Actions → MuleSoft CloudHub 2.0 Deploy (Studio-free) → Run workflow**.

Required decisions include:

- Project path
- Application name
- GitHub Environment
- Unique Exchange asset version
- Compatible Mule runtime version
- Replica count
- vCore allocation
- `I_APPROVE_DEPLOYMENT`

The workflow builds and tests with Maven, publishes to Anypoint Exchange, and deploys the published asset with `mvn mule:deploy`.

Deployment can consume Exchange assets and CloudHub runtime capacity and may incur charges. Select `I_APPROVE_DEPLOYMENT` only after verifying the cost and target.
