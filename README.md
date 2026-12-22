# Discord Notify

Forward Alliance Auth notifications to users on Discord

[![release](https://img.shields.io/pypi/v/aa-discordnotify?label=release)](https://pypi.org/project/aa-discordnotify/)
[![python](https://img.shields.io/pypi/pyversions/aa-discordnotify)](https://pypi.org/project/aa-discordnotify/)
[![django](https://img.shields.io/pypi/djversions/aa-discordnotify?label=django)](https://pypi.org/project/aa-discordnotify/)
[![CI/CD Pipeline](https://github.com/AllianceAuth-Apps/aa-discordnotify/actions/workflows/ci-cd.yaml/badge.svg)](https://github.com/AllianceAuth-Apps/aa-discordnotify/actions/workflows/ci-cd.yaml)
[![codecov](https://codecov.io/github/AllianceAuth-Apps/aa-discordnotify/graph/badge.svg?token=Uyj2j2o0vJ)](https://codecov.io/github/AllianceAuth-Apps/aa-discordnotify)
[![license](https://img.shields.io/badge/license-MIT-green)](https://gitlab.com/ErikKalkoken/aa-discordnotify/-/blob/master/LICENSE)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](https://github.com/pre-commit/pre-commit)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![chat](https://img.shields.io/discord/790364535294132234)](https://discord.gg/zmh52wnfvM)

## Contents

- [Overview](#overview)
- [Installation](#installation)
- [Settings](#settings)
- [Change Log](CHANGELOG.md)

## Overview

This app automatically forwards Alliance Auth notifications to users on Discord.

### Features

- Auth notifications appear instantly as DM on Discord
- Notifications are colored according to their level (e.g. INFO = blue)
- Can be restricted to notifications for superusers only (e.g. to keep track of errors)

## Example

![example](https://i.imgur.com/eebZFQj.png)

## Installation

### Alliance Auth 6 integration

This prerelease was tested with `allianceauth==6.0.0a2`, Django 6.1 and Python 3.14.
Pin that AA version explicitly in your test environment and install this checkout
with `python -m pip install .`. Set `SITE_URL` to the public Auth URL for links and
local icons in Discord messages.

Use the built-in Discord service for a fresh AA6 test. **Discord Multiverse 0.0.1
blocks both fresh installs and upgrades on AA6.** Its migration `0002` depends on
`eveonline.0017` and `authentication.0020`, which AA6 removed. Sites with Multiverse
installed need an AA6-compatible Multiverse build before upgrading.
On AA5, keep `pytz` installed for Multiverse 0.0.1, including when using `--no-deps`.

### Step 1 - Check preconditions

1. Discord Notify is a plugin for Alliance Auth. If you don't have Alliance Auth running already, please install it first before proceeding. (see the official [AA installation guide](https://allianceauth.readthedocs.io/en/latest/installation/auth/allianceauth/) for details)

1. Discord Notify needs [Discord Proxy](https://gitlab.com/ErikKalkoken/discordproxy) to function. Please make sure the server is up and running on your system, before continuing.

1. Make sure at least one supported Discord service is installed and set up in Alliance Auth:
   - Alliance Auth's built-in Discord service
   - [Discord Multiverse](https://github.com/Solar-Helix-Independent-Transport/allianceauth-discord-multiverse)

   Both services can be enabled at the same time. A notification is sent once to each
   unique Discord account linked to the Auth user, even when that account occurs in
   multiple Discord Multiverse guilds.

### Step 2 - Install app

For the stable release, run this command in the virtual environment of your Alliance Auth installation:

```bash
pip install aa-discordnotify
```

### Step 3 - Configure Auth settings

Configure your Auth settings (`local.py`) as follows:

- Add `"discordnotify"` to `INSTALLED_APPS`
- For Docker installations: `DISCORDPROXY_HOST` must be set to your discord proxy container name e.g `allianceauth_discordproxy`.
- Optional: Add additional settings if you want to change any defaults. See [Settings](#settings) for the full list.

### Step 4 - Finalize App installation

Restart your supervisor services for Auth (no migration required).

### Step 5 - Send test notification

To test that your installation was successful you can create a test notification to yourself by navigating to the relative route `/discordnotify/test` in your browser. The absolute URL depends on your Auth site. Example: For an Auth site with the URL `https://auth.example.com` the test URL would be:

```text
https://auth.example.com/discordnotify/test
```

When everything was setup correctly, you will receive a test notification on Discord.

Congratulations you are now ready to use Discord Notify!

## Settings

Here is a list of available settings for this app. They can be configured by adding them to your AA settings file (`local.py`).

Note that all settings are optional and the app will use the documented default settings if they are not used.

Name | Description | Default
-- | -- | --
`DISCORDNOTIFY_ENABLED` | Set this to False to disable this app temporarily | `True`
`DISCORDPROXY_PORT` | Port used to communicate with Discord Proxy. | `50051`
`DISCORDPROXY_HOST` | Hostname used to communicate with Discord Proxy. | `localhost`
`DISCORDNOTIFY_MARK_AS_VIEWED` | When enabled will mark all notifications as viewed that have been successfully submitted to Discord | `True`
`DISCORDNOTIFY_SUPERUSER_ONLY` | When enabled only superusers will be get their notifications forwarded. | `False`
