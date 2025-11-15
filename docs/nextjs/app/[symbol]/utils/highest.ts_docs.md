# highest.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/utils/highest.ts`
**File Name:** highest.ts
**File Size:** 226 bytes
**Lines of Code:** 6
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `f81b93585850b99ede292e39198760925f2f10a379f7e75658765004f378afd1`

## Complete Source Code

```typescript
const getHighestValue = (map: Record<string, number>): number | null => {
  const numericKeys = Object.keys(map).map(Number);
  return numericKeys.length > 0 ? Math.max(...numericKeys) : null;
}

export default getHighestValue
```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file provides utility functions used throughout the application.

## Code Analysis

### Imports and Dependencies

No external imports detected.

### Functions and Methods

Functions defined:
- `getHighestValue()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file is concise. See the complete source code above for full details.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

Standard performance characteristics for this type of module.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/app/[symbol]/utils/`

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
