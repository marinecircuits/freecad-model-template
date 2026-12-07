# FreeCAD model template

Marine Circuits' reusable starting point for editable FreeCAD models, automated CAD checks, STL and STEP exports, and GitHub releases.

## Versioning policy

- Start each new model at **0.1.0**.
- Use Commitizen with **`major_version_zero = true`** during initial development. Breaking changes increase the minor version within the zero series, for example **0.1.0 → 0.2.0**.
- Keep `VERSION` and the Commitizen version in **`MAJOR.MINOR.PATCH`** format, such as `0.1.0`, `0.1.1`, and `0.2.0`.
- Prefix release tags with lowercase **`v`**, for example `v0.1.0`, `v0.1.1`, and `v0.2.0`. Commitizen uses `tag_format = "v$version"`.
- Do not use alpha, beta, release-candidate, other prerelease suffixes, or build metadata.
- Keep `VERSION` and the Commitizen version equal; the release workflow tags each release `v` followed by that version and rejects any version that does not follow this policy. Do not push version tags by hand.
- Publish normal GitHub releases, never GitHub prereleases. Never replace an existing release or move an existing version tag.
- Move to **1.0.0** only as an explicit decision. Disable `major_version_zero` when making that change.

## Starting a new model

Use this repository's **Use this template** button to create a new repository in the intended organization. Keep the workflows, version policy, and maintenance instructions. Replace the generic 20 mm starter cube with the new model and its parameters.

The source of the starter geometry is `dimensions.json` together with the generator. The editable native model is `starter.FCStd`; its spreadsheet drives the dimensions. Keep the committed native model consistent with its source parameters.

## Build and export

GitHub Actions runs the CAD checks and produces FreeCAD, STEP, and STL files. Pull requests and pushes to `main` produce downloadable workflow artifacts. A push to `main` with a new version tags and releases that commit only after its model passes the checks.

The checks reopen the committed FreeCAD file, exercise its spreadsheet parameter, regenerate the model, reopen the exports, and check solid validity, dimensions, volume, STL watertightness and triangle orientation. Artifacts include the versioned FreeCAD, STEP and STL files, `validation.json`, release notes, the version and `SHA256SUMS`.

To generate the native file after changing the starter's parameters:

```bash
docker build -t freecad-template .
docker run --rm -v "$PWD:/work" freecad-template
```

Commit the updated source and root `starter.FCStd`; GitHub runs the model checks. For a local investigation of a failed check, the same check is available as:

```bash
docker run --rm -v "$PWD:/work" --entrypoint /usr/bin/python3 freecad-template test_freecad.py
```

Generated exports belong in `dist/` and in workflow or release artifacts. Do not commit generated STL/STEP files, printer G-code, FreeCAD backups, or build output.

## Artifact naming

Use the same model base name for the editable FreeCAD file and its exports. The
starter uses `starter`; replace that name consistently in the generator, tests
and workflow when creating a new model, for example `cube-60mm`.

| File | Local starter filename | Packaged filename for `v0.1.0` |
| --- | --- | --- |
| Editable FreeCAD model | `starter.FCStd` | `starter-v0.1.0.FCStd` |
| STEP export | `starter.step` | `starter-v0.1.0.step` |
| STL export | `starter.stl` | `starter-v0.1.0.stl` |

Both GitHub Actions bundles and GitHub releases append `-vMAJOR.MINOR.PATCH`
before each CAD extension. The workflow uses the version from `VERSION`, which
also names the release tag. Checksums use the packaged
filenames. The metadata filenames are `validation.json`, `VERSION`,
`RELEASE_NOTES.md`, `SHA256SUMS`, and `CHANGELOG.md` when one exists.

The GitHub Actions artifact bundle is named
**`<repository-name>-cad-run-<run-id>-attempt-<attempt>`**. GitHub's artifact
download adds `.zip`, for example
`cube-60mm-cad-run-123456789-attempt-1.zip`. Each new workflow run has a new run
ID, and rerunning the build changes the attempt number, so builds get distinct
ZIP names even when they use the same commit. Downloading the same artifact
again keeps the same name; the name identifies the build, not the download click.

