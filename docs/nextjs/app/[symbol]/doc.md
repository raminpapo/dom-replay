# [symbol] - Documentation

## Purpose and Role


This directory implements the core trading UI for depth-of-market visualization:

**Key Components:**
- `page.tsx`: Main page wrapper for the symbol route
- `domClient.tsx`: Client-side depth-of-market component with state management
- `dom.tsx`: Server-side wrapper for the DOM component
- `modal.tsx`: Modal dialog for instrument/time selection
- `instrumentBox.tsx`: Instrument selector component
- `accountValue.tsx`: Account balance display

**State Management:**
The reducer pattern manages complex trading state including:
- Order book depth on bid and ask sides
- Limit orders placed by the user
- Trade execution and position tracking
- Real-time updates from WebSocket data

**Data Flow:**
1. WebSocket connection established (via hooks)
2. Market data streamed from Rust backend
3. Reducers update state immutably
4. React components re-render with new data
5. Price rows display current market depth


## Architecture

This folder is organized to provide clear separation of concerns and maintainable code structure.

## Key Concepts

See individual file documentation for detailed concepts and implementation details.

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
