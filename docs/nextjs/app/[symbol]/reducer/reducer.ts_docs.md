# reducer.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/reducer/reducer.ts`
**File Name:** reducer.ts
**File Size:** 1,105 bytes
**Lines of Code:** 43
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `37b09b18a513fcf9a4db97aeb8264fc4f2b702e6cc66dcc98d4af6b6cce76c79`

## Complete Source Code

```typescript
import { ReducerAction, State } from "../../types"
import bidLimit from "./bidLimit"
import sellLimit from "./sellLimit"
import updateDepth from "./updateDepth"
import updateInitial from "./updateInitial"

const reducer = (state: State, action: ReducerAction): State => {
  switch (action.type) {
    case "UPDATE_DEPTH":
      return updateDepth(state, action)

    case "UPDATE_INITIAL":
      return updateInitial(state, action)

    case "BID_LIMIT":
      return bidLimit(state, action)

    case "SELL_LIMIT":
      return sellLimit(state, action)

    case "SCROLL_DOWN":
    case "SCROLL_UP": {
      if (!state.bids) {
        return state
      }
      const decimalPlaces = action.payload.toString().split(".")[1]?.length || 0
      const adjustment =
        action.type === "SCROLL_DOWN" ? -action.payload : action.payload
      const newPriceArray = state.prices.map((price) =>
        (parseFloat(price) + adjustment).toFixed(decimalPlaces)
      )
      return {
        ...state,
        prices: newPriceArray,
      }
    }

    default:
      return state
  }
}

export default reducer

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file implements reducer logic for state management, handling actions and updating application state.

## Code Analysis

### Imports and Dependencies

This file imports:
- `./updateDepth`
- `./sellLimit`
- `./bidLimit`
- `../../types`
- `./updateInitial`

### Functions and Methods

Functions defined:
- `reducer()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 44 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code uses reducer patterns for state management, providing predictable and efficient state updates.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/reducer/`
- `./updateDepth` (relative import)
- `./sellLimit` (relative import)
- `./bidLimit` (relative import)
- `../../types` (relative import)
- `./updateInitial` (relative import)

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
