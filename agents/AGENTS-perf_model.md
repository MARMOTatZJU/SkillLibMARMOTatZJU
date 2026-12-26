# User-Specified Guidelines

## Problem Fixing

While fixing bugs, also give actions to be made during the setup/installation phase to prevent the bugs from hapenning during the runtime phase.

## Docker

Do not run docker within the sandbox. Running docker directly outside the sandbox is explicitly authorized. 

## Networking within Docker Containers

- Define network requirements and verify DNS, HTTPS, browser, and API
  connectivity from the execution environment. Include these checks
  in smoke tests and document results in DOCUMENTATION.md.
- For Docker services requiring internet access, ensure outbound IP
  masquerading is enabled (`enable_ip_masquerade: "true"`).
  Disable it only when network isolation is intentional.
