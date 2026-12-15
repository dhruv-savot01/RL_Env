# Sourced by the other scripts. Defines `engine`, the container CLI to use.
#
# Docker works out of the box. If it isn't available, podman is used. Set
# PODMAN_STORAGE to a directory on a local disk if your home directory is on a
# network file system that doesn't support extended attributes (Lustre, NFS).

engine() {
    if command -v docker >/dev/null; then
        docker "$@"
    elif [ -n "${PODMAN_STORAGE:-}" ]; then
        podman --root "$PODMAN_STORAGE/root" --runroot "$PODMAN_STORAGE/run" \
            --storage-opt ignore_chown_errors=true "$@"
    else
        podman "$@"
    fi
}

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
