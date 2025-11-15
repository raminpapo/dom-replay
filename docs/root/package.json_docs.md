# package.json - Configuration File Documentation

## File Metadata

**File Path:** `./package.json`
**File Name:** package.json
**File Size:** 534 bytes
**Lines:** 27
**Extension:** .json
**SHA256:** `554093e7fa8acc61d0c207fdb4856db6b3af125653cfa927259fab17234e2337`

## Complete Source

```json
{
  "name": "trading-demo",
  "version": "0.0.0",
  "private": true,
  "type": "module",
  "scripts": {
    "dev": "sst dev",
    "build": "sst build",
    "deploy": "sst deploy",
    "remove": "sst remove",
    "console": "sst console",
    "typecheck": "tsc --noEmit"
  },
  "devDependencies": {
    "@tsconfig/node18": "^18.2.4",
    "aws-cdk-lib": "2.142.1",
    "constructs": "10.3.0",
    "sst": "^2.42.0",
    "typescript": "^5.4.5"
  },
  "workspaces": [
    "packages/*"
  ],
  "dependencies": {
    "dotenv": "^16.4.5"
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
- `type`
- `scripts`
- `devDependencies`
- `workspaces`
- `dependencies`

## Usage

This file is read by build tools, package managers, or runtime systems to configure behavior.

## Related Files

Configuration files often work together with:
- Source code that reads these settings
- Other configuration files in the project
- Build and deployment scripts
