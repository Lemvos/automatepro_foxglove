# AutomatePro Foxglove

[![CI](https://img.shields.io/github/actions/workflow/status/Lemvos/automatepro_foxglove/ci.yaml?branch=master)](https://github.com/Lemvos/automatepro_foxglove/actions)

Foxglove extensions and layouts for the AutomatePro robot computer.

## Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [Security](#security)
- [License](#license)

## Overview

| Item | What it does | Where |
| --- | --- | --- |
| AutomatePro Configurator | A panel to set up and check a robot: system load, node parameters and YAML files, GNSS, cameras, IMU, the IO controller and diagnostics | [`extension/automatepro-configurator`](extension/automatepro-configurator) (first release coming) |
| AutomatePro IO Control Panel | A panel to monitor the AutomatePro IO controller and drive its outputs | [`extension/automatepro-io-control-panel`](extension/automatepro-io-control-panel) |
| IO control layout | The IO Control Panel with a 3D view, camera, plots and the ROS log | [`layout/automatepro_io_control_panel.json`](layout/automatepro_io_control_panel.json) |

## Prerequisites

- The [Foxglove](https://foxglove.dev/download) desktop or web app.
- The robot's `foxglove_bridge`, reachable from this computer.
- For the Configurator's features that write files or devices on the robot: the AutomatePro configurator server, `ros-humble-automatepro-configurator-server`, from the AutomatePro APT source, for AutomatePro customers.
  Without it the Configurator still shows the robot and tunes its running nodes through `foxglove_bridge`.

## Installation

### Extension

1. Download the `.foxe` file from its folder.
2. Drag it onto a Foxglove window, or open **Settings > Extensions** and install the local file.

### Layout

1. Download the `.json` file from [`layout`](layout).
2. In Foxglove, open **Layouts > Import from file** and choose it.

## Usage

In Foxglove, open **Open connection > Foxglove WebSocket** and enter `ws://ROBOT_IP:8765` with the robot's address.

## Documentation

- [AutomatePro documentation](https://docs.lemvos.com/automatepro/quick-start-guide)
- Each extension's own guide shows in Foxglove under **Settings > Extensions**, on the extension's page.
- [Changelog](CHANGELOG.md): the extensions and layouts each release holds.
- [Contributing](CONTRIBUTING.md): how to report a problem, which pull requests are accepted, and the checks every change has to pass.

## Contributing

Lemvos Robotics maintains these extensions and layouts: report a bug or ask for a feature in an [issue](https://github.com/Lemvos/automatepro_foxglove/issues).
Pull requests that add or improve a layout are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

Report a suspected vulnerability privately, as [SECURITY.md](SECURITY.md) describes.

## License

The files of this repository, such as this README and the layouts, are under the [Apache License 2.0](LICENSE).
Each extension's `.foxe` file carries its own license, shown in Foxglove under **Settings > Extensions**, on the extension's page.
Copyright (c) Lemvos GmbH.
