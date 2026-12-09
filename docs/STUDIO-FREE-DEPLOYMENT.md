# Studio-free MuleSoft development and CloudHub 2.0 deployment

## Included

- `.github/workflows/mule-cloudhub2-deploy.yml`: manually dispatched build and deployment workflow.
- `templates/mule-api/`: minimal Mule 4 HTTP API project template.
- `scripts/create-mule-api.sh`: copies the template to `apis/<api-name>`.
- Existing start/stop, health-audit, analytics, notification and quality-gate workflows are separate and are not replaced.

## Create a Mule API without Studio

**No terminal or Bash is required:** open **Actions → Create Mule API (No Studio) → Run workflow**, enter a lowercase API name (for example, `customer-api`), select `CREATE_API_PROJECT`, and run it. The workflow copies the template into `apis/customer-api` and commits the new source folder to the selected branch. It refuses to overwrite an existing API directory.

Alternatively, from a checkout of this repository run:

```bash
./scripts/create-mule-api.sh customer-api
```

The starter endpoint is `GET /api/hello` and listens on `0.0.0.0:${http.port}`. You can also copy the template files into a new directory using GitHub's web editor. Add your own Mule XML flows, connectors, configuration and tests for real business functionality.

## Configure GitHub Environments

Create GitHub Environments named `dev`, `qa`, `sandbox`, `design` and `prod`. Add these secrets to each environment that is permitted to deploy:

| Secret | Purpose |
|---|---|
| `ANYPOINT_CLIENT_ID` | Anypoint Connected App client ID |
| `ANYPOINT_CLIENT_SECRET` | Connected App secret |
| `ANYPOINT_ORG_ID` | Anypoint business group / organization ID |
| `ANYPOINT_ENVIRONMENT` | Exact Anypoint environment name |
| `ANYPOINT_TARGET` | Exact CloudHub 2.0 target/space name |

The Connected App must be authorized in the correct business group, have the `Design Center Developer` access scope required by Mule Maven Plugin Connected App authentication, and have the permissions required for Exchange publishing and CloudHub 2.0 deployment. MuleSoft documents the authentication parameters as `connectedAppClientId`, `connectedAppClientSecret`, and `connectedAppGrantType=client_credentials`. Do not use a personal password or commit credentials.

Configure required reviewers and deployment branch rules on the production GitHub Environment. Environment protection is separate from the workflow's explicit confirmation input.

## Deploy an existing Mule project

1. Push a valid Mule Maven project to this repository.
2. Open **Actions → MuleSoft CloudHub 2.0 Deploy (Studio-free) → Run workflow**.
3. Set `project_path` to the directory containing `pom.xml`, `mule-artifact.json` and `src/main/mule`.
4. Enter a unique lowercase CloudHub application name.
5. Select the matching GitHub Environment.
6. Choose a unique Exchange asset version for each stable publication (for example, 1.0.1 after 1.0.0). Use a -SNAPSHOT version for development iterations where appropriate.
7. Select a Mule runtime version supported by your application and Anypoint organization.
8. Review replica and vCore values. They can affect Anypoint charges.
9. Select `I_APPROVE_DEPLOYMENT` only when authorized and after reviewing possible costs. Otherwise select `NO_DEPLOY`.

The workflow runs `mvn clean verify`, publishes the application asset to Anypoint Exchange with `mvn deploy`, and then deploys the published asset to CloudHub 2.0 with `mvn mule:deploy` using the Mule Maven Plugin. The POM must include Mule application packaging, the Mule Maven Plugin, CloudHub 2.0 configuration and the required dependencies. Existing projects may need to adapt their POM to the property names passed by this workflow.

## Cost and safety boundaries

- Manual dispatch only; no deployment on every push.
- Explicit `I_APPROVE_DEPLOYMENT` confirmation is required.
- GitHub Environment protection can require human approval before secrets are made available.
- No Anypoint organization, environment, space, subscription or paid infrastructure is provisioned by this repository.
- Publishing the Mule application to Exchange consumes an asset slot under your organization's Exchange asset limit. CloudHub 2.0 deployment can consume runtime capacity and incur charges under your Anypoint contract. GitHub-hosted runner usage is also subject to your GitHub Actions allowance. The workflow requires an explicit confirmation before it publishes or deploys.
- No deployment is run during repository setup or source validation.
- Maven success is not an application health guarantee. Verify replica/deployment state in Runtime Manager and test the API endpoint.

## Official documentation

- [MuleSoft: Deploying apps with the Mule Maven Plugin to CloudHub 2.0](https://docs.mulesoft.com/cloudhub-2/ch2-deploy-maven)
- [GitHub: Managing environments for deployment](https://docs.github.com/en/actions/deployment/targeting-different-environments/using-environments-for-deployment)
