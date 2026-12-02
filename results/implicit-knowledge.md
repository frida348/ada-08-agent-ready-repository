# Implicit knowledge found

IK-01. The README provides the unittest discovery command. The trial still had to inspect the module and tests to determine who owns normalization and which regression to add. Make ownership discoverable in ARCHITECTURE.md and docs/REPO_MAP.md.

IK-02. The baseline has no shared completion gate. A passing unittest invocation says nothing about accidentally tracked local configuration or missing operating instructions. Make both checks executable and use the same command in CI.
