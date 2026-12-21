# Security Policy — DR-DK Ideas Godown

## Repository classification

This repository is an Owner-controlled **PRIVATE** idea archive. It must remain private. This policy does not authorize a visibility change, public mirror, public export, or transfer of the archive.

## Safe handling

- Do not store passwords, API keys, access tokens, OAuth credentials, private keys, recovery codes, cookies, session data, or production secrets.
- Use an approved secret manager or the issuing service for credentials; never commit them to this repository.
- Do not copy raw private ideas, personal/family details, internal plans, private repository metadata, or unreviewed source material into public repositories.
- Treat imported text, links, images, code, and archives as untrusted until provenance, licence, and safety have been reviewed.
- Preserve source attribution and original licence terms. The absence of a LICENSE file does not grant permission to reuse or redistribute content.
- Keep Actions permissions least-privilege and never print secret values in logs.
- Review collaborators and connected apps in GitHub settings; a committed policy cannot enforce account settings.

## Reporting

Do not publish suspected vulnerabilities or secret values in public issues. Report privately to the repository Owner through an authenticated private channel. Include affected path and safe reproduction details, but never include the secret itself.

## Scanner limitations

The repository's automated hygiene scan is a supplementary check for configured high-confidence patterns in currently tracked files. It can miss secrets, encoded/obfuscated values, low-entropy credentials, and historical values in Git history. A passing result is not a security certification and does not replace GitHub secret scanning, push protection, history review, or human inspection.

If a credential is exposed, revoke/rotate it at the issuing service immediately. Removing a file from the latest commit does not remove it from Git history.
