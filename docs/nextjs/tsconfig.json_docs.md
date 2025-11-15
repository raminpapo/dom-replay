# tsconfig.json - Configuration File Documentation

## File Metadata

**File Path:** `./nextjs/tsconfig.json`
**File Name:** tsconfig.json
**File Size:** 624 bytes
**Lines:** 26
**Extension:** .json
**SHA256:** `613e1722ec264bf39bb3b073307b9f12cab9998f7cead5361094bb1c6ce6cb6c`

## Complete Source

```json
{
  "compilerOptions": {
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "preserve",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./*"]
    }
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts", "../frontend/src/types.ts", "../cloudfrontFn.ts"],
  "exclude": ["node_modules"]
}

```

## Purpose and Role

This configuration file defines settings and parameters for the project or specific tools.

## Key Configurations

Configuration keys:
- `compilerOptions`
- `include`
- `exclude`

## Usage

This file is read by build tools, package managers, or runtime systems to configure behavior.

## Related Files

Configuration files often work together with:
- Source code that reads these settings
- Other configuration files in the project
- Build and deployment scripts
