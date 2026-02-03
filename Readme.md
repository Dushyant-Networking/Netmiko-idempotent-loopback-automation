# Netmiko Idempotent Loopback Automation

This project demonstrates idempotent network automation using Netmiko.

## Features
- Multi-device automation using YAML inventory
- Idempotent loopback configuration
- DRY-RUN and CONFIG modes
- Safe pre-check using show commands
- Per-device execution logs
- Clean connect / disconnect handling

## Use Case
Designed for real-world NOC / network automation scenarios where:
- Existing configuration must not be duplicated
- Changes must be validated before pushing
- Automation must be repeatable and safe

## Technologies
- Python
- Netmiko
- YAML
