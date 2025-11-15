# sst.config.ts - Source Code Documentation

## File Metadata

**File Path:** `./sst.config.ts`
**File Name:** sst.config.ts
**File Size:** 2,582 bytes
**Lines of Code:** 85
**Language:** TypeScript
**Extension:** .ts
**SHA256:** `8c840d889cd0683ddc2756765cdbddc89a89b1df28e8875250e4101bcf6740d4`

## Complete Source Code

```typescript
import { SSTConfig } from "sst"
import { Api, NextjsSite, use, WebSocketApi } from "sst/constructs"

const DATABENTO_API_KEY = process.env.DATABENTO_API_KEY ?? "db-key-error"

import {
  ViewerProtocolPolicy,
  OriginRequestPolicy,
  AllowedMethods,
  OriginProtocolPolicy,
} from "aws-cdk-lib/aws-cloudfront"
import * as cloudfront from "aws-cdk-lib/aws-cloudfront"
import { HttpOrigin } from "aws-cdk-lib/aws-cloudfront-origins"
import { WebsocketStack } from "./websocketStack"

export default {
  config(_input) {
    return {
      name: "trading-demo",
      region: "us-east-1",
    }
  },
  
  stacks(app) {
    app.stack(WebsocketStack)
    app.stack(function Site({ stack }) {
      const { websocket } = use(WebsocketStack)

      const cfFunction = new cloudfront.Function(stack, "Function", {
        code: cloudfront.FunctionCode.fromInline(
          `function handler(event) {
            var request = event.request;
            var uri = request.uri;
            uri = uri.replace('/plausible/event', '/api/event');
            request.uri = uri;
            return request;
          }`
        ),
      })
      const plausibleOrigin = new HttpOrigin("plausible.io", {
        protocolPolicy: OriginProtocolPolicy.HTTPS_ONLY,
      })
      const nextjs = new NextjsSite(stack, "nextjs", {
        path: "nextjs",
        environment: {
          NEXT_PUBLIC_WS_URL: websocket.url,
        },
        customDomain: app.stage === "prod" ? {
          domainName: "orderflowreplay.com",
          domainAlias: "www.orderflowreplay.com",
        }: undefined,
        
        cdk: {
          distribution: {
            additionalBehaviors: {
              "/js/script.tagged-events.js": {
                origin: plausibleOrigin,
                viewerProtocolPolicy: ViewerProtocolPolicy.HTTPS_ONLY,
              },
              "/plausible/event": {
                functionAssociations: [
                  {
                    function: cfFunction,
                    eventType: cloudfront.FunctionEventType.VIEWER_REQUEST,
                  },
                ],
                origin: plausibleOrigin,
                originRequestPolicy: new OriginRequestPolicy(
                  stack,
                  "Managed-UserAgentRefererHeaders"
                ),
                allowedMethods: AllowedMethods.ALLOW_ALL,
                viewerProtocolPolicy: ViewerProtocolPolicy.HTTPS_ONLY,
              },
            },
          },
        },
      })

      stack.addOutputs({
        Nextjs: nextjs.url,
      })
    })
  },
} satisfies SSTConfig

```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

This file contains configuration settings for the project or tools.

## Code Analysis

### Imports and Dependencies

This file imports:
- `aws-cdk-lib/aws-cloudfront-origins`
- `./websocketStack`
- `sst/constructs`
- `sst`
- `aws-cdk-lib/aws-cloudfront`

### Functions and Methods

Functions defined:
- `handler()`
- `Site()`

### Types and Interfaces

No type definitions detected.

## Detailed Walkthrough

This file contains 86 lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports.

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

This code handles WebSocket connections, which are performance-critical for real-time data streaming.

## Security Notes

Security considerations:
- ℹ️ Accesses environment variables - ensure sensitive data is protected

## Related Files

- Files in `./`
- `./websocketStack` (relative import)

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
