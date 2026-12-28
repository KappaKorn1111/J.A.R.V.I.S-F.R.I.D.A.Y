# Sources and audit method

Audit date: 2026-12-28. Primary evidence is the GitHub repository at pinned `main` commit `3e46f4870df4ebd3d7d1b39ad13667950dd7ec13`, not a search index or inferred project layout. All negative inventory claims apply only to this complete tracked Git tree at that commit. Local scratch copies of the six docs matched their Git blob hashes; scratch is not a checked-out Git repository. No files outside the linked project were treated as project content.

| ID | Primary source or executed check | Used for / limitation |
| --- | --- | --- |
| E1 | [Complete recursive Git tree](https://api.github.com/repos/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/git/trees/08f5be970d0c1e859244314fd493fb7b255dc823?recursive=1) for [baseline commit](https://github.com/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/commit/3e46f4870df4ebd3d7d1b39ad13667950dd7ec13); response `truncated=false` | Complete tracked-path list (one README and six docs); proves absence of tracked code/manifests/workflows in that commit. Does not inspect other branches, untracked machines, or external services. |
| E2 | [README.md at audited commit](https://github.com/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/blob/3e46f4870df4ebd3d7d1b39ad13667950dd7ec13/README.md) | Read as `# J.A.R.V.I.S-F.R.I.D.A.Y`; 25 bytes. |
| E3 | Pinned [product charter](https://github.com/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/blob/3e46f4870df4ebd3d7d1b39ad13667950dd7ec13/docs/PRODUCT_CHARTER.md), [system scope](https://github.com/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/blob/3e46f4870df4ebd3d7d1b39ad13667950dd7ec13/docs/SYSTEM_SCOPE.md), [definition of done](https://github.com/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/blob/3e46f4870df4ebd3d7d1b39ad13667950dd7ec13/docs/DEFINITION_OF_DONE.md), [security](https://github.com/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/blob/3e46f4870df4ebd3d7d1b39ad13667950dd7ec13/docs/SECURITY_PRINCIPLES.md), [non-goals](https://github.com/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/blob/3e46f4870df4ebd3d7d1b39ad13667950dd7ec13/docs/NON_GOALS.md), [decisions](https://github.com/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/blob/3e46f4870df4ebd3d7d1b39ad13667950dd7ec13/docs/DECISIONS.md) | Requirements and documentation mismatch; these are planned controls, not runtime evidence. |
| E4 | Audit executor: `python3 --version` => `3.12.16`; `node --version` => `v24.24.0`; `npm --version` => `11.21.3`; `git --version` => `2.56.1`; local `git hash-object docs/*.md` matched E1; read-only Python docs check passed; `rg` limited secret-pattern scan found zero matches (exit 1). | Reproducible local tool output; host versions do not set project versions. No code-specific checks were runnable. |
| E5 | [GitHub `main` branch metadata](https://api.github.com/repos/KappaKorn1111/J.A.R.V.I.S-F.R.I.D.A.Y/branches/main), observed at audit | `protected=false` and no required status checks. May change after audit; verify again before any release. |

## Official technical references checked for interpretation

These are **reference documentation**, not proof that a library, API or security control exists in this project:

- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax): workflow YAML belongs under `.github/workflows/`.
- [Python `pyproject.toml` guide](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/): package metadata, dependencies and Python constraints can be declared there; absence is observed through E1.
- [npm `package.json` reference](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/): scripts/dependencies/engine declarations depend on a project manifest; none is tracked.
- [Home Assistant REST API](https://developers.home-assistant.io/docs/api/rest/) and [WebSocket API](https://developers.home-assistant.io/docs/api/websocket/): informs the charter's optional adapter boundary, no live connection verified.
- [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), [Redis eviction](https://redis.io/docs/latest/develop/reference/eviction/) and [OpenAI API authentication](https://developers.openai.com/api/reference/overview#authentication): inform design decisions in [DECISIONS.md](DECISIONS.md); no package or service was selected by this audit.

## Reproduction notes

1. Read the pinned recursive tree and check `truncated=false` before claiming a path is absent. Read README and six docs at the same commit.
2. Re-run local document checks on a verified copy: decode UTF-8, assert top-level heading, final newline, no trailing whitespace, resolve internal Markdown links, count R1 gate rows and D decision rows. The audit result was PASS for all six existing docs, 16 R1 gates, 13 decisions.
3. Re-run `rg` pattern scan for secret-like literals; a zero-match scan is limited evidence, not a security proof. No application test/build/smoke command exists at the audited commit.
4. Before acting on this audit, recheck current `main` and compare to pinned commit; new commits invalidate the negative inventory claims.
