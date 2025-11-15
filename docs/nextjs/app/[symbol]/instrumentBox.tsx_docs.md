# instrumentBox.tsx - Source Code Documentation

## File Metadata

**File Path:** `./nextjs/app/[symbol]/instrumentBox.tsx`
**File Name:** instrumentBox.tsx
**File Size:** 2,196 bytes
**Lines of Code:** 78
**Language:** TypeScript (React)
**Extension:** .tsx
**SHA256:** `5605b0d47de1d90818cb6fd0e68036f206d8ed7dfcd54ac286457b731792080c`

## Complete Source Code

```typescript
"use client"

import * as React from "react"
import { Check, ChevronsUpDown } from "lucide-react"
import { cn } from "@/lib/utils"
import { Button } from "@/components/ui/button"
import instruments from "@/app/[symbol]/instruments"
import {
  Command,
  CommandEmpty,
  CommandGroup,
  CommandInput,
  CommandItem,
  CommandList,
} from "@/components/ui/command"
import {
  Popover,
  PopoverContent,
  PopoverTrigger,
} from "@/components/ui/popover"

export function InstrumentBox({
  instrumentValue,
  setInstrumentValue,
}: {
  instrumentValue: string
  setInstrumentValue: React.Dispatch<React.SetStateAction<string>>
}) {
  const [open, setOpen] = React.useState(false)

  return (
    <Popover open={open} onOpenChange={setOpen}>
      <PopoverTrigger asChild>
        <Button
          variant="outline"
          role="combobox"
          aria-expanded={open}
          className="w-[200px] justify-between"
        >
          {instrumentValue}
          <ChevronsUpDown className="ml-2 h-4 w-4 shrink-0 opacity-50" />
        </Button>
      </PopoverTrigger>
      <PopoverContent className="w-[200px] p-0">
        <Command>
          <CommandInput placeholder="Search symbol..." />
          <CommandList>
            <CommandEmpty>No framework found.</CommandEmpty>
            <CommandGroup>
              {Object.keys(instruments).map((framework) => (
                <CommandItem
                  key={framework}
                  value={framework}
                  onSelect={(currentValue) => {
                    setInstrumentValue(
                      currentValue === instrumentValue ? "" : currentValue
                    )
                    setOpen(false)
                  }}
                >
                  <Check
                    className={cn(
                      "mr-2 h-4 w-4",
                      instrumentValue === framework
                        ? "opacity-100"
                        : "opacity-0"
                    )}
                  />
                  {framework}
                </CommandItem>
              ))}
            </CommandGroup>
          </CommandList>
        </Command>
      </PopoverContent>
    </Popover>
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
- `@/lib/utils`
- `@/components/ui/button`
- `@/app/[symbol]/instruments`
- `react`
- `lucide-react`

### Functions and Methods

Functions defined:
- `InstrumentBox()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 79 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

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
