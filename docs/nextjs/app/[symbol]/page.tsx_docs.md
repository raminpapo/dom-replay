# page.tsx - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/page.tsx`
**File Name:** page.tsx
**File Size:** 1,879 bytes
**Lines of Code:** 74
**Language:** TypeScript (React)
**Extension:** .tsx
**SHA256:** `126fb584813bfdc5ec74028171ef5c1b718b7653a733fa85ac15a762b4153c45`

## Complete Source Code

```typescript

import Dom from "./dom"
import ModalButton from "./modal"
import definitions from "./definitions"
import instruments from "./instruments"


async function Page({
  params,
  searchParams,
}: {
  params: { symbol?: string }
  searchParams: { [key: string]: string | undefined }
}) {
  /* page should autoforward, this should not be possible? */
  if (!params.symbol) {
    return <div>No instrument</div>
  }
  if (!searchParams.start) {
    return <div>No start time</div>
  }
  const instrument = params.symbol
  // TODO: change this to have a default fail safe if no searchparams wrong? Why am I still
  // getting an error with the above handling?
  const startTime = new Date(searchParams.start)

  // const { min_price_increment } = definitions[instrument]

  const initialState = {
    PNL: 0,
    trade: {
      price: null as number | null,
      side: 0,
    },
    prices: [] as string[],
    bids: {} as Record<string, number>,
    offers: {} as Record<string, number>,
    lowest: "",
    highest: "",
    marketBuys: {} as Record<string, number>,
    marketSells: {} as Record<string, number>,
    bidLimitOrder: null as number | null,
    offerLimitOrder: null as number | null,
    instrument: instrument,
    increment: instruments[instrument].increment,
    websocket: true,
    loading: true,
    minPrice: instruments[instrument].minPrice,
  }

  return (
    <div className="flex flex-col items-center mt-5">
      <div className="mb-4 ml-4">
        <ModalButton symbol={instrument} start={startTime} />
      </div>
      <div>
        <Dom
          exchange="GLBX.MDP3"
          instrument={instrument}
          start={startTime}
          initialState={initialState}
        />
      </div>
    </div>
  )
}

export function generateStaticParams() {
  return Object.keys(definitions).map((symbol) => ({
    symbol: symbol,
  }))
}

export default Page
```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file contributes to the overall functionality of the DOM Replay project.

## Code Analysis

### Imports and Dependencies

This file imports:
- `./modal`
- `./dom`
- `./definitions`
- `./instruments`

### Functions and Methods

Functions defined:
- `Page()`
- `generateStaticParams()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 74 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code handles WebSocket connections, which are performance-critical for real-time data streaming.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/`
- `./modal` (relative import)
- `./dom` (relative import)
- `./definitions` (relative import)
- `./instruments` (relative import)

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
