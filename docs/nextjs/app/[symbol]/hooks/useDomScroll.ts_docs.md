# useDomScroll.ts - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/hooks/useDomScroll.ts`
**File Name:** useDomScroll.ts
**File Size:** 1,567 bytes
**Lines of Code:** 49
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `e9c583c67a6a91b4d0f686af62d742c100e2e3e87eb2090167b0986f8de747c9`

## Complete Source Code

```typescript
import { useEffect, useRef } from "react"
import { ReducerAction } from "../../types"

const useDomScroll = (increment: number, dispatch: React.Dispatch<ReducerAction>) => {
  const touchStartY = useRef<number | null>(null);

  useEffect(() => {
    const handleWheel = (event: WheelEvent) => {
      if (event.deltaY < 0) {
        dispatch({ type: "SCROLL_UP", payload: increment })
      } else {
        dispatch({ type: "SCROLL_DOWN", payload: increment })
      }
    }
    window.addEventListener("wheel", handleWheel)

    const handleTouchStart = (event: TouchEvent) => {
      touchStartY.current = event.touches[0].clientY;
    };

    const handleTouchMove = (event: TouchEvent) => {
      if (touchStartY.current === null) return;

      const touchEndY = event.touches[0].clientY;
      const deltaY = touchEndY - touchStartY.current;

      if (Math.abs(deltaY) >= 12) {
        if (deltaY < 0) {
          dispatch({ type: "SCROLL_DOWN", payload: increment });
        } else {
          dispatch({ type: "SCROLL_UP", payload: increment });
        }
        touchStartY.current = touchEndY;
      }
    };

    window.addEventListener("touchstart", handleTouchStart);
    window.addEventListener("touchmove", handleTouchMove);

    // Cleanup function to remove the event listeners
    return () => {
      window.removeEventListener("wheel", handleWheel)
      window.removeEventListener("touchstart", handleTouchStart);
      window.removeEventListener("touchmove", handleTouchMove);
    }
  }, [dispatch, increment])
}

export default useDomScroll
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

### Functions and Methods

Functions defined:
- `to()`
- `handleTouchMove()`
- `handleTouchStart()`
- `handleWheel()`
- `useDomScroll()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 49 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code uses reducer patterns for state management, providing predictable and efficient state updates.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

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
