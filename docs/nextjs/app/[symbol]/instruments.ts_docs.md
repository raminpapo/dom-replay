# instruments.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/instruments.ts`
**File Name:** instruments.ts
**File Size:** 616 bytes
**Lines of Code:** 36
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `5d1dfd49356c017a57be967b5a888ba1d54bac8eb2e704cb055ef080a97213f2`

## Complete Source Code

```typescript
const instruments: { [key: string]: { increment: number, minPrice: number } } = {
  CL: {
    increment: 10000000,
    minPrice: 10000000,
  },
  ZW: {
    increment: 250000000,
    minPrice: 250000000,
  },
  NQ: {
    increment: 250000000,
    minPrice: 250000000,
  },
  GC: {
    increment: 100000000,
    minPrice: 100000000,
  },
  ZB: {
    increment: 31250000,
    minPrice: 31250000,
  },
  ES: {
    increment: 250000000,
    minPrice: 250000000,
  },
  ZN: {
    increment: 15625000,
    minPrice: 15625000,
  },
  UB: {
    increment: 31250000,
    minPrice: 31250000,
  },
}

export default instruments

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file contributes to the overall functionality of the DOM Replay project.

## Code Analysis

### Imports and Dependencies

No external imports detected.

### Functions and Methods

No function definitions detected.

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 37 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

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
