# OrganicOS Project Overview

OrganicOS is a complete Linux distribution and operating-system project. It
is not a plugin, browser extension, desktop theme, or chatbot placed beside a
normal computer. The goal is an integrated environment in which the Linux
system, desktop, assistant services, connected devices, remote displays, and
recovery workflows are designed to operate together.

## Why OrganicOS exists

Most software projects separate the operating system, the user interface, the
assistant, device control, documentation, and recovery into unrelated tools.
OrganicOS explores a different model: intelligence and interaction should be
part of the operating environment itself.

That means the system should be able to:

- present one coherent desktop and service model;
- make local AI, voice, automation, and tools available as system capabilities;
- extend the desktop across remote displays and connected devices;
- treat Android, streaming, input, and capture as operating-system concerns;
- preserve an explicit security boundary around pairing, control, and private
  runtime state;
- be documented, reproducible, installable, recoverable, and upgradeable as a
  real Linux distribution.

## What is being built

OrganicOS is being assembled from a running Linux environment and related
source projects. The public GitHub repository is the coordination and release
home while those components are consolidated.

The system includes a Linux and KDE/Plasma base, the Organic Glass application
shim, Nebula and OpenClaw assistant services, local voice and automation,
GPU capture and streaming infrastructure, custom Moonlight Nebula and Apollo
Nebula components, Android and device-control paths, Input Nebula, a Windows
extended-monitor endpoint, a working OrganicOS WSL2 environment, packaging,
installation, update, and recovery work.

## Why the project is significant

OrganicOS is significant because it treats the computer as a connected system
rather than a collection of isolated applications. The desktop is connected
to the assistant. The assistant is connected to local services and tools.
Remote display and input are connected to the same operating model. Phones and
other devices can become controlled extensions of the system without making
private ADB or control sockets public.

The system is intentionally cross-host: the headless Linux machine is the
native OrganicOS host, Windows is a display and integration endpoint through a
custom Moonlight Nebula client and extended monitor, and WSL2 provides a
working bridge/runtime environment on Windows.

This is an engineering project, not a claim that speculative hardware already
exists. Earlier research explored AI-assisted firmware, broker-kernel ideas,
multi-state processing, and human-device integration. OrganicOS carries those
ideas forward through working Linux desktop, service, device, and release
infrastructure while clearly separating verified capabilities from future
research.

## Current state

OrganicOS is under active Linux development. The system is running and the
components are being consolidated, but the public repository is not yet a
finished installable image. A public distribution release requires a
reproducible build, supported hardware definition, installer, package set,
upgrade and rollback path, recovery documentation, security review,
checksums, and release notes.

## Public links

- Website: https://organic-os.org/
- Repository: https://github.com/zain1806481/OrganicOS
- Architecture: `docs/SYSTEM_ARCHITECTURE.md`
- How it works: `docs/HOW_ORGANICOS_WORKS.md`
- Input Nebula integration: `docs/INPUT_NEBULA_INTEGRATION.md`