The workflow defines the name once as `CAD_ARTIFACT_NAME`. The build passes
that name to the release job so a release-only retry still downloads the
successful build's exact bundle. GitHub provides a single ZIP of the build files.

Each GitHub release offers one ZIP per model variant, for example
`starter-v0.1.0.zip`. Give each variant an explicit name, including the default
when several variants exist. Configure `release-bundles.json` with a bundle name
and the CAD file stems for each variant. Include any shared parts in each
applicable bundle. Every ZIP contains the variant's FreeCAD, STEP and STL files,
its shared parts, validation report, other shared metadata and a `SHA256SUMS`
file for its contents. When a build renders a preview, add it to `shared` so it
appears in every ZIP.

## Commitizen and releases

Install the pinned development dependency in a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
```

Use Conventional Commits. `fix:` changes normally increase the patch version; `feat:` changes increase the minor version. With major version zero enabled, a breaking commit such as `feat!:` also increases the minor version. The configuration is in [`.cz.toml`](.cz.toml).

The release workflow creates the version tags; do not push them by hand. A push to `main` releases when the repository has no `v` tag for its `VERSION` yet:

- The template repository never publishes. Neither does a repository whose `release-bundles.json` still names `starter`, so a new repository does not release the starter cube.
- A new repository created from this template starts at `0.1.0` and has no inherited release tags. The first push to `main` after the starter is replaced, its checks pass and `RELEASE_NOTES.md` describes the model releases `v0.1.0`.
- If the tag already exists on an earlier commit, the version was not increased and nothing is released, so ordinary changes and Dependabot updates do not publish.

For later releases, prepare the version change on a branch from current `main`. Update `RELEASE_NOTES.md` and commit it, then update the version files without creating a tag:

```bash
cz bump --version-files-only --check-consistency --yes
git commit -am "chore(release): <old version> → $(cat VERSION)"
```

Commitizen updates `.cz.toml`, `VERSION` and `CHANGELOG.md`. Use `cz bump` without prerelease, development-release or build-metadata flags. The CI version gate checks the plain three-part version independently of Commitizen. Open a pull request, or push the commit if `main` accepts direct pushes; the release happens when the change reaches `main`.

The release job validates the exact pushed model, checks the tested artifacts, creates an annotated `vMAJOR.MINOR.PATCH` tag on that commit, uploads the ZIPs to a draft release, downloads them, verifies their SHA-256 checksums and then publishes a normal release. Pull requests and manual build runs produce artifacts without publishing releases. If a run fails after creating the tag, rerunning it resumes: it replaces only an unpublished draft and never changes a published release or an existing tag.

For the deliberate transition to `1.0.0`, disable `major_version_zero` in `.cz.toml` and use an explicit breaking-change release. See the upstream [Commitizen bump documentation](https://commitizen-tools.github.io/commitizen/commands/bump/) for the versioning behavior.

## Maintaining action versions

Start future model repositories from the current version of this template. Before creating a new model repository, check the upstream stable releases and runtime requirements for each action, then use the reviewed versions in the template. Do not assume a copied action version remains current indefinitely.

Dependabot proposes updates to GitHub Actions and the development dependencies weekly. Review and run the workflows before merging those updates. Inspect workflow logs for deprecation warnings as well as failures.

The initial action versions were checked on 4 December 2026. Each of these actions uses Node.js 24:

| Action | Version | Upstream release |
| --- | --- | --- |
| Checkout | `v7.0.1` | [actions/checkout](https://github.com/actions/checkout/releases/tag/v7.0.1) |
| Upload artifacts | `v7.0.2` | [actions/upload-artifact](https://github.com/actions/upload-artifact/releases/tag/v7.0.2) |
| Download artifacts | `v8.0.2` | [actions/download-artifact](https://github.com/actions/download-artifact/releases/tag/v8.0.2) |

Commitizen is initially pinned to [4.20.1](https://github.com/commitizen-tools/commitizen/releases/tag/v4.20.1). Dependabot also reviews the Docker base image. The FreeCAD build runs in the Docker environment defined by `Dockerfile`, independently of the JavaScript runtime used by GitHub Actions.

## Instructions for future changes

See [AGENTS.md](AGENTS.md) for the model, workflow, versioning, and release conventions that should be retained when creating or modifying a model repository.
