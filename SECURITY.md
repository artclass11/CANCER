# Security policy

## Scope
This project currently provides public literature and clinical-trial discovery only. It must not process identifiable patient information.

## Reporting
Please do not publish exploitable vulnerabilities, secrets or private information in public issues. Use GitHub's private vulnerability reporting feature when enabled, or contact the maintainers through the repository's private security contact.

## Security requirements
- Never commit API keys, passwords, private keys or patient data.
- Validate and bound user inputs.
- Use HTTPS for upstream data sources.
- Apply request timeouts and bounded retries.
- Render third-party content as text, not executable HTML.
- Keep dependencies maintained and review security advisories.
- Avoid logging user-submitted sensitive information.
- Treat upstream records and external links as untrusted data.
