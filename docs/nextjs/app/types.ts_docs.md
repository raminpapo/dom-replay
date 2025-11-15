# types.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/types.ts`
**File Name:** types.ts
**File Size:** 2,091 bytes
**Lines of Code:** 115
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `30888277442cb02140cddbd4763e8f9c1f77d34b9ccf98eb67c29099c192d906`

## Complete Source Code

```typescript
interface Header {
  length: number
  rtype: number
  publisher_id: number
  instrument_id: number
  ts_event: number
}

export interface Level {
  bid_px: number
  ask_px: number
  bid_sz: number
  ask_sz: number
  bid_ct: number
  ask_ct: number
}

export interface MBP10 {
  hd: Header
  price: number
  size: number
  action: number
  side: number
  flags: number
  depth: number
  ts_recv: number
  ts_in_delta: number
  sequence: number
  levels: Level[]
  initial?: boolean
  dataset_time: string
}

export interface MBO {
  hd: Header
  order_id: number
  price: number
  size: number
  flags: number
  channel_id: number
  action: number
  side: number
  ts_recv: number
  ts_in_delta: number
  sequence: number
}

export interface InstrumentFile {
  depth: string
  trades: string
  increment: number
  ohlc: string
}
export interface BidsOffersTime {
  offers: Record<string, number>
  bids: Record<string, number>
  ts_event?: Date
}

export type ReducerAction =
  | {
      type: "UPDATE_DEPTH"
      payload: {
        MBP10: MBP10
      }
    }
  | {
      type: "UPDATE_INITIAL"
      payload: MBP10
    }
  | { type: "BID_LIMIT"; payload: number }
  | { type: "SELL_LIMIT"; payload: number }
  | { type: "SCROLL_DOWN"; payload: number }
  | { type: "SCROLL_UP"; payload: number }

export interface NowAggRecords {
  now: Record<string, number>
  agg: Record<string, number>
}

export interface State {
  PNL: number
  trade: {
    price: number | null
    side: number
  }
  prices: string[]
  bids: Record<string, number>
  offers: Record<string, number>
  lowest: string
  highest: string
  marketBuys: Record<string, number>
  marketSells: Record<string, number>
  bidLimitOrder: number | null
  offerLimitOrder: number | null
  instrument: string
  increment: number
  loading: boolean
  minPrice: number
}

export interface BidOffer {
  price: number
  size: number
}
export interface ProfitProps {
  bids: Record<string, number>
  offers: Record<string, number>
  trades: {
    price: number | null
    side: number
  }
  increment: number | null
  minPrice: number
}

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file contains TypeScript type definitions and interfaces.

## Code Analysis

### Imports and Dependencies

No external imports detected.

### Functions and Methods

No function definitions detected.

### Types and Interfaces

Types defined:
- `MBP10`
- `ReducerAction`
- `MBO`
- `BidOffer`
- `BidsOffersTime`
- `InstrumentFile`
- `ProfitProps`
- `NowAggRecords`
- `Header`
- `Level`
- `State`

## Detailed Walkthrough

This file contains 116 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code uses reducer patterns for state management, providing predictable and efficient state updates.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/`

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
