# utils.rs - Source Code Documentation

## File Metadata

**File Path:** `./websocket/src/utils.rs`
**File Name:** utils.rs
**File Size:** 2,094 bytes
**Lines of Code:** 71
**Language:** Rust
**Extension:** .rs
**SHA256:** `61e1ec7fca4146e58afe62dcff4a1ad0afe0f5a0db1dcc41862adce5801b177f`

## Complete Source Code

```rust
use aws_lambda_events::event::apigw::ApiGatewayProxyResponse;
use aws_sdk_apigatewaymanagement::{
    config::{self, Region},
    Client,
};
use databento::{
    dbn::{decode::AsyncDbnDecoder, SType, Schema},
    historical::timeseries::GetRangeParams,
    HistoricalClient,
};
use http::HeaderMap;
use lambda_runtime::Error;
use time::OffsetDateTime;
use tokio::io::AsyncReadExt;

pub fn create_response() -> ApiGatewayProxyResponse {
    ApiGatewayProxyResponse {
        status_code: 200,
        headers: HeaderMap::new(),
        body: None,
        is_base64_encoded: false,
        multi_value_headers: HeaderMap::new(),
    }
}

pub async fn create_apigateway_client(domain_name: &str, stage: &str) -> Result<Client, Error> {
    let endpoint_url = format!("https://{}/{}", domain_name, stage);
    let shared_config = aws_config::from_env()
        .region(Region::new("us-east-1"))
        .load()
        .await;
    let api_management_config = config::Builder::from(&shared_config)
        .endpoint_url(endpoint_url)
        .build();
    Ok(Client::from_conf(api_management_config))
}

pub fn parse_replay_time(replay_time: &str) -> Result<OffsetDateTime, Error> {
    OffsetDateTime::parse(replay_time, &time::format_description::well_known::Rfc3339)
        .map_err(Error::from)
}

pub async fn get_mbp_decoder(
    replay_start: time::OffsetDateTime,
    replay_end: time::OffsetDateTime,
    instrument: &str,
    dataset: &str,
) -> Result<AsyncDbnDecoder<impl AsyncReadExt>,
    Error,
> {
    let mut client = HistoricalClient::builder().key_from_env()?.build()?;

    let mbp_decoder = client
        .timeseries()
        .get_range(
            &GetRangeParams::builder()
                .dataset(dataset)
                .date_time_range((replay_start, replay_end))
                .symbols(instrument)
                .schema(Schema::Mbp10)
                .stype_in(SType::Continuous)
                .build(),
        )
        .await
        .map_err(|e| {
            println!("Failed to get MBP data: {:?}", e);
            e
        })?;

    Ok(mbp_decoder)
}

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file provides utility functions used throughout the application.

## Code Analysis

### Imports and Dependencies

This file imports:
- `aws_lambda_events::event::apigw::ApiGatewayProxyResponse`
- `http::HeaderMap`
- `aws_sdk_apigatewaymanagement::{
    config::{self, Region},
    Client,
}`
- `time::OffsetDateTime`
- `lambda_runtime::Error`
- `databento::{
    dbn::{decode::AsyncDbnDecoder, SType, Schema},
    historical::timeseries::GetRangeParams,
    HistoricalClient,
}`
- `tokio::io::AsyncReadExt`

### Functions and Methods

Functions defined:
- `parse_replay_time()`
- `create_apigateway_client()`
- `create_response()`
- `get_mbp_decoder()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 72 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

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
