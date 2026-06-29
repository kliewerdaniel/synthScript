# Deployment Requirements

## 1. Package Distribution

### DEP-01: PyPI Installation
The system shall be installable via `pip install specweave` from the Python Package Index (PyPI).

- **Acceptance Criteria:**
  - `pip install specweave` shall install the CLI tool and make `specweave` available on the PATH.
  - The package shall follow PEP 621 (pyproject.toml) with proper metadata (name, version, description, authors, license, classifiers).
  - A `py.typed` marker shall be included for PEP 561 compliance.
  - Installation shall succeed on Python 3.11+ on all three target platforms without compilation (no C extensions required).

### DEP-02: Optional Extras
The system shall support optional dependency groups for extended functionality.

- **Acceptance Criteria:**
  - `pip install specweave[openai]` shall install the OpenAI provider SDK.
  - `pip install specweave[anthropic]` shall install the Anthropic provider SDK.
  - `pip install specweave[ollama]` shall install the Ollama SDK (if applicable).
  - `pip install specweave[all]` shall install all optional dependencies.
  - The base installation (`specweave` without extras) shall install only core dependencies.

### DEP-03: Versioning
The system shall follow Semantic Versioning (SemVer 2.0.0) for all releases.

- **Acceptance Criteria:**
  - Version format: `MAJOR.MINOR.PATCH` with optional `-PRERELEASE` and `+BUILD` suffixes.
  - Public API changes shall be documented per SemVer rules.
  - A `specweave --version` command shall print the current version.

## 2. Single Binary Distribution (Optional)

### DEP-04: Binary Build
The system shall provide an optional single-binary distribution via PyInstaller or Nuitka for users who do not have Python installed.

- **Acceptance Criteria:**
  - `pip install specweave[binary]` or a separate `specweave-cli` package shall produce a standalone binary.
  - The binary shall be self-contained (statically linked where possible) and require no runtime dependencies.
  - Binary size shall not exceed 50MB (compressed).
  - Platform-specific binaries shall be built: macOS (x86_64 + arm64), Linux (x86_64), Windows (x86_64).

### DEP-05: Binary Verification
Binary releases shall be signed and checksums provided.

- **Acceptance Criteria:**
  - Each release shall publish `SHA256SUMS` and `SHA256SUMS.asc` (GPG-signed).
  - A `specweave verify` command (or separate script) shall verify the binary checksum and signature.

## 3. Minimal Dependencies

### DEP-06: Core Dependency Count
The base installation shall have no more than 5 direct runtime dependencies (excluding Python stdlib).

- **Acceptance Criteria:**
  - `pip install specweave` followed by `pip freeze` shall show 5 or fewer additional packages.
  - The dependency tree shall be shallow (no deep nested dependencies beyond 2 levels).
  - Each dependency must be actively maintained and widely used.

### DEP-07: Dependency Audit
All dependencies shall be audited for security, license compatibility, and maintenance status.

- **Acceptance Criteria:**
  - Dependencies shall be checked against `pip-audit` or equivalent in CI.
  - All licenses shall be OSI-approved and compatible with the project license (MIT).
  - Unmaintained or archived upstream packages shall trigger a dependency review.

## 4. Configuration

### DEP-08: YAML/JSON Configuration
The system shall read configuration from YAML and JSON files.

- **Acceptance Criteria:**
  - `specweave --config specweave.yaml` shall load the specified configuration file.
  - Without `--config`, the system shall look for `specweave.yaml`, `specweave.yml`, `specweave.json`, and `specweave.jsonc` in the current directory and parent directories (walking up to the repository root or home directory).
  - JSONC (JSON with comments) shall be supported for JSON config files.

### DEP-09: Configuration Schema
Configuration shall be validated against a defined schema.

- **Acceptance Criteria:**
  - `specweave config validate` shall validate the active configuration against the schema and report all errors.
  - An invalid configuration shall produce a non-zero exit code and a list of validation errors with file paths and line numbers.
  - The schema shall be published at a known location and included in the package documentation.

