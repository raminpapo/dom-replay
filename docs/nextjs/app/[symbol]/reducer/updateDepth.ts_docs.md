# updateDepth.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/reducer/updateDepth.ts`
**File Name:** updateDepth.ts
**File Size:** 1,931 bytes
**Lines of Code:** 78
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `c81b5acb0fe4c5a7794f0e4955b2968c0f1e2cda91cf8a46b86c1677d0992330`

## Complete Source Code

```typescript
import { Level, MBP10, State } from "@/app/types"
import executeTrade from "./executeTrade"

const updateDepth = (
  state: State,
  action: {
    type: "UPDATE_DEPTH"
    payload: {
      MBP10: MBP10
    }
  }
): State => {
  let newState: State | null = null

  const { MBP10: mbp10 } = action.payload

  const offers = mbp10.levels.reduce((acc, level) => {
    acc[level.ask_px] = level.ask_sz
    return acc
  }, {} as Record<string, number>)

  const bids = mbp10.levels.reduce((acc, level) => {
    acc[level.bid_px] = level.bid_sz
    return acc
  }, {} as Record<string, number>)

  /* If incoming data is a trade mbp10, update the market buy/sell size */
  if (mbp10.action === 84) {
    if (mbp10.side === 65) {
      newState = {
        ...state,
        marketSells: {
          ...state.marketSells,
          [mbp10.price]: state.marketSells[mbp10.price]
            ? state.marketSells[mbp10.price] + mbp10.size
            : mbp10.size,
        },
      }
    } else if (mbp10.side === 66) {
      newState = {
        ...state,
        marketBuys: {
          ...state.marketBuys,
          [mbp10.price]: state.marketBuys[mbp10.price]
            ? state.marketBuys[mbp10.price] + mbp10.size
            : mbp10.size,
        },
      }
    }
  }

  /* all else, update the limit order price */
  newState = {
    ...(newState || state),
    offers: offers,
    bids: bids,
    lowest: "" + mbp10.levels[0].ask_px,
    highest: "" + mbp10.levels[0].bid_px,
  }

  if (mbp10.levels[0].ask_px === state.bidLimitOrder) {
    console.log("Executing buy trade")
    newState = {
      ...newState,
      ...executeTrade(state, state.bidLimitOrder, 66),
    }
  } else if (mbp10.levels[0].bid_px === state.offerLimitOrder) {
    console.log("Executing sell trade")
    newState = {
      ...newState,
      ...executeTrade(state, state.offerLimitOrder, 65),
    }
  }

  return newState
}

export default updateDepth

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file implements reducer logic for state management, handling actions and updating application state.

## Code Analysis

### Imports and Dependencies

This file imports:
- `@/app/types`
- `./executeTrade`

### Functions and Methods

Functions defined:
- `updateDepth()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 79 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code handles WebSocket connections, which are performance-critical for real-time data streaming.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/reducer/`
- `./executeTrade` (relative import)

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
