# domClient.tsx - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/domClient.tsx`
**File Name:** domClient.tsx
**File Size:** 3,161 bytes
**Lines of Code:** 117
**Language:** TypeScript (React)
**Extension:** .tsx
**SHA256:** `c705fe16b8ece257a84a0a340eccbe436773f5acb31cf0e26ac3254004bbd585`

## Complete Source Code

```typescript
"use client"
import PriceRow from "./priceRow/priceRow"
import AccountValue from "./accountValue"
import { useCallback, useEffect, useReducer, useState } from "react"
import reducer from "./reducer/reducer"
import useWebSocketConnection from "./hooks/useWebSocketConnection"
import useDomScroll from "./hooks/useDomScroll"
import { ProfitProps, State } from "../types"
import { usePathname, useSearchParams } from "next/navigation"
import { useRouter } from "next/navigation"
import getLowestValue from "./utils/lowest"
import getHighestValue from "./utils/highest"

export default function Dom({
  instrument,
  start,
  exchange,
  // increment,
  initialState,
}: {
  instrument: string
  start: Date
  exchange: string
  // increment: number
  initialState: State
}) {
  const [state, dispatch] = useReducer(reducer, initialState)
  const [currentSocketState, setCurrentSocketState] = useState(true)
  const memoizedDispatch = useCallback(dispatch, [dispatch])

  const pathname = usePathname()
  const queryParams = useSearchParams()
  const startParamEncoded = queryParams.get("start") ?? ""
  const startParam = decodeURI(startParamEncoded)
  const router = useRouter()

  // useEffect(() => {
  //   const interval = setInterval(() => {
  //     const currentStart = new Date(startParam)
  //     const newStart = new Date(currentStart.getTime() + 1000)
  //     const newStartParam = encodeURI(newStart.toISOString())
  //     const newQueryParams = new URLSearchParams(queryParams.toString())
  //     newQueryParams.set("start", newStartParam)
  //     router.replace(`${pathname}?${newQueryParams.toString()}`)
  //   }, 1000)

  //   return () => clearInterval(interval)
  // }, [pathname, queryParams, startParam, router])

  useWebSocketConnection(
    exchange,
    instrument,
    start,
    memoizedDispatch,
    currentSocketState
  )

  useDomScroll(initialState.increment, memoizedDispatch)

  const profit = getProfit({
    bids: state.bids,
    offers: state.offers,
    trades: state.trade,
    increment: state.increment,
    minPrice: state.minPrice
  })

  return (
    <>
      <div className="w-80">
        {state.prices.map((number: string, i: number) => (
          <PriceRow
            state={state}
            dispatch={memoizedDispatch}
            key={i}
            number={number}
          />
        ))}
        <AccountValue
          side={state.trade.side}
          profit={profit}
          accountValue={state.PNL}
        ></AccountValue>
      </div>
    </>
  )
}

const getProfit = ({
  bids,
  offers,
  trades,
  increment,
  minPrice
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

This file contributes to the overall functionality of the DOM Replay project.

## Code Analysis

### Imports and Dependencies

This file imports:
- `./reducer/reducer`
- `./utils/lowest`
- `./utils/highest`
- `./priceRow/priceRow`
- `react`
- `./hooks/useDomScroll`
- `next/navigation`
- `./hooks/useWebSocketConnection`
- `./accountValue`
- `../types`

### Functions and Methods

Functions defined:
- `getProfit()`
- `Dom()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 118 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code handles WebSocket connections, which are performance-critical for real-time data streaming.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/`
- `./reducer/reducer` (relative import)
- `./utils/lowest` (relative import)
- `./utils/highest` (relative import)
- `./priceRow/priceRow` (relative import)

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
