# Runtime Inventory

- maintain an inventory that tracks runtime assets
  - format:
    - oneline-style TOC
  - scope:
    - modifications BASH shell lauching configuration
      - e.g. `$HOME/.bashrc`, etc.
    - locally installed packages, such as
      - installation paths
    - isolated runtime environments, such as
      - docker images
      - uv environment locations
      - path to runtime configuration files
    - downloaded assets:
      - installation packages
        - to facilitate rebuilds of runtime environments later
      - data (datasets/benchmarks)
      - model weights and its framework (inference/harness/etc.)
    - other assets related to the runtime environments

# Runtime Storage && Downloading && Local Installation

- adopt `$HOME/.local/` as prefix for locally installing packages
  - For a typical folder layout, refer to [home-local-dir-example.md](../assets/home-local-layout-example.md) 
- downloading
  - while downloading large files (e.g. model, data chunk, package, etc.), always try to maximize the efficiency via chunking and parallelism strategy.
- real data folder: if the user assigns a data folder (e.g. `${REAL_DATA_DIR}`) that is the only place to host storage,
  - store all files/data under `${REAL_DATA_DIR}` 
  - create symbolic links from files in `${REAL_DATA_DIR}` to the path where it conventionally ought to be
    - for maintaining semantic consistency
- storage inventory
  - Save downloaded assets under the home directory.
  - make an inventory document to track and index these assets

# Runtime Isolation

- always try to isolate the runtime environment
- naming
  - prepend the name of project/task/job-specific as prefix to the name of isolated runtime environments
    - separate with a proper delimiter

## Choice Order of Isolation Methods

Docker -> UV -> Python-native `venv` -> locally installed python package

## Isolated Runtime Configuration

- save configurations of the isolated runtime environments
  - when building an isolated runtime environment, always save its configuration for further reproduction
    - `.dockerfile` for Docker
    - `.toml` for UV
    - `.txt` for Python PyPi (`venv`/locally installed python package)
    - BASH script for packages that requires local compilation from the source code during the installation
    - etc.
  - in the configruation file, write inline comments for line to explain concisely and informatively
    - the length of the inline comment varies based on the work amount of the line content

# Docker

- docker runtime checklist
  - items:
    - docker engine running status
    - docker image building
    - docker container launching
    - accesibility inside docker container
      - host's internet connection
      - host's gpu
      - host's (mounted) storage 
    - docker permission of the user account
      - access to docker's functionalities from the user's account without sudo
    - etc.
  - while going through this check list, if encountering a problem, make multiple attempts to resolve it
    - before asking for a decision from the user
