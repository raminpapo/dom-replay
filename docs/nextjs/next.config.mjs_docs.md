# next.config.mjs - Documentation

## File Metadata

**File Path:** `./nextjs/next.config.mjs`
**File Name:** next.config.mjs
**File Size:** 230 bytes
**Lines:** 13
**Extension:** .mjs
**SHA256:** `e81c16d19bec24f4bd237b3ec127c73533b11443eb9c0b4fdf4a0dfdd3e3937a`

## Complete Content

```javascript
const nextConfig = {
  async redirects() {
    return [
      {
        source: '/',
        destination: '/CL', // Replace with your default symbol page
        permanent: true,
      },
    ];
  },
};

export default nextConfig;
```

## Purpose

This file contains configuration settings for the project or tools.

## Analysis

This file contains 30 words across 13 lines.

## Related Files

Files in the same directory or that reference this file.
