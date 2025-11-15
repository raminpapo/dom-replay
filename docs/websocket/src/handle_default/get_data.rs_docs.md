# get_data.rs - Source Code Documentation

## File Metadata

**File Path:** `./websocket/src/handle_default/get_data.rs`
**File Name:** get_data.rs
**File Size:** 1,597 bytes
**Lines of Code:** 51
**Language:** Rust
**Extension:** .rs
**SHA256:** `607e607ac832bec4dbcb041274ede5b8d3934d180a9f78556f413defef0128ef`

## Complete Source Code

```rust
use crate::utils;
use databento::dbn::Mbp10Msg;
use lambda_runtime::Error;
use tokio::{sync::mpsc::Sender, time::Instant};

pub async fn get_data(
    replay_start: time::OffsetDateTime,
    replay_end: time::OffsetDateTime,
    instrument: &str,
    dataset: &str,
    message_tx: Sender<(u64, String)>,
    initial: bool,
) -> Result<(), Error> {
    
    let start_time = Instant::now();
    let mut mbp_decoder = match utils::get_mbp_decoder(replay_start, replay_end, instrument, dataset).await {
        Ok(decoder) => decoder,
        Err(e) => {
            println!("Failed to create MBP decoder: {:?}", e);
            return Err(Error::from(e));
        }
    };
    let mut first_mbp = true;
    loop {
        match mbp_decoder.decode_record::<Mbp10Msg>().await {
            Ok(Some(mbp)) => {
                let mut mbp_json = serde_json::to_value(mbp)?;

                if initial && first_mbp {
                    mbp_json["initial"] = serde_json::Value::Bool(true);
                    first_mbp = false;
                }

                message_tx
                    .send((mbp.hd.ts_event, serde_json::to_string(&mbp_json)?))
                    .await?;
            }
            Ok(None) => {
                println!("None, Break");
                break;
            } // No more messages
            Err(e) => {
                println!("Error decoding record: {:?}", e);
                break;
            }
        }
    }
    let elapsed_time = start_time.elapsed(); // Calculate elapsed time
    println!("MBP decoder run time: {:?}", elapsed_time);
    Ok(())
}

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file contributes to the overall functionality of the DOM Replay project.

## Code Analysis

### Imports and Dependencies

This file imports:
- `lambda_runtime::Error`
- `databento::dbn::Mbp10Msg`
- `crate::utils`
- `tokio::{sync::mpsc::Sender, time::Instant}`

### Functions and Methods

Functions defined:
- `get_data()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 52 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

Standard performance characteristics for this type of module.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./websocket/src/handle_default/`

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
