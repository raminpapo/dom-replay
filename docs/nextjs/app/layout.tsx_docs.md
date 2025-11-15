# layout.tsx - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/layout.tsx`
**File Name:** layout.tsx
**File Size:** 1,022 bytes
**Lines of Code:** 41
**Language:** TypeScript (React)
**Extension:** .tsx
**SHA256:** `24184c0024c9e8adecd32415efc3966cd1b8884d4615d1f0d45e62a41499333c`

## Complete Source Code

```typescript
import type { Metadata } from "next"
import { Inter } from "next/font/google"
import "./globals.css"

const inter = Inter({ subsets: ["latin"] })

export const metadata: Metadata = {
  title: "Order Flow Replay",
  description: "Depth of Market Simulator using historical data",
}

declare global {
  interface Window {
    plausible: (eventName: string, options?: Record<string, unknown>) => void
  }
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <head>
        <script
          defer
          data-domain="orderflowreplay.com"
          data-api="/plausible/event"
          src="/js/script.tagged-events.js"
        ></script>
        <script
          dangerouslySetInnerHTML={{
            __html: `window.plausible = window.plausible || function() { (window.plausible.q = window.plausible.q || []).push(arguments) }`,
          }}
        />
      </head>
      <body className={inter.className}>{children}</body>
    </html>
  )
}

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file contributes to the overall functionality of the DOM Replay project.

## Code Analysis

### Imports and Dependencies

This file imports:
- `next`
- `next/font/google`

### Functions and Methods

Functions defined:
- `plausible()`
- `RootLayout()`

### Types and Interfaces

Types defined:
- `Window`

## Detailed Walkthrough

This file contains 42 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

Standard performance characteristics for this type of module.

## Security Notes

Security considerations:
- ⚠️ Uses `dangerouslySetInnerHTML` - ensure content is sanitized

## Related Files

- Files in `./nextjs/app/`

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
