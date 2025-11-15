# updateInitial.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/reducer/updateInitial.ts`
**File Name:** updateInitial.ts
**File Size:** 2,065 bytes
**Lines of Code:** 78
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `658c472a42ca004bb62d297d4507fce7e93188f8bbe39e32815a94e37c06e2aa`

## Complete Source Code

```typescript
import { MBP10, State } from "@/app/types"
import instruments from "@/app/[symbol]/instruments"

const updateInitial = (
  state: State,
  action: {
    type: "UPDATE_INITIAL"
    payload: MBP10
  }
): State => {
  const mbp10 = action.payload

  const offers = mbp10.levels.reduce((acc, level) => {
    acc[level.ask_px] = level.ask_sz
    return acc
  }, {} as Record<string, number>)

  const bids = mbp10.levels.reduce((acc, level) => {
    acc[level.bid_px] = level.bid_sz
    return acc
  }, {} as Record<string, number>)

  const priceArray = createCompleteArray(mbp10.levels, state)

  const priceArrayString = priceArray.map((price) => price.toString())

  return {
    ...state,
    marketBuys: {},
    marketSells: {},
    bids: bids,
    offers: offers,
    prices: priceArrayString,
    highest: mbp10.levels[0].bid_px.toString(),
    lowest: mbp10.levels[0].ask_px.toString(),
    loading: false
  }

  // return newState
}

export default updateInitial

function createCompleteArray(
  mbpLevels: { bid_px: number; ask_px: number }[],
  state: State
): number[] {
  const increment = instruments[state.instrument].increment
  
  // Create initial price array and remove duplicates
  const priceArray = Array.from(new Set(mbpLevels.flatMap((level) => [level.bid_px, level.ask_px])))
  priceArray.sort((a, b) => b - a)

  // Create complete price array
  const completePriceArray: number[] = []
  for (let i = 0; i < priceArray.length - 1; i++) {
    const current = priceArray[i]
    const next = priceArray[i + 1]
    completePriceArray.push(current)

    let missing = current - increment
    while (missing > next) {
      completePriceArray.push(missing)
      missing -= increment
    }
  }
  completePriceArray.push(priceArray[priceArray.length - 1])

  // Limit the array to 20 elements
  if (completePriceArray.length > 20) {
    const middleIndex = Math.floor(completePriceArray.length / 2)
    const start = middleIndex - 10
    const end = middleIndex + 10
    return completePriceArray.slice(start, end)
  }

  return completePriceArray
}

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file implements reducer logic for state management, handling actions and updating application state.

## Code Analysis

### Imports and Dependencies

This file imports:
- `@/app/[symbol]/instruments`
- `@/app/types`

### Functions and Methods

Functions defined:
- `updateInitial()`
- `createCompleteArray()`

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