### DEP-10: Config Precedence
Configuration values shall be resolved with the following precedence (highest to lowest):

1. CLI flags
2. Environment variables
3. Project-local config file
4. User-level config file (`~/.specweave/config.yaml`)
5. System-level config file (`/etc/specweave/config.yaml`)
6. Built-in defaults

## 5. Environment Variable Support

### DEP-11: Standardized Environment Variables
All configuration keys shall be overridable via environment variables using the `SPECWEAVE_` prefix.

- **Acceptance Criteria:**
  - Config key `graph.storage.path` shall be overridable via `SPECWEAVE_GRAPH_STORAGE_PATH`.
  - Nested keys shall use underscores as separators.
  - Environment variable values shall be parsed as the same type as the config schema expects (string, integer, float, boolean, list, dict).
  - Boolean values shall accept: `true`, `false`, `1`, `0`, `yes`, `no` (case-insensitive).

### DEP-12: .env File Support
The system shall optionally read environment variables from a `.env` file in the project root.

- **Acceptance Criteria:**
  - `specweave --env-file .env` shall load variables from the specified file.
  - Without `--env-file`, the system shall not automatically load `.env` files unless configured to do so.
  - `.env` files shall be listed in `.gitignore` recommendations in the project template.

## 6. Git Integration

### DEP-13: Repository Detection
The system shall detect the Git repository root and use it as the project root.

- **Acceptance Criteria:**
  - Running `specweave` inside a Git repository shall default all paths relative to the repository root.
  - If not in a Git repository, the current working directory shall be used.
  - `specweave init` shall optionally create a Git repository if one does not exist.

### DEP-14: .gitignore Integration
The `specweave init` command shall add `.specweave/` and `.env` to `.gitignore` if a Git repository is detected.

- **Acceptance Criteria:**
  - Running `specweave init` in a Git repository shall check `.gitignore` for `.specweave/` and `.env` and add them if absent.
  - The command shall report what was added.

### DEP-15: Git Hooks (Optional)
The system shall optionally install pre-commit hooks to validate specs before commit.

- **Acceptance Criteria:**
  - `specweave init --hooks` shall install a pre-commit hook that runs `specweave synth validate`.
  - The hook shall block commits with validation errors.
  - The hook shall be uninstallable via `specweave init --no-hooks`.

## Cross-References

- Environment variables for API keys are covered in [security.md](security.md) Section 1.
- Python version requirements are in [nonfunctional.md](nonfunctional.md) Section 6.
- Cross-platform testing requirements are in [testing.md](testing.md).
- Configuration privacy (local storage) is covered in [privacy.md](privacy.md).

## Open Questions

1. **OQ-DEP-01:** Should the binary distribution include optional dependencies (OpenAI, Anthropic) or be strictly the core?
2. **OQ-DEP-02:** Should there be a Homebrew formula for macOS and a Scoop/Chocolatey package for Windows?
3. **OQ-DEP-03:** Should configuration support includes/imports from other files (e.g., `!include` directives)?
4. **OQ-DEP-04:** Should the system support pipx installation for isolated environments?

## Assumptions

- **ASM-DEP-01:** Most users will install via pip in a virtual environment; binary distribution is for CI/CD or users without Python.
- **ASM-DEP-02:** Python 3.11+ is available on the target platform; official Python installers are the recommended first step.
- **ASM-DEP-03:** Git is the primary VCS; no other version control systems will be supported.
- **ASM-DEP-04:** Configuration files are manually edited; no GUI configuration tool is planned.

## Risks

- **RSK-DEP-01:** Binary distribution via PyInstaller may trigger false positives from antivirus software due to packing.
- **RSK-DEP-02:** The "5 or fewer dependencies" constraint may be difficult to maintain as features grow; periodic dependency reviews are needed.
- **RSK-DEP-03:** GitPython (if used) is a large dependency with many transitive deps; may need to use `git` CLI directly via subprocess to keep dependency count low.
