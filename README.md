# Ori Agent

Ori is a local-first AI engineering assistant built to help with CAD workflows, 3D printing, and future hardware integrations. It is designed as an agent, not a chatbot: Ori can understand requests, create plans, select tools, apply safety checks, and execute actions with the user always in control.

## What Ori is

Ori is intended to become a modular engineering assistant for:

- Autodesk Fusion 360 workflows
- Parametric CAD and geometry reasoning
- 3D printer control and status monitoring
- Raspberry Pi Pico WH device communication
- Voice interaction through swappable local speech components
- A desktop experience with status, connected devices, and skill visibility

This first version establishes the architecture and integration points for future implementation.

## Architecture

- `core/`: agent loop, planning, memory, tool registry, and safety guardian
- `skills/`: domain-specific capabilities for CAD, printing, and hardware
- `voice/`: wake word, speech-to-text, and text-to-speech adapters
- `ui/`: desktop application shell
- `database/`: persistent memory storage layer
- `tests/`: verification for the foundation

The system follows this flow:

1. User request
2. Intent understanding
3. Plan creation
4. Tool selection
5. Safety check
6. Execution
7. Result delivery

## Design Principles

- Local-first by default
- Human approval before risky actions
- Skills are modular and replaceable
- Tool interfaces are explicit and auditable
- Memory is selective, not automatic everywhere
- Future integrations should not require redesigning the core

## Installation

```bash
pip install -r requirements.txt
python main.py
```

## Current Status

This repository currently provides:

- a clean repository structure
- agent and planning scaffolding
- memory and guardian frameworks
- CAD, printer, hardware, and voice placeholders
- a minimal desktop UI shell
- a basic test foundation

## Future Roadmap

- real Fusion 360 API integration
- richer geometry reasoning
- OctoPrint and Klipper adapters
- direct printer and Pico device communication
- voice pipeline integration with openWakeWord, Faster-Whisper, and Piper
- richer desktop UI and Ori companion icon
- conversational task history and project memory

## Contribution Guidelines

- Keep modules small and focused.
- Prefer explicit interfaces over hidden behavior.
- Avoid auto-saving sensitive or noisy data.
- Require approval for physical or destructive actions.
- Add tests for new behaviors and tool contracts.
- Preserve compatibility with the existing folder structure where possible.

## License

Add a license before public distribution.