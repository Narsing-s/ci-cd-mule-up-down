# Contributing

Thank you for considering a contribution to the MuleSoft CloudHub 2.0 Start/Stop Control project.

## Ways to contribute

- Report a reproducible bug or suggest an improvement.
- Improve setup, security, or troubleshooting documentation.
- Add validation or automated tests.
- Improve workflow reliability, error handling, or reporting.
- Review an open issue or pull request.

## Before you start

1. Read the README and [Security Policy](SECURITY.md).
2. Search existing issues and pull requests to avoid duplicates.
3. For a substantial change, open an issue first to discuss the design.
4. Never include real Anypoint credentials, access tokens, organization IDs that should remain private, customer data, or production logs.

## Development principles

- Preserve the current Start/Stop workflow inputs and behavior unless a change is explicitly discussed and documented.
- Keep the bring-your-own-credentials model. Do not add a central credential store or request users to share secrets.
- Use least-privilege permissions and read-only access wherever possible.
- Keep production actions explicit and protected by GitHub Environment approvals.
- Do not report success unless the final desired state and deployment state have been verified.
- Keep changes focused and avoid unrelated UI or workflow rewrites.

## Pull request process

1. Fork the repository and create a focused branch.
2. Make the smallest complete change.
3. Run the available checks locally:
   - `node --check app.js`
   - `python3 scripts/validate_project.py`
   - YAML syntax checks for changed workflow files, when Ruby is available.
4. Update documentation for any changed inputs, permissions, secrets, or operational behavior.
5. Open a pull request using the supplied template and explain:
   - the problem being solved
   - the approach taken
   - the tests/checks performed
   - any security or production impact
6. Respond constructively to review feedback.

## Reporting vulnerabilities

Do not report vulnerabilities or disclose secrets in public issues. Follow [SECURITY.md](SECURITY.md) for private reporting guidance.

## License

By contributing, you agree that your contributions are provided under the repository's [MIT License](LICENSE).
