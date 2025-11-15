# time-picker-input.tsx - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/components/ui/time-picker-input.tsx`
**File Name:** time-picker-input.tsx
**File Size:** 3,009 bytes
**Lines of Code:** 117
**Language:** TypeScript (React)
**Extension:** .tsx
**SHA256:** `a2d8f17999e35e080d61082120086de1f03eefcd3759e7b24a7b0053dbab2067`

## Complete Source Code

```typescript
"use client"
 
import { Input } from "@/components/ui/input";
 
import { cn } from "@/lib/utils";
import React from "react";
import {
  TimePickerType,
  getArrowByType,
  getDateByType,
  setDateByType,
} from "./time-picker-utils";
 
export interface TimePickerInputProps
  extends React.InputHTMLAttributes<HTMLInputElement> {
  picker: TimePickerType;
  date: Date | undefined;
  setDate: (date: Date | undefined) => void;
  onRightFocus?: () => void;
  onLeftFocus?: () => void;
}
 
const TimePickerInput = React.forwardRef<
  HTMLInputElement,
  TimePickerInputProps
>(
  (
    {
      className,
      type = "tel",
      value,
      id,
      name,
      date = new Date(new Date().setHours(13,30,0,0)),
      setDate,
      onChange,
      onKeyDown,
      picker,
      onLeftFocus,
      onRightFocus,
      ...props
    },
    ref
  ) => {
    const [flag, setFlag] = React.useState<boolean>(false);
 
    /**
     * allow the user to enter the second digit within 2 seconds
     * otherwise start again with entering first digit
     */
    // React.useEffect(() => {
    //   if (flag) {
    //     const timer = setTimeout(() => {
    //       setFlag(false);
    //     }, 2000);
 
    //     return () => clearTimeout(timer);
    //   }
    // }, [flag]);
 
    const calculatedValue = React.useMemo(
      () => getDateByType(date, picker),
      [date, picker]
    );
 
    const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
      if (e.key === "Tab") return;
      e.preventDefault();
      if (e.key === "ArrowRight") onRightFocus?.();
      if (e.key === "ArrowLeft") onLeftFocus?.();
      if (["ArrowUp", "ArrowDown"].includes(e.key)) {
        const step = e.key === "ArrowUp" ? 1 : -1;
        const newValue = getArrowByType(calculatedValue, step, picker);
        if (flag) setFlag(false);
        const tempDate = new Date(date);
        setDate(setDateByType(tempDate, newValue, picker));
      }
      if (e.key >= "0" && e.key <= "9") {
        const newValue = !flag
          ? "0" + e.key
          : calculatedValue.slice(1, 2) + e.key;
        if (flag) onRightFocus?.();
        setFlag((prev) => !prev);
        const tempDate = new Date(date);
        setDate(setDateByType(tempDate, newValue, picker));
      }
    };
 
    return (
      <Input
        ref={ref}
        id={id || picker}
        name={name || picker}
        className={cn(
          "w-[48px] text-center font-mono text-base tabular-nums caret-transparent focus:bg-accent focus:text-accent-foreground [&::-webkit-inner-spin-button]:appearance-none",
          className
        )}
        value={value || calculatedValue}
        onChange={(e) => {
          e.preventDefault();
          onChange?.(e);
        }}
        type={type}
        inputMode="decimal"
        onKeyDown={(e) => {
          onKeyDown?.(e);
          handleKeyDown(e);
        }}
        {...props}
      />
    );
  }
);
 
TimePickerInput.displayName = "TimePickerInput";
 
export { TimePickerInput };
```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file defines a React UI component used in the user interface.

## Code Analysis

### Imports and Dependencies

This file imports:
- `@/lib/utils`
- `@/components/ui/input`
- `react`

### Functions and Methods

Functions defined:
- `setDate()`
- `handleKeyDown()`

### Types and Interfaces

Types defined:
- `TimePickerInputProps`

## Detailed Walkthrough

This file contains 117 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

Standard performance characteristics for this type of module.

## Security Notes

No obvious security concerns detected. Follow general secure coding practices.

## Related Files

- Files in `./nextjs/components/ui/`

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
