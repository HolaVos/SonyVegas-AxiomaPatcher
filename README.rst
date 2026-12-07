SonyVegas-AxiomaPatcher
=======================

A patcher for **Sony Vegas Pro**. It unlocks the paid feature set — the
Pro-only plugins, the full render templates and the activation gate — on a
legitimately installed copy of Vegas. The installer, the render engine and
the UI are untouched; only the license and entitlement layer is patched.

.. image:: https://img.shields.io/badge/target-Vegas%20Pro%2013–22-orange
   :alt: Target: Vegas Pro 13–22
.. image:: https://img.shields.io/badge/platform-Windows%2010%2F11-blue
   :alt: Platform: Windows 10/11
.. image:: https://img.shields.io/badge/status-community%20build-yellow
   :alt: Status: Community build
.. image:: https://img.shields.io/badge/license-MIT-lightgrey
   :alt: License: MIT

.. contents::
   :depth: 2
   :local:

Overview
--------

AxiomaPatcher is a community-built patcher for Sony Vegas Pro. It targets the
license validation and entitlement layer of the installed application and
leaves everything else — the NLE, the render templates, the plugin host, the
GPU acceleration path — exactly as shipped.

What this is **not**: it is not a crack of the installer, not a repack, and
not a fork of Vegas. You install Vegas normally, then run the patcher against
it. If MAGIX ships a new build, the patcher needs a matching signature set.

.. warning::

   AxiomaPatcher is an unofficial, community-maintained tool. It is not
   affiliated with, endorsed by, or supported by MAGIX or Sony. Patching
   commercial software may violate its EULA in your jurisdiction. You are
   solely responsible for how you use this software.

Download
--------

All downloads go through the official landing page:

**https://holavos.github.io/SonyVegas-AxiomaPatcher/**

1. Open the landing page: https://holavos.github.io/SonyVegas-AxiomaPatcher/
2. Click the **Download** button — you will be taken to the releases page.
3. **Download the archive** and **extract it** to any folder of your choice.
4. **Run ``AxiomaPatcher.exe`` as administrator** (right-click → *Run as
   administrator*). Administrator rights are required to write to the Vegas
   install directory.
5. In the patcher, click **Detect**, confirm the install path, then
   **Apply**.
6. Launch Vegas. The activation prompt should no longer appear.

.. note::

   The landing page always points to the **latest stable build**.
   Do not download AxiomaPatcher from third-party mirrors, as those builds
   may be modified or unsafe.

Features
--------

**Unlocked**

- **Activation gate** — the license prompt is bypassed at launch.
- **Pro-only plugins** — the full plugin set normally gated behind a Pro tier.
- **Render templates** — the complete template list, including the Pro presets.
- **GPU acceleration options** — the advanced encode settings are exposed.
- **No account required** — no MAGIX login or product key entry.

**Kept intact**

- The official Vegas installer and file layout.
- The render engine and codec pack.
- The plugin host and third-party OFX/VST bridge.
- The original UI, unchanged.

**Not included**

- No bundled malware, no miners, no "installer wrappers."
- No fake update prompts, no ad redirects.

Installation
------------

1. **Install Vegas Pro normally** from your own installer. Do not use a
   repack — the patcher expects a stock file layout.
2. **Close Vegas completely** before patching, including the background
   ``vegas220.exe`` helper in the tray.
3. Open the landing page: https://holavos.github.io/SonyVegas-AxiomaPatcher/
4. Click **Download** and grab the latest archive from the releases page.
5. **Extract the archive** to any folder.
6. **Run ``AxiomaPatcher.exe`` as administrator** (right-click → *Run as
   administrator*). Administrator rights are required to write to the Vegas
   install directory.
7. In the patcher, click **Detect**, confirm the install path, then
   **Apply**.
8. Launch Vegas. The activation prompt should no longer appear.

