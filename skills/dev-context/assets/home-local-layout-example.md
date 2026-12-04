# `~/.local/` Layout

On Linux, `~/.local/` is a common per-user installation prefix. Its layout often resembles `/usr/local/`.

```text
~/.local/
├── bin/                  # Commands and executable scripts
├── include/              # C and C++ headers
├── lib/                  # Libraries and language-specific modules
│   └── pkgconfig/        # pkg-config metadata for libraries
├── libexec/              # Internal helper executables
└── share/                # Architecture-independent package data
    ├── applications/     # Desktop launchers (.desktop files)
    ├── man/              # Manual pages, grouped by section
    └── mypackage/        # Data files for a specific package
```

Each package creates only the directories it needs. A command-line package might install just `~/.local/bin/mytool` and `~/.local/share/man/man1/mytool.1`. To run `mytool` by name, make sure `$HOME/.local/bin` is on your `PATH`.
