# OSSim Architecture

## Components

- **Kernel**: process model, scheduler queue, and memory accounting.
- **Shell**: command dispatcher for system interaction.
- **File System**: in-memory hierarchical directory and file store.
- **I/O Layer**: keyboard and display abstractions.
- **Package Manager**: installed package registry.
- **Networking**: simulated network status provider.
- **Debug Logger**: in-memory log buffer for debug console output.
- **UI**: text prompt rendering.

## Boot Flow

1. `main.cpp` initializes subsystem objects.
2. Kernel starts with an `init` process.
3. Shell enters REPL loop and executes commands.

## Security Considerations

- Memory operations are bounds checked in the memory manager.
- No direct pointer manipulation is exposed to shell commands.
- File paths are normalized (`.`, `..`) before lookup to avoid traversal ambiguity.
