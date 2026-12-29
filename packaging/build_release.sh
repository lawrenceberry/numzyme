#!/usr/bin/env bash
# Build and check the distributions of a release.
#
# python-semantic-release runs this (`build_command` in pyproject.toml) after
# it writes the new version and before it commits. Needs `uv`, Docker and the
# image numzyme-manylinux:latest (see packaging/Dockerfile.manylinux).

set -euo pipefail

# uv.lock records the project's own version. Refresh that entry and stage it
# for the release commit.
uv lock --upgrade-package numzyme
git add uv.lock

rm -rf dist

# Compiles the Enzyme plugin against the image's LLVM 15, vendors it with the
# LLVM tools, and runs auditwheel repair.
CIBW_MANYLINUX_X86_64_IMAGE=numzyme-manylinux:latest \
    uvx cibuildwheel==4.1.1 --platform linux --output-dir dist

# The hatch hook runs for wheels only, so the sdist carries no binaries.
uv build --sdist

uvx twine check --strict dist/*.whl dist/*.tar.gz

# On this machine's glibc, then on glibc 2.34.
bash packaging/check_wheel.sh dist/*.whl
docker run --rm \
    -v "$PWD:/src:ro" -v "$(command -v uv):/usr/local/bin/uv:ro" \
    -w /src almalinux:9 \
    bash packaging/check_wheel.sh dist/*.whl
