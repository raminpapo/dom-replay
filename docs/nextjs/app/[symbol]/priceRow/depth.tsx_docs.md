# depth.tsx - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/priceRow/depth.tsx`
**File Name:** depth.tsx
**File Size:** 1,393 bytes
**Lines of Code:** 58
**Language:** TypeScript (React)
**Extension:** .tsx
**SHA256:** `612f4691a5b7a83ebc4f6ca7fd5776d604a20dc5dd64254c1fd204f7c014565f`

## Complete Source Code

```typescript

const Depth = ({
  limitOrder,
  onClick,
  isBid,
  limits,
  higherLower,
}: {
  limits: number
  higherLower: boolean
  limitOrder: string
  onClick: () => void
  isBid: boolean
}) => {

  const color = isBid ? "bg-blue-800" : "bg-red-800"
  // const leftOrRight = isBid ? "left-0" : "right-0"
  const rightOrLeft = isBid ? "right-0" : "left-0"

  const style =
    limitOrder === "B" && isBid
      ? ` outline outline-blue-500 pr-1.5 -ml-2 -mr-2 pl-1.5 w-20 mt-0 z-10 `
      : limitOrder === "S" && !isBid
      ? ` outline outline-red-600 pr-1.5 -ml-2 -mr-2 pl-1.5 w-20 mt-0 z-10 `
      : ` border-2 border-transparent ${color} `


  if (
    (higherLower)
  ) {
    return (
      <div className="relative w-16">
        <div className="flex justify-center items-center h-8 border-t" />
        <div className={`${rightOrLeft} bottom-0 absolute px-1.5 py-1 text-xs text-gray-300`}>
          {/* {aloLimitAgg} */}
        </div>
      </div>
    )
  } else {
    return (
      <div className="">
        <button
          onClick={onClick}
          className={`flex relative justify-center items-center w-16 h-8 text-gray-300 ${style}`}
        >
          <div
            className={`flex justify-center items-center -mx-1 w-16 h-8 border-t ${color}`}
          >
            <div>{limits}</div>

          </div>
        </button>
      </div>
    )
  }
}

export default Depth

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file contributes to the overall functionality of the DOM Replay project.

## Code Analysis

### Imports and Dependencies

No external imports detected.

### Functions and Methods

Functions defined:
- `Depth()`
- `onClick()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 59 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

Standard performance characteristics for this type of module.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/priceRow/`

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
