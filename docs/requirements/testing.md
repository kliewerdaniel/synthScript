# Testing Requirements

## 1. Unit Tests

### TST-01: Core Logic Coverage
All core logic modules shall have unit test coverage of at least 90% (line coverage).

- **Acceptance Criteria:**
  - `pytest --cov=specweave --cov-report=term` shall show >= 90% line coverage for the `specweave` package.
  - The following modules shall have 100% critical-path coverage:
    - Graph data model (node/edge types, serialization/deserialization)
    - SynthScript lexer and parser
    - SynthScript validator
    - Plan decomposition logic
    - Configuration loading and merging

### TST-02: Test Framework
All unit tests shall use pytest with the following conventions:

- Tests reside in `tests/unit/` mirroring the `src/` package structure.
- Test files named `test_<module>.py`.
- Test functions named `test_<scenario>`.
- Fixtures in `tests/conftest.py` and `tests/unit/conftest.py`.
- Parametrized tests for multiple input/output combinations.

### TST-03: Property-Based Testing
Complex graph operations (shortest path, topological sort, cycle detection) shall include property-based tests using Hypothesis.

- **Acceptance Criteria:**
  - `hypothesis` listed as a test dependency.
  - At least one property-based test per complex graph operation.
  - Properties shall be checked with at least 100 random examples per run.

### TST-04: Error Path Testing
All error conditions (invalid input, missing files, parse errors, network failures) shall have dedicated test cases.

- **Acceptance Criteria:**
  - Every public function that raises an exception shall have at least one test for each documented exception.
  - `pytest.raises` shall be used to assert expected exceptions.
  - Edge cases: empty files, unicode in identifiers, deeply nested structures, circular references.

## 2. Integration Tests

### TST-05: AgentRQ Connectivity
Integration tests shall verify connectivity and basic interaction with AgentRQ agents.

- **Acceptance Criteria:**
  - Tests reside in `tests/integration/`.
  - Test the full task lifecycle: create, assign, execute (mock), complete, and verify status.
  - Tests shall use a mock AgentRQ server (see TST-10).
  - Network-dependent tests shall be marked with `@pytest.mark.network` and skipped by default.

### TST-06: Filesystem Operations
Integration tests shall verify correct behavior of all filesystem-dependent operations.

- **Acceptance Criteria:**
  - Test graph ingest with real directories of markdown files.
  - Test config file discovery from multiple locations (current dir, parent dirs, home dir).
  - Test `.env` file loading.
  - Test git integration (init, hook installation, commit).
  - Tests shall use `tmp_path` fixtures for isolation.

### TST-07: CLI End-to-End
Integration tests shall verify CLI command parsing, execution, and output.

- **Acceptance Criteria:**
  - Use `click.testing.CliRunner` (or `pytest-click`) for CLI testing.
  - Every CLI command shall have at least one integration test.
  - Tests shall verify exit codes, stdout, stderr, and side effects (file creation, graph state changes).

## 3. End-to-End Tests

### TST-08: Full Pipeline E2E
End-to-end tests shall exercise the complete pipeline from markdown ingestion to artifact generation.

- **Acceptance Criteria:**
  - Tests reside in `tests/e2e/`.
  - Each E2E test shall:
    1. Create a temporary directory with sample markdown files and `.sspec` files.
    2. Run `specweave graph ingest --dir <tmp>`.
    3. Run `specweave synth compile --dir <tmp>`.
    4. Run `specweave plan generate --spec <tmp>`.
    5. Run `specweave plan decompose --plan <output>`.
    6. Run `specweave agent create --plan <output>` with mock AgentRQ.
    7. Run `specweave agent assign --task <id>` with mock AgentRQ.
    8. Run `specweave artifact doc --task <id>` and `specweave artifact commit`.
  - Each step shall verify expected output files and exit codes.
  - Full E2E tests shall complete within 5 minutes.

### TST-09: Regression Suite
A regression test suite shall capture and replay known issues.

- **Acceptance Criteria:**
  - Each bug fix shall include a regression test before the fix is merged.
  - Regression tests shall be clearly documented with references to the issue tracker.
  - `tests/regression/` directory shall contain regression tests grouped by issue number or module.

## 4. Test Fixtures

### TST-10: Graph Test Fixtures
Reusable fixtures shall provide pre-built graph data for testing.

- **Acceptance Criteria:**
  - `small_graph`: 10 nodes, 20 edges for quick unit tests.
  - `medium_graph`: 100 nodes, 500 edges for integration tests.
  - `large_graph`: 1000 nodes, 5000 edges for performance tests.
  - `cyclic_graph`: Graph with known cycles for dependency resolution tests.
  - `disconnected_graph`: Graph with multiple components for traversal tests.
  - Fixtures shall provide both in-memory graph objects and serialized JSON files.

### TST-11: SynthScript Test Fixtures
Reusable fixtures shall provide sample SynthScript files.

- **Acceptance Criteria:**
  - `simple_spec`: A single `.sspec` file with basic declarations.
  - `multi_file_spec`: 5 `.sspec` files with cross-references.
  - `invalid_specs`: Collection of `.sspec` files with known errors (parse error, type error, circular dependency).
  - `minimal_spec`: The minimal valid `.sspec` file.
  - All fixtures shall be files in `tests/fixtures/sspec/`.

