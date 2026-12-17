# MuleSoft API Control

MuleSoft API Control is an open-source GitHub Actions project for managing CloudHub 2.0 application lifecycle operations and deploying Mule projects without Anypoint Studio.

## Documentation

- [Getting Started](Getting-Started)
- [Start and Stop Operations](Start-and-Stop-Operations)
- [Studio-free Deployment](Studio-free-Deployment)
- [Health Audit](Health-Audit)
- [Environments and Secrets](Environments-and-Secrets)
- [Troubleshooting](Troubleshooting)
- [Security and Operations](Security-and-Operations)

## Repository Links

- [Project README](https://github.com/Narsing-s/ci-cd-mule-up-down)
- [GitHub Actions](https://github.com/Narsing-s/ci-cd-mule-up-down/actions)
- [Control UI](https://narsing-s.github.io/ci-cd-mule-up-down/)
- [Issues](https://github.com/Narsing-s/ci-cd-mule-up-down/issues)

## Safety Model

The project uses a bring-your-own-credentials model. Anypoint and SMTP credentials remain in the owner's GitHub Secrets or Environment secrets. Lifecycle operations require explicit confirmations, and production operations should use GitHub Environment protection and required reviewers.
