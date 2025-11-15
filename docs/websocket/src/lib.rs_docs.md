# lib.rs - Source Code Documentation

## File Metadata

**File Path:** `./websocket/src/lib.rs`
**File Name:** lib.rs
**File Size:** 465 bytes
**Lines of Code:** 19
**Language:** Rust
**Extension:** .rs
**SHA256:** `04bd7f2427991223a71aa0ac5b38bee22937e9da1889af9ad4c09fa9e821be68`

## Complete Source Code

```rust
use std::sync::{Arc, Mutex};
use std::collections::HashMap;
use tokio::sync::oneshot;

#[derive(serde::Deserialize)]
#[serde(untagged)]
pub enum WebSocketMessage {
    Subscribe { data: BodyData },
}

#[derive(serde::Deserialize)]
pub struct BodyData {
    pub replay_time: String,
    pub instrument: String,
    pub exchange: String,
}

pub type CancellationSender = oneshot::Sender<()>;
pub type SubscriptionMap = Arc<Mutex<HashMap<String, CancellationSender>>>;
```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This is the library root file for the Rust crate.

## Code Analysis

### Imports and Dependencies

This file imports:
- `std::sync::{Arc, Mutex}`
- `tokio::sync::oneshot`
- `std::collections::HashMap`

### Functions and Methods

No function definitions detected.

### Types and Interfaces

Types defined:
- `CancellationSender`
- `SubscriptionMap`
- `WebSocketMessage`
- `BodyData`

## Detailed Walkthrough

This file contains 19 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code handles WebSocket connections, which are performance-critical for real-time data streaming.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./websocket/src/`

## Testing

To test changes to this file:
1. Make modifications
2. Run the development server
3. Verify functionality in the UI or through automated tests

## How to Run

This file is part of the application and runs as part of the build/runtime process:

```bash
# For Next.js frontend
cd nextjs
pnpm dev

# For Rust websocket
cd websocket
cargo run
```
