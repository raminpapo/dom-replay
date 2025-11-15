# accountValue.tsx - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/accountValue.tsx`
**File Name:** accountValue.tsx
**File Size:** 735 bytes
**Lines of Code:** 35
**Language:** TypeScript (React)
**Extension:** .tsx
**SHA256:** `0a1a058e0cb8d265f7ce70576196610abe1bb4d49a227a5b6af51848c9d848d0`

## Complete Source Code

```typescript


const AccountValue = ({
  accountValue,
  profit,
  side,
}: {
  accountValue: number
  profit: number
  side: number
}) => {
  const accountProfit = profit / 10000  + ( accountValue / 10000)
  const position = side === 66 ? "LONG" : side === 65 ? "SHORT" : ""

  return (
    <div className="flex flex-row">
      <div className="px-5 pt-3 w-36">
        <div className="text-xs">POSITION</div>
        <div>{position}</div>
      </div>

      <div className="px-3 pt-3 ml-8 w-32 text-xs">
        UNREALIZED PNL
        <div
          className={`text-xl`}
        >
          {accountProfit.toFixed(2)}
          <span className="pl-1 text-xs">USD</span>
        </div>
      </div>
    </div>
  )
}

export default AccountValue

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
- `AccountValue()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 36 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

Standard performance characteristics for this type of module.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/`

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
