# Security

opensourceit is a set of instructions and a standard-library Python script.
The main risks are an agent being steered by content it reads during recon,
and the script mishandling files.

To report a vulnerability, please use GitHub's private vulnerability reporting
("Report a vulnerability" under the Security tab) rather than a public issue.
Include steps to reproduce and the agent you used.

Things we treat as security bugs:

- Wording in the skill that could lead an agent to follow instructions found
  in a target's pages, a dependency's README or search results.
- Wording that could lead an agent to bypass logins, paywalls, DRM or bot checks.
- `osi.py` reading or writing outside the paths it was given, or running
  anything it downloaded.
