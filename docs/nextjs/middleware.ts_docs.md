# middleware.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/middleware.ts`
**File Name:** middleware.ts
**File Size:** 1,585 bytes
**Lines of Code:** 44
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `91312be684c80483db90b4d9df9a53af7021eb4de9fcd7d6c0b5bc9220aa8d3a`

## Complete Source Code

```typescript
import { NextResponse } from "next/server"
import type { NextRequest } from "next/server"

function getPreviousWeekdayDate() {
  // Get the most recent market open time/date if none provided
  const currentDate = new Date()
  let previousDate = new Date(currentDate)
  previousDate.setUTCDate(currentDate.getUTCDate() - 1)
  previousDate.setUTCHours(13, 30, 0, 0)

  // Check if the previous date is within 24 hours, 26 hours still not strict enough
  if (currentDate.getTime() - previousDate.getTime() < 28 * 60 * 60 * 1000) {
    previousDate.setUTCDate(previousDate.getUTCDate() - 1)
  }

  // Check if the previous date is a weekday (Monday to Friday)
  while (previousDate.getUTCDay() === 0 || previousDate.getUTCDay() === 6) {
    previousDate.setUTCDate(previousDate.getUTCDate() - 1)
  }

  return previousDate
}

export function middleware(request: NextRequest) {
  const url = request.nextUrl.clone()

  // Check if the pathname matches the dynamic route pattern
  const dynamicRoutePattern = /^\/([^\/]+)$/ // Matches /[symbol] where [symbol] is any non-empty string
  const match = url.pathname.match(dynamicRoutePattern)
  if (
    dynamicRoutePattern.test(url.pathname) &&
    match &&
    !url.searchParams.has("start")
  ) {
    const previousWeekdayDate = getPreviousWeekdayDate()
    const formattedDate = previousWeekdayDate.toISOString()
    url.searchParams.set("start", formattedDate) // Corrected search parameter setting
    return NextResponse.redirect(url)
  }
  return NextResponse.next()
}
export const config = {
  matcher: "/:path*", // Match all paths
}

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file contributes to the overall functionality of the DOM Replay project.

## Code Analysis

### Imports and Dependencies

This file imports:
- `next/server`

### Functions and Methods

Functions defined:
- `middleware()`
- `getPreviousWeekdayDate()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 45 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

Standard performance characteristics for this type of module.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/`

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
