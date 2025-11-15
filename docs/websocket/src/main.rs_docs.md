# main.rs - Source Code Documentation

## File Metadata

**File Path:** `./websocket/src/main.rs`
**File Name:** main.rs
**File Size:** 1,155 bytes
**Lines of Code:** 44
**Language:** Rust
**Extension:** .rs
**SHA256:** `d024451ecfed1184a92ff0b2170086790d4717dab4b39bd1bc96712aa006e628`

## Complete Source Code

```rust
use aws_lambda_events::event::apigw::{ApiGatewayProxyResponse, ApiGatewayWebsocketProxyRequest};
use lambda_runtime::{service_fn, Error, LambdaEvent};

mod handle_default;
mod utils;

async fn function_handler(
    event: LambdaEvent<ApiGatewayWebsocketProxyRequest>,
) -> Result<ApiGatewayProxyResponse, Error> {
    let (event, _context) = event.into_parts();
    let route_key = event
        .request_context
        .route_key
        .as_deref()
        .unwrap_or_default();
    let connection_id = event
        .request_context
        .connection_id
        .as_deref()
        .unwrap_or_default()
        .to_string();

    match route_key {
        "$connect" => {
            println!("Connecting: {}", connection_id);
            Ok(utils::create_response())
        }
        "$disconnect" => {
            println!("Disconnect hit");
            Ok(utils::create_response())
        }
        _ => handle_default::handle_default(event).await,
    }
}

#[tokio::main]
async fn main() -> Result<(), Error> {
    lambda_runtime::run(service_fn(
        |event| async move { function_handler(event).await },
    ))
    .await?;

    Ok(())
}

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This is the main entry point for the Rust application.

## Code Analysis

### Imports and Dependencies

This file imports:
- `aws_lambda_events::event::apigw::{ApiGatewayProxyResponse, ApiGatewayWebsocketProxyRequest}`
- `lambda_runtime::{service_fn, Error, LambdaEvent}`

### Functions and Methods

Functions defined:
- `function_handler()`
- `main()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 45 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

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
