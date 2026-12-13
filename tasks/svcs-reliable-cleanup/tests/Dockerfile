# The verifier: a pristine copy of svcs at the base commit, the same locked
# dependencies as the agent, and the hidden tests. Never visible to the agent.

# python:3.13-bookworm (Python 3.13.18)
FROM docker.io/library/python@sha256:24350ce1cdf71fde4eb3d42047cb2e822b461d9ec32308138e0fec7d450c4135

ENV SVCS_REPO=https://github.com/hynek/svcs \
    SVCS_COMMIT=39bafc76243668cbcc1e484ab06ab067268cdefb \
    SETUPTOOLS_SCM_PRETEND_VERSION=26.3.0.dev0 \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON=/usr/local/bin/python3.13 \
    UV_PYTHON_DOWNLOADS=never \
    UV_LINK_MODE=copy \
    UV_NO_CACHE=1

RUN pip install --no-cache-dir --root-user-action=ignore uv==0.11.32

WORKDIR /opt/base/svcs

# Fetch exactly the base commit, then drop the upstream history and remote.
RUN git init -q . \
    && git fetch -q --depth 1 "$SVCS_REPO" "$SVCS_COMMIT" \
    && git checkout -q FETCH_HEAD \
    && test "$(git rev-parse HEAD)" = "$SVCS_COMMIT" \
    && rm -rf .git \
    && git init -q -b main . \
    && git config --system user.name svcs \
    && git config --system user.email svcs@example.invalid \
    && git config --system safe.directory '*' \
    && git add -A \
    && git commit -q -m "svcs at $SVCS_COMMIT"

# Versions and hashes come from the project's own uv.lock.
RUN uv sync --frozen --group dev

ENV PATH=/opt/venv/bin:/usr/local/bin:/usr/bin:/bin

COPY . /tests/
RUN chmod +x /tests/test.sh

WORKDIR /
