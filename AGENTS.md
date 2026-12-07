# FreeCAD model maintenance

## Starting another model

- Use the current `marinecircuits/freecad-model-template` template when asked to create a new FreeCAD model repository. Carry over its build, export, versioning and release workflow conventions.
- Check upstream stable GitHub Action releases and their runtime requirements before copying workflow versions. Keep version pins current through reviewed Dependabot updates; do not copy obsolete actions from an older model repository.
- Repository visibility is a per-project decision. This template is public; follow the user's instruction for each new model.
- Replace the starter cube, model names, parameters, validation probes and release notes with those appropriate to the requested design. Keep useful editable native features and spreadsheet expressions.

## Model changes

- Treat `dimensions.json` and the generator as the reproducible source. Keep the committed native `.FCStd` consistent with them.
- Preserve editable features and parameter expressions. Do not flatten an editable model into an opaque imported solid.
- Let GitHub Actions perform the committed-model, export and parameter-edit checks. Inspect the result for the exact final commit and fix failures or deprecation warnings before reporting success.
- Keep meaningful checks for solid validity, expected dimensions and volume, watertight and correctly oriented STL, native/STEP reopenability and parameter edits. Adapt checks when replacing the starter geometry.
- Keep generated exports in `dist/` and workflow/release artifacts. Do not commit STL/STEP exports, CAD backups, printer G-code, credentials or build outputs.
- Name workflow artifact bundles `<repository-name>-cad-run-<run-id>-attempt-<attempt>` so new runs and build retries have distinct downloadable ZIP names. Pass the actual build artifact name to the release job, including release-only retries. Let GitHub provide the download ZIP without nesting another ZIP.
- Append `-vMAJOR.MINOR.PATCH` before the extension of each packaged FreeCAD, STEP and STL file. Version these filenames before generating `SHA256SUMS`. Use stable names for the editable source, local exports and metadata.
- Work from current `main` in a new branch and open a pull request for changes to an existing repository. Follow the user's current authorization for merges and publication.

## Version and release policy

- Start each new model at `0.1.0` with Commitizen's `major_version_zero = true`.
- Keep `VERSION` and the Commitizen version in plain `MAJOR.MINOR.PATCH` format. Prefix release tags with lowercase `v`, for example `v0.1.0`, using Commitizen's `tag_format = "v$version"`.
- Do not use alpha, beta, rc, any other prerelease suffix or build metadata in versions or tags.
- Keep `VERSION` and `.cz.toml` consistent. Use Conventional Commits and Commitizen to choose the next version.
- During the zero-major phase, breaking changes increase the minor version, for example `0.1.0` to `0.2.0`. Reaching `1.0.0` is an explicit decision that also disables `major_version_zero`.
- Let the release workflow create version tags: a push to `main` whose `VERSION` has no `v` tag yet tags the exact tested commit and publishes it. Prepare releases with `cz bump --version-files-only` and a commit; do not push version tags by hand.
- Keep the release guards: the template repository and any repository whose `release-bundles.json` still names `starter` never publish.
- Release only the exact tested commit after its CAD checks pass. Publish normal GitHub releases, never prereleases.
- Never overwrite an existing release, replace published assets or move an existing version tag.
- Publish one versioned ZIP per model variant. Include the variant name in the ZIP and CAD filenames, even for the default variant. Include native FreeCAD, STEP and STL files for the variant and any shared parts, along with validation output, available previews and SHA-256 checksums. Duplicate shared files across ZIPs so each download is complete. Define the bundles in `release-bundles.json` and verify the uploaded ZIPs before publishing.
- Keep the README's artifact naming, versioning and release instructions aligned with the implementation.
