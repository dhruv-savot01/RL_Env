# The verifier: a pristine copy of uvicorn at the base commit, the same locked
# dependencies as the agent, an HTTP/2 client for the hidden tests, and the
# hidden tests. Never visible to the agent.

# python:3.12-slim-bookworm (Python 3.12.16)
FROM docker.io/library/python@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64

ENV UVICORN_REPO=https://github.com/Kludex/uvicorn \
    UVICORN_COMMIT=e6a0beeff64f1ebb94f68d98069b1e8d37045827 \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON=/usr/local/bin/python3.12 \
    UV_PYTHON_DOWNLOADS=never \
    UV_LINK_MODE=copy \
    UV_NO_CACHE=1

RUN apt-get update -qq \
    && apt-get install -y -qq --no-install-recommends git ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir --root-user-action=ignore uv==0.13.5

WORKDIR /opt/base/uvicorn

RUN git init -q . \
    && git fetch -q --depth 1 "$UVICORN_REPO" "$UVICORN_COMMIT" \
    && git checkout -q FETCH_HEAD \
    && test "$(git rev-parse HEAD)" = "$UVICORN_COMMIT" \
    && rm -rf .git \
    && git init -q -b main . \
    && git config --system user.name uvicorn \
    && git config --system user.email uvicorn@example.invalid \
    && git config --system safe.directory '*' \
    && git add -A \
    && git commit -q -m "uvicorn at $UVICORN_COMMIT"

RUN uv sync --frozen \
    && uv pip install --python /opt/venv/bin/python h2==4.4.1 hpack==4.2.0 hyperframe==6.1.0

ENV PATH=/opt/venv/bin:/usr/local/bin:/usr/bin:/bin

COPY . /tests/
RUN chmod +x /tests/test.sh

WORKDIR /
