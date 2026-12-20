# How to make a release

A push to `main` starts the [Release workflow](../.github/workflows/release.yml).
GitHub Actions builds and publishes the packages, then creates the tag
and GitHub release. Prepare the release on `develop`.

## Before merging into main

1. Set the version in `pyproject.toml`, for example `2.34.0`, `2.34.0b1`
   or `2.34.0rc1`. Check the value with `python version.py`.
2. Review the entry in `doc/changelog.rst` and set the release date.
   If there is no entry yet, write one or run `python doc/update_changelog.py`
   in a development environment with the Git history and tags available.
   The script drafts an entry from commit titles. Edit it for users.
3. If Minuit2 changed, check `root_version` in `doc/conf.py` against
   `git -C extern/Minuit2 describe --tags`.
4. Check CI on `develop` and merge `develop` into `main` when ready to publish.

## Follow the release

- Watch [Release](https://github.com/scikit-hep/iminuit/actions/workflows/release.yml).
  On `main`, CI checks the changelog, Git tags and PyPI for version conflicts.
  After the wheel and source builds pass, CI uploads to PyPI using trusted
  publishing with attestations. It then creates the `v<version>` tag and
  [GitHub release](https://github.com/scikit-hep/iminuit/releases).
- Check the files on [PyPI](https://pypi.org/project/iminuit/) and the
  separate [Docs deployment](https://github.com/scikit-hep/iminuit/actions/workflows/docs.yml).
- Follow the automatic update on the
  [conda-forge feedstock](https://github.com/conda-forge/iminuit-feedstock).

If a job fails, check what was published before retrying. For example, if
only the GitHub release failed, rerun the failed job. PyPI does not allow
replacing uploaded files.
