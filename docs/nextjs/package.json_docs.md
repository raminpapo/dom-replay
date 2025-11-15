# package.json - Configuration File Documentation

## File Metadata

**File Path:** `./nextjs/package.json`
**File Name:** package.json
**File Size:** 1,107 bytes
**Lines:** 42
**Extension:** .json
**SHA256:** `829954e73a1a0ec05a33f9e46e3dd04154081551360fbb8fee740242f740d6c3`

## Complete Source

```json
{
  "name": "nextjs",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "npx sst bind next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint"
  },
  "dependencies": {
    "@radix-ui/react-dialog": "^1.0.5",
    "@radix-ui/react-label": "^2.0.2",
    "@radix-ui/react-popover": "^1.0.7",
    "@radix-ui/react-select": "^2.0.0",
    "@radix-ui/react-slot": "^1.0.2",
    "class-variance-authority": "^0.7.0",
    "clsx": "^2.1.1",
    "cmdk": "^1.0.0",
    "date-fns": "^3.6.0",
    "lucide-react": "^0.395.0",
    "next": "14.2.4",
    "react": "^18",
    "react-day-picker": "^8.10.1",
    "react-dom": "^18",
    "react-use-websocket": "^4.8.1",
    "tailwind-merge": "^2.3.0",
    "tailwindcss-animate": "^1.0.7"
  },
  "devDependencies": {
    "@types/node": "^20",
    "@types/react": "^18",
    "@types/react-dom": "^18",
    "@typescript-eslint/eslint-plugin": "^7.15.0",
    "@typescript-eslint/parser": "^7.15.0",
    "eslint": "^8",
    "eslint-config-next": "14.2.4",
    "postcss": "^8",
    "tailwindcss": "^3.4.1",
    "typescript": "^5"
  }
}

```

## Purpose and Role

This configuration file defines settings and parameters for the project or specific tools.

## Key Configurations

Configuration keys:
- `name`
- `version`
- `private`
- `scripts`
- `dependencies`
- `devDependencies`

## Usage

This file is read by build tools, package managers, or runtime systems to configure behavior.

## Related Files

Configuration files often work together with:
- Source code that reads these settings
- Other configuration files in the project
- Build and deployment scripts
