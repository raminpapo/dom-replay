# src - Documentation

## Purpose and Role


The WebSocket server, written in Rust, handles:

**Core Functionality:**
- Accepting WebSocket connections from the Next.js frontend
- Fetching historical market data from Databento API
- Streaming market depth updates to connected clients
- Converting binary market data to JSON
- Managing connection lifecycle and errors

**Architecture:**
- `main.rs`: Entry point, sets up WebSocket server
- `lib.rs`: Library exports and module definitions
- `handle_default.rs`: WebSocket connection handler
- `utils.rs`: Utility functions for data processing
- `handle_default/`: Submodules for getting and sending data

**Performance:**
Rust provides high performance and low latency critical for real-time market data streaming.


## Architecture

This folder is organized to provide clear separation of concerns and maintainable code structure.

## Key Concepts


### WebSocket Communication
- Real-time data streaming
- Binary protocol handling
- Connection management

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
