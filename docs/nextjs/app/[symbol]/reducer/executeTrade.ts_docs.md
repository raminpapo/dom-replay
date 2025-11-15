# executeTrade.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/reducer/executeTrade.ts`
**File Name:** executeTrade.ts
**File Size:** 1,783 bytes
**Lines of Code:** 81
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `19d65b88a63689b80b6b6376d2ee5946f578b458a7e9ee90c482244f5c374fd4`

## Complete Source Code

```typescript

import { ProfitProps, State } from "../../types"
import getHighestValue from "../utils/highest"
import getLowestValue from "../utils/lowest"

type PartialState = Partial<State>

const executeTrade = (
  state: State,
  tradePrice: number,
  tradeType: 65 | 66
): PartialState => {
  const isNotInMarket = !state.trade.side
  console.log(state.trade.side, tradeType)
  const isClosingTrade = state.trade.side === (tradeType === 65 ? 66 : 65)
  const orderType = tradeType === 66 ? "bidLimitOrder" : "offerLimitOrder"

  const PNLChange = getProfit({
    bids: state.bids,
    offers: state.offers,
    trades: state.trade,
    increment: state.increment,
    minPrice: state.minPrice,
  })
  if (isNotInMarket) {
    console.log("isNotInMarket")
    return {
      trade: {
        price: tradePrice,
        side: tradeType,
      },
      [orderType]: null,
    }
  }

  if (isClosingTrade) {
    console.log("closing trade",state.PNL + PNLChange)
    return {
      trade: {
        price: null,
        side: 0,
      },
      PNL: state.PNL + PNLChange,
      [orderType]: null,
    }
  }

  return {}
}

export default executeTrade

const getProfit = ({
  bids,
  offers,
  trades,
  increment,
  minPrice,
}: ProfitProps): number => {
  if (!increment) {
    return 0
  }
  if (!trades.price || !bids || !offers || !trades.side) {
    return 0
  }

  const lowest = getLowestValue(offers)
  const highest = getHighestValue(bids)

  if (trades.side === 65 && lowest) {
    const profit = trades.price - lowest
    const profitTick = profit / increment
    return profitTick * minPrice
  } else if (trades.side === 66 && highest) {
    const profit = highest - trades.price
    const profitTick = profit / increment
    return profitTick * minPrice
  } else {
    return 0
  }
}
```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file implements reducer logic for state management, handling actions and updating application state.

## Code Analysis

### Imports and Dependencies

This file imports:
- `../utils/lowest`
- `../../types`
- `../utils/highest`

### Functions and Methods

Functions defined:
- `executeTrade()`
- `getProfit()`

### Types and Interfaces

Types defined:
- `PartialState`

## Detailed Walkthrough

This file contains 81 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

Standard performance characteristics for this type of module.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/reducer/`
- `../utils/lowest` (relative import)
- `../../types` (relative import)
- `../utils/highest` (relative import)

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
