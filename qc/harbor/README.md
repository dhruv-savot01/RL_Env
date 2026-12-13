# Runs with Harbor

Both packages were run end to end with Harbor 0.28.0 on 2026-12-13, once with the reference solution (`oracle`) and once without any change (`nop`).

| task | agent | reward | score |
|---|---|---|---|
| svcs-concurrent-aget | oracle | 1 | 1.0 |
| svcs-concurrent-aget | nop | 0 | 0.0 |
| svcs-reliable-cleanup | oracle | 1 | 1.0 |
| svcs-reliable-cleanup | nop | 0 | 0.0 |

The `*.reward.json` files are the rewards written by the verifier.

With Docker, no preparation is necessary:

```bash
harbor run -p tasks/svcs-concurrent-aget -a oracle
```

## What was different on the development machine

It only has rootless podman with a single user id. Harbor enforces network policies with a helper container, and that container can't start there. For these four runs, the three network settings (`network_mode` of agent and verifier, `allowed_hosts`) were therefore removed from a temporary copy of `task.toml`, and a wrapper around podman started the verifier with `network_mode: none` instead. Everything else in the packages was unchanged.

So these runs prove that Harbor can build, solve, transfer, and grade both tasks. They don't prove that Harbor enforces the network policies, which is Harbor's own feature.
