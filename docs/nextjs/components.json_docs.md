# components.json - Configuration File Documentation

## File Metadata

**File Path:** `./nextjs/components.json`
**File Name:** components.json
**File Size:** 341 bytes
**Lines:** 17
**Extension:** .json
**SHA256:** `c75a13fe731de604c773eccf330ac72032e4702450861c3ff9559a6b5a81dfbf`

## Complete Source

```json
{
  "$schema": "https://ui.shadcn.com/schema.json",
  "style": "default",
  "rsc": true,
  "tsx": true,
  "tailwind": {
    "config": "tailwind.config.ts",
    "css": "app/globals.css",
    "baseColor": "slate",
    "cssVariables": true,
    "prefix": ""
  },
  "aliases": {
    "components": "@/components",
    "utils": "@/lib/utils"
  }
}
```

## Purpose and Role

This configuration file defines settings and parameters for the project or specific tools.

## Key Configurations

Configuration keys:
- `$schema`
- `style`
- `rsc`
- `tsx`
- `tailwind`
- `aliases`

## Usage

This file is read by build tools, package managers, or runtime systems to configure behavior.

## Related Files

Configuration files often work together with:
- Source code that reads these settings
- Other configuration files in the project
- Build and deployment scripts
