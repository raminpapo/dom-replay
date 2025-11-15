# sellLimit.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/reducer/sellLimit.ts`
**File Name:** sellLimit.ts
**File Size:** 1,198 bytes
**Lines of Code:** 52
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `7c785161a230e94588f7b4c9c2003832133388d4b97c198c9653cf98820758eb`

## Complete Source Code

```typescript

import { ReducerAction, State } from "../../types"

type TypeSellLimit = ReducerAction & { type: "SELL_LIMIT" }

const sellLimit = (
  state: State,
  action: TypeSellLimit
): State => {
  if (state.offerLimitOrder === action.payload) {
    return {
      ...state,
      offerLimitOrder: null,
    }
  } else if (
    /* if account is already short || price selected is below market || offer already exists*/
    state.trade.side === 65 ||
    !state.offers ||
    !state.bids 
    // ||
    // action.payload < getHighest(state.bids)
    // || state.offerLimitOrder
  ) {
    return {
      ...state,
    }
  } else if ("" + action.payload === state.highest) {
    /* market sell */
    return {
      ...state,
      trade: {
        price: state.trade.price ? null : action.payload,
        side: state.trade.price ? 0 : 65,
      },
    }
  } else {
    /* add offer */
    return {
      ...state,
      offerLimitOrder: action.payload,
      /* make your trade added to limit numbers */
      offers: {
        ...state.offers,
        [action.payload]: state.offers[action.payload]
          ? state.offers[action.payload] + 1
          : 1,
      },
    }
  }
}

export default sellLimit

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file implements reducer logic for state management, handling actions and updating application state.

## Code Analysis

### Imports and Dependencies

This file imports:
- `../../types`

### Functions and Methods

Functions defined:
- `sellLimit()`

### Types and Interfaces

Types defined:
- `TypeSellLimit`

## Detailed Walkthrough

This file contains 53 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code uses reducer patterns for state management, providing predictable and efficient state updates.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/reducer/`
- `../../types` (relative import)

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