### TST-12: Directory Fixtures
Reusable fixtures shall provide sample project directories.

- **Acceptance Criteria:**
  - `sample_project/`: Directory with `docs/` (markdown), `specs/` (SynthScript), `.git/` (minimal), `.gitignore`.
  - `sample_project_no_git/`: Same without `.git/`.
  - `sample_project_with_env/`: Includes `.env` file.

## 5. Mock LLM Providers

### TST-13: Mock Provider Interface
A mock LLM provider shall allow deterministic testing of all LLM-dependent features.

- **Acceptance Criteria:**
  - The mock provider implements the same interface as real providers.
  - Responses are configurable via fixture parameters (return a specific string, raise an error, simulate delay).
  - The mock records all prompts received for assertion in tests.
  - Tests using the mock provider shall be deterministic (no randomness, no network).

### TST-14: Mock AgentRQ Server
A mock AgentRQ server shall simulate the AgentRQ API for integration tests.

- **Acceptance Criteria:**
  - The mock server supports all AgentRQ API endpoints used by SpecWeave.
  - Configurable behaviors: immediate completion, delayed completion, failure.
  - The mock server runs on a random available port during tests.
  - Tests can assert on requests received by the mock server.

### TST-15: Deterministic Test Mode
A `SPECWEAVE_TEST_MODE=1` environment variable shall enable deterministic behavior: fixed random seeds, disabled network, mocked clocks.

- **Acceptance Criteria:**
  - Setting the env var shall disable all non-deterministic code paths.
  - Random seeds for graph generation, task scheduling, etc. shall be fixed.
  - Time-dependent operations shall use a configurable mock clock.
  - Tests that require this mode shall be marked with `@pytest.mark.deterministic`.

## 6. Continuous Integration

### TST-16: GitHub Actions CI
All tests shall run automatically on GitHub Actions for every push and pull request.

- **Acceptance Criteria:**
  - `.github/workflows/ci.yml` shall define the CI pipeline.
  - Matrix: Python 3.11, 3.12, and latest 3.x on macOS, Linux, and Windows.
  - Job steps:
    1. Checkout repository
    2. Setup Python from matrix
    3. Install dependencies (`pip install -e ".[test]"`)
    4. Run linters: `ruff check .`, `ruff format --check .`
    5. Run type checker: `mypy specweave`
    6. Run unit tests: `pytest tests/unit -v`
    7. Run integration tests (network skipped): `pytest tests/integration -v -m "not network"`
    8. Upload coverage report

### TST-17: Separate E2E Workflow
End-to-end tests shall run in a separate, triggered workflow (not on every push).

- **Acceptance Criteria:**
  - `.github/workflows/e2e.yml` shall define the E2E pipeline.
  - Triggered manually (`workflow_dispatch`) and on pushes to `main`.
  - Matrix: Linux only (most stable for E2E), latest Python.
  - E2E tests shall run with `pytest tests/e2e -v`.
  - E2E tests that require LLM providers shall use mock providers (TST-13).

### TST-18: Pre-Merge Checks
The following checks shall pass before merging to `main`:

- All linting and type-checking pass.
- All unit tests pass on all three platforms.
- All integration tests pass on Linux (network-disabled tests).
- Coverage is >= 90%.
- No dependency vulnerabilities (`pip-audit`).

## Cross-References

- Performance benchmarks (for test comparisons) are in [performance.md](performance.md).
- Mocking LLM providers relates to security in [security.md](security.md).
- CI configuration interacts with deployment packaging in [deployment.md](deployment.md).
- E2E test scenarios map to functional requirements in [functional.md](functional.md).

## Open Questions

1. **OQ-TST-01:** Should the E2E workflow include real LLM provider tests (with cost budget)?
2. **OQ-TST-02:** Should snapshot testing (pytest-snapshot) be used for plan generation output?
3. **OQ-TST-03:** What is the acceptable flaky test rate? Should flaky tests be retried automatically?
4. **OQ-TST-04:** Should performance benchmarks be run in CI or separately?

## Assumptions

- **ASM-TST-01:** Tests are run in a clean environment; no assumed prior state.
- **ASM-TST-02:** CI runners have sufficient resources (2+ cores, 4GB RAM) for the test suite.
- **ASM-TST-03:** Mock providers are accurate enough to catch real integration issues; they are not a substitute for occasional real provider tests.
- **ASM-TST-04:** The 90% coverage target applies to the core library, not CLI entry points or generated code.

## Risks

- **RSK-TST-01:** Large_graph fixture (1000 nodes) may slow down CI; consider lazy-loading or generating on demand.
- **RSK-TST-02:** Cross-platform CI on Windows may uncover path separator, encoding, or permission issues not caught on Linux/macOS.
- **RSK-TST-03:** Mock AgentRQ server may drift from real API behavior if the AgentRQ API changes.
- **RSK-TST-04:** E2E tests that are too slow (>5 minutes) may discourage developers from running them locally.