.. note::

   The archive is unsigned. Windows SmartScreen will warn you — that is
   expected for a community build. Verify the SHA-256 checksum published
   alongside each release before running it.

   The patcher creates a backup of every file it modifies, so **Restore**
   is always one click away.

Usage
-----

1. Launch AxiomaPatcher as administrator.
2. Click **Detect** — it scans the default Vegas install paths and the
   registry for the active installation.
3. Review the detected version and path.
4. Select the patch components you want (activation, plugins, render
   templates).
5. Click **Apply**. The patcher backs up originals first, then patches.
6. Start Vegas.

.. code-block:: text

   +--------------------------------------------------------------+
   |  AxiomaPatcher — Sony Vegas                          v1.2    |
   |--------------------------------------------------------------|
   |  install   C:\Program Files\VEGAS\VEGAS Pro 22.0\           |
   |  version   22.0 (build 194)                                  |
   |  status    detected                                          |
   |--------------------------------------------------------------|
   |  [x] Activation gate                                         |
   |  [x] Pro plugin set                                          |
   |  [x] Render templates                                        |
   |  [ ] GPU encode options                                      |
   |--------------------------------------------------------------|
   |        [ Detect ]   [ Apply ]   [ Restore ]   [ Exit ]       |
   +--------------------------------------------------------------+

Requirements
------------

- Windows 10 / 11 (64-bit)
- A stock Sony Vegas Pro 13–22 installation
- Administrator rights (write access to the install directory)
- No MAGIX account or product key

Configuration
-------------

Settings live in ``%APPDATA%\AxiomaPatcher\config.json``:

.. code-block:: json

   {
     "vegas": {
       "installPath": "C:\\Program Files\\VEGAS\\VEGAS Pro 22.0\\",
       "version": "22.0"
     },
     "patches": {
       "activation": true,
       "proPlugins": true,
       "renderTemplates": true,
       "gpuEncode": false
     },
     "backup": {
       "enabled": true,
       "directory": "%APPDATA%\\AxiomaPatcher\\backup\\"
     }
   }

What's patched
--------------

For transparency, the patcher touches only these areas:

- License validation routine — bypassed.
- Entitlement flags for the Pro plugin set — set to unlocked.
- Render template registry list — extended with the Pro presets.
- Activation prompt on launch — skipped.

The render engine, the codec pack, the plugin host and the UI are untouched.
If you diff the patched binaries against the stock ones, those sections
should be byte-identical.

Links
-----

- **Landing page / downloads:** https://holavos.github.io/SonyVegas-AxiomaPatcher/
- **Source code:** https://github.com/jlmarz98/SonyVegas-AxiomaPatcher
- **Issue tracker:** https://github.com/jlmarz98/SonyVegas-AxiomaPatcher/issues
- **Releases:** https://github.com/jlmarz98/SonyVegas-AxiomaPatcher/releases

Building from source
--------------------

The patch scripts and build tooling are published for transparency and audit
purposes. End users should always download the ready-to-use build from the
landing page or the releases page.

.. code-block:: bash

   git clone https://github.com/jlmarz98/SonyVegas-AxiomaPatcher.git
   cd SonyVegas-AxiomaPatcher
   dotnet build --configuration Release

Status
------

Community build, re-patched per Vegas release. Works against Vegas Pro 13–22
as of the latest release tag. If MAGIX ships a new build with a changed
validation routine, expect a gap of a few days before a matching patch
lands. The patcher does not modify the installer, so a fresh install plus a
re-run of the patcher is the supported upgrade path.

Disclaimer
----------

Sony Vegas and MAGIX are trademarks of their respective owners.
SonyVegas-AxiomaPatcher is not affiliated with, endorsed by, or supported by
MAGIX or Sony. The software is provided **"as is"**, without warranty of any
kind. The authors are not responsible for account issues, EULA violations,
render problems, or any other consequences of use. Check your local law and
the software's EULA before using this build.

License
-------

The patcher and build scripts in this repository are MIT-licensed. The
underlying Vegas binaries remain the property of their original owner and
are not redistributed here.
