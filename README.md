# FreeCAD model template

Marine Circuits' reusable starting point for editable FreeCAD models, automated CAD checks, STL and STEP exports, and GitHub releases.

## Versioning policy

- Start each new model at **0.1.0**.
- Use Commitizen with **`major_version_zero = true`** during initial development. Breaking changes increase the minor version within the zero series, for example **0.1.0 → 0.2.0**.
- Use only **`MAJOR.MINOR.PATCH`**, such as `0.1.0`, `0.1.1`, and `0.2.0`.
- Do not use a `v` prefix, alpha, beta, release-candidate, other prerelease suffixes, or build metadata.
- Keep `VERSION`, the Commitizen version, and release tags consistent. The release workflow rejects any version or tag that does not follow this policy.
- Publish normal GitHub releases, never GitHub prereleases. Never replace an existing release or move an existing version tag.
- Move to **1.0.0** only as an explicit decision. Disable `major_version_zero` when making that change.

## Starting a new model

Use this repository's **Use this template** button to create a new repository in the intended organization. Keep the workflows, version policy, and maintenance instructions. Replace the generic 20 mm starter cube with the new model and its parameters.

The source of the starter geometry is `dimensions.json` together with the generator. The editable native model is `starter.FCStd`; its spreadsheet drives the dimensions. Keep the committed native model consistent with its source parameters.

## Build and export

GitHub Actions runs the CAD checks and produces FreeCAD, STEP, and STL files. Pull requests and pushes to `main` produce downloadable workflow artifacts. Publishing a plain version tag creates a release only after the tagged model passes its checks.

Generated exports belong in `dist/` and in workflow or release artifacts. Do not commit generated STL/STEP files, printer G-code, FreeCAD backups, or build output.

## Maintaining action versions

Start future model repositories from the current version of this template. Before creating a new model repository, check the upstream stable releases and runtime requirements for each action, then use the reviewed versions in the template. Do not assume a copied action version remains current indefinitely.

Dependabot proposes updates to GitHub Actions and the development dependencies weekly. Review and run the workflows before merging those updates. Inspect workflow logs for deprecation warnings as well as failures.

## Instructions for future changes

See [AGENTS.md](AGENTS.md) for the model, workflow, versioning, and release conventions that should be retained when creating or modifying a model repository.
