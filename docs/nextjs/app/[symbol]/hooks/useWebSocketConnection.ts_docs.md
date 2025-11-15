# useWebSocketConnection.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/hooks/useWebSocketConnection.ts`
**File Name:** useWebSocketConnection.ts
**File Size:** 1,792 bytes
**Lines of Code:** 76
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `f87889768df853d781672667ea2550d4e0632a6ec173a8b044f3f2d83846ab6c`

## Complete Source Code

```typescript
"use client"
import { useCallback, useEffect } from "react"
import { Dispatch } from "react"
import { ReducerAction, MBP10 } from "../../types"
import useWebSocket, { ReadyState } from "react-use-websocket"

const useWebSocketConnection = (
  exchange: string,
  instrument: string | null,
  start: Date,
  dispatch: Dispatch<ReducerAction>,
  socketState: boolean
) => {
  const { sendJsonMessage, lastJsonMessage, readyState } = useWebSocket(
    process.env.NEXT_PUBLIC_WS_URL ?? "",
    {
      share: false,
      shouldReconnect: () => false,
    },
    // set 3rd arg to false to disconnect
    socketState
  )

  const subscribeToData = useCallback(() => {
    if (readyState === ReadyState.OPEN && instrument) {
      "send subscribe"
      sendJsonMessage({
        event: "subscribe",
        data: {
          exchange: exchange,
          instrument: instrument,
          replay_time: start.toISOString(),
        },
      })
    }
  }, [readyState, sendJsonMessage, start, instrument, exchange])
  
  
  useEffect(() => {
    subscribeToData()
    // return () => {
    //   subscribeToData()
    // }
  }, [readyState, sendJsonMessage, subscribeToData])

  useEffect(() => {
    if (!lastJsonMessage) return
    function isMBP10(message: unknown): message is MBP10 {
      if (!message) return false
      return (message as MBP10).hd?.rtype === 10
    }
  
    if (isMBP10(lastJsonMessage)) {
      const mbp10 = lastJsonMessage
      if (mbp10.initial) {
        dispatch({
          type: "UPDATE_INITIAL",
          payload: mbp10
        })
      } else {

        dispatch({
          type: "UPDATE_DEPTH",
          payload: {
            MBP10: mbp10,
          },
        })
      }

    }

  }, [lastJsonMessage, dispatch])
}

export default useWebSocketConnection


```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file implements a custom React hook for shared logic and state management.

## Code Analysis

### Imports and Dependencies

This file imports:
- `react`
- `../../types`
- `react-use-websocket`

### Functions and Methods

Functions defined:
- `isMBP10()`
- `shouldReconnect()`
- `useWebSocketConnection()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 77 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code handles WebSocket connections, which are performance-critical for real-time data streaming.

## Security Notes

Security considerations:
- ℹ️ Accesses environment variables - ensure sensitive data is protected

## Related Files

- Files in `./nextjs/app/[symbol]/hooks/`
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
