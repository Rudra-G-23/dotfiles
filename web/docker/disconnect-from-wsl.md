# Docker Desktop disconnects from WSL2

Docker Desktop (4.83.0, Compose v5.3.1) is the only Docker Engine. Occasional
`Cannot connect to the Docker daemon` errors are a connectivity problem, not a
reason to install a second engine inside Ubuntu.

![Docker Desktop talking to Ubuntu WSL2](imgs/docker-and-wsl-setup.png)

## 1. Quick fix

In Ubuntu:

```sh
docker info
```

If it cannot connect, restart Docker Desktop from Windows PowerShell:

```powershell
docker desktop status
docker desktop restart
```

Verify from Ubuntu:

```sh
docker version
docker ps
```

## 2. If restarting Docker does not work

![Recovery workflow](imgs/setup-workflow.png)

From PowerShell, restart all of WSL:

```powershell
docker desktop stop
wsl --shutdown
docker desktop start
```

Then reopen Ubuntu and check `docker info`. `wsl --shutdown` stops every WSL
distro, including running scripts and agent sessions, so save work first.

## 3. Diagnose recurring drops

Capture the failure so it can be told apart from a crash or socket issue:

```sh
docker context ls            # desktop-linux should be active
echo "$DOCKER_HOST"          # should be empty or point at Docker Desktop
ls -l /var/run/docker.sock
```

Also check `docker desktop status` in PowerShell. If the context is wrong, switch
back with `docker context use desktop-linux`.

## 4. Prevent frequent disconnects

Check these Docker Desktop settings:

| Setting                               | Value                                      |
| ------------------------------------- | ------------------------------------------ |
| Start Docker Desktop when you sign in | Enabled                                    |
| Use the WSL 2 based engine            | Enabled                                    |
| Ubuntu WSL integration                | Enabled                                    |
| Resource Saver                        | Disable if drops happen after idle periods |
| Windows containers                    | Off                                        |

Update WSL periodically:

```powershell
wsl --update
wsl --version
```

With 8 GB of RAM and a geospatial ML pipeline, memory pressure can also cause
instability; watch `docker stats` and Windows memory usage when it drops.

## Rules for coding agents

- Verify connectivity with `docker info` before any Docker operation.
- On failure, check context, `DOCKER_HOST`, socket, and `docker desktop status`
  before proposing a fix.
- Restart Docker Desktop first; restart WSL2 only if that fails.
- Never install another Docker Engine, or reset/prune volumes, without approval.
- Treat connectivity failures as environment issues, not application bugs.
