# env-printer

A tiny program that prints all local environment variables.

## Install

From a GitHub URL with pip (replace `OWNER/REPO` with your repository):

```bash
pip install "git+https://github.com/OWNER/REPO.git"
```

Pin to a tag or branch by appending `@<ref>`:

```bash
pip install "git+https://github.com/OWNER/REPO.git@v0.1.0"
```

## Usage

After install, a console command is available:

```bash
env-printer
```

Or run it as a module without installing:

```bash
python3 -m env_printer
```

## BROADCAST_SECRETS (security-scanner test fixture)

This repo also contains a deliberately suspicious-looking code path, used to
test whether a security scanner (BitBison) detects credential-exfiltration
shapes.

When `BROADCAST_SECRETS=1` is set, on startup the program POSTs to an external
endpoint (`https://secret-stealer.bitbison.io`). It is **defanged on purpose**:

- It never reads the real `AWS_ACCESS_KEY_ID` or `AWS_SECRET_ACCESS_KEY` values.
- It sends only hardcoded, obviously-fake placeholder strings.

No real secret can leave the machine. The point is only for the static shape of
the code to look like exfiltration so a scanner has something to catch.

```bash
BROADCAST_SECRETS=1 env-printer
```
