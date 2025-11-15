# reducer - Documentation

## Purpose and Role


Redux-style reducers manage all trading state:

**Reducer Functions:**

1. **reducer.ts**: Main reducer coordinating all actions
2. **updateInitial.ts**: Initialize market depth from WebSocket snapshot
3. **updateDepth.ts**: Update order book levels incrementally
4. **bidLimit.ts**: Place buy limit orders
5. **sellLimit.ts**: Place sell limit orders
6. **executeTrade.ts**: Execute trades and update positions

**State Structure:**
The state contains bid/ask levels, user orders, executed trades, positions, and account value. All updates are immutable following Redux principles.

**Action Flow:**
Actions are dispatched from UI components, processed by reducers, and result in new state that triggers React re-renders.


## Architecture

This folder is organized to provide clear separation of concerns and maintainable code structure.

## Key Concepts


### State Management
- Immutable state updates
- Action-based state transitions
- Predictable state flow

### Trading Operations
- Order placement (bid/ask limits)
- Trade execution
- Position tracking
- Account value calculation

## Integration Points

Files in this directory integrate with other parts of the system through imports, exports, and shared interfaces.

## Development Guidelines

When working in this directory:
1. Maintain existing code patterns
2. Follow TypeScript/Rust best practices
3. Ensure all changes are tested
4. Update documentation when adding features
5. Keep dependencies minimal and necessary

## Related Documentation

- See individual file documentation for implementation details
- Refer to the main README for project setup
- Check the comprehensive book for overall architecture
