#!/usr/bin/env python3
"""
Generate folder-level documentation (index.md, doc.md, sub.md)
"""

import os
import json
import glob
from pathlib import Path
from collections import defaultdict

def get_folder_description(folder_path):
    """Get contextual description for a folder"""
    descriptions = {
        'docs': 'Root documentation directory containing all generated documentation for the DOM Replay project',
        'docs/root': 'Documentation for root-level repository files including configuration, README, and license',
        'docs/nextjs': 'Documentation for the Next.js frontend application',
        'docs/nextjs/app': 'Next.js App Router directory containing pages and layouts',
        'docs/nextjs/app/[symbol]': 'Dynamic route for displaying depth-of-market data for specific financial symbols',
        'docs/nextjs/app/[symbol]/hooks': 'Custom React hooks for WebSocket connections and DOM scrolling functionality',
        'docs/nextjs/app/[symbol]/utils': 'Utility functions for finding highest and lowest values in the order book',
        'docs/nextjs/app/[symbol]/priceRow': 'React components for rendering price rows in the depth-of-market display',
        'docs/nextjs/app/[symbol]/reducer': 'Redux-style reducers for managing trading state, orders, and depth updates',
        'docs/nextjs/components': 'Shared React components used across the application',
        'docs/nextjs/components/ui': 'Reusable UI components (buttons, dialogs, inputs, etc.) from shadcn/ui library',
        'docs/nextjs/lib': 'Utility libraries and helper functions',
        'docs/nextjs/public': 'Static assets served publicly (favicons, images, manifests)',
        'docs/websocket': 'Documentation for the Rust WebSocket server',
        'docs/websocket/src': 'Rust source code for WebSocket server implementation',
        'docs/websocket/src/handle_default': 'WebSocket message handlers for fetching and sending market data',
        'docs/local_helpers': 'Local helper scripts for development and data management',
    }
    return descriptions.get(folder_path, f'Documentation for {folder_path}')

def get_folder_purpose(folder_path):
    """Get detailed purpose description for folder's doc.md"""
    purposes = {
        'docs/root': """
The root folder contains essential repository files:

- **Configuration Files**: TypeScript, ESLint, package management configs
- **Infrastructure**: SST configuration, CDK context, WebSocket stack
- **Documentation**: README with project overview and setup instructions
- **Legal**: MIT License file
- **Dependencies**: Lock files ensuring reproducible builds

These files establish the project's foundation, configuration, and documentation.
""",
        'docs/nextjs/app/[symbol]': """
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
""",
        'docs/nextjs/app/[symbol]/reducer': """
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
""",
        'docs/websocket/src': """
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
""",
    }
    return purposes.get(folder_path, f'This folder contains components and logic for {folder_path}.')

def create_index_md(folder_path):
    """Create index.md for a folder"""
    # Get all immediate children
    all_items = os.listdir(folder_path)

    # Separate directories and files
    dirs = sorted([d for d in all_items if os.path.isdir(os.path.join(folder_path, d))])
    files = sorted([f for f in all_items if os.path.isfile(os.path.join(folder_path, f))])

    # Filter for documentation files
    doc_files = [f for f in files if f.endswith('_docs.md') or f.endswith('_kw.md') or f in ['index.md', 'doc.md', 'sub.md']]

    folder_name = os.path.basename(folder_path) or 'root'

    content = f"""# {folder_name} - Index

## Overview

{get_folder_description(folder_path)}

## Subdirectories

"""

    if dirs:
        for d in dirs:
            desc = get_folder_description(os.path.join(folder_path, d))
            content += f"- **[{d}/]({d}/index.md)** - {desc}\n"
    else:
        content += "No subdirectories.\n"

    content += "\n## Files\n\n"

    if doc_files:
        # Group docs by original file
        doc_groups = defaultdict(list)
        for f in doc_files:
            if f in ['index.md', 'doc.md', 'sub.md']:
                continue
            base = f.replace('_docs.md', '').replace('_kw.md', '')
            doc_groups[base].append(f)

        for base in sorted(doc_groups.keys()):
            files_list = doc_groups[base]
            content += f"### {base}\n\n"
            for f in sorted(files_list):
                if '_docs.md' in f:
                    content += f"- [Documentation]({f})\n"
                elif '_kw.md' in f:
                    content += f"- [Keywords]({f})\n"
            content += "\n"
    else:
        content += "No documentation files in this directory.\n"

    content += "\n## Navigation\n\n"
    parent = os.path.dirname(folder_path)
    if parent and parent != 'docs':
        content += f"- [↑ Parent Directory](../index.md)\n"
    content += "- [📚 Project Documentation Root](../index.md)\n"
    content += "- [🔍 Global Keywords](../keywords.md)\n"
    content += "- [📖 Comprehensive Book](../comprehensive_book.md)\n"

    return content

def create_doc_md(folder_path):
    """Create doc.md with narrative context"""
    folder_name = os.path.basename(folder_path) or 'Documentation Root'

    content = f"""# {folder_name} - Documentation

## Purpose and Role

{get_folder_purpose(folder_path)}

## Architecture

This folder is organized to provide clear separation of concerns and maintainable code structure.

## Key Concepts

"""

    # Add folder-specific concepts
    if 'reducer' in folder_path:
        content += """
### State Management
- Immutable state updates
- Action-based state transitions
- Predictable state flow

### Trading Operations
- Order placement (bid/ask limits)
- Trade execution
- Position tracking
- Account value calculation
"""
    elif 'hook' in folder_path:
        content += """
### Custom Hooks
- Encapsulated logic
- Reusable stateful behavior
- React lifecycle integration
"""
    elif 'component' in folder_path or 'ui' in folder_path:
        content += """
### React Components
- Reusable UI elements
- Props-based configuration
- Composition patterns
"""
    elif 'websocket' in folder_path:
        content += """
### WebSocket Communication
- Real-time data streaming
- Binary protocol handling
- Connection management
"""
    else:
        content += "See individual file documentation for detailed concepts and implementation details.\n"

    content += """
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
"""

    return content

def create_sub_md(folder_path):
    """Create sub.md with merged keywords"""
    # Find all _kw.md files in this directory
    kw_files = glob.glob(os.path.join(folder_path, '*_kw.md'))

    folder_name = os.path.basename(folder_path) or 'root'

    content = f"""# {folder_name} - Merged Keywords

## Overview

This file aggregates all keywords from documentation files in the `{folder_name}` directory.

## Keyword Sources

"""

    all_keywords = defaultdict(list)

    for kw_file in sorted(kw_files):
        filename = os.path.basename(kw_file)
        original = filename.replace('_kw.md', '')
        content += f"- {original}\n"

        # Parse keywords from file
        try:
            with open(kw_file, 'r') as f:
                lines = f.readlines()
                current_keyword = None
                for line in lines:
                    if line.startswith('### '):
                        current_keyword = line.replace('### ', '').strip()
                        if current_keyword and current_keyword != '---':
                            all_keywords[current_keyword].append(original)
        except:
            pass

    content += f"\n## Aggregated Keywords ({len(all_keywords)} unique)\n\n"

    # Group by first letter
    grouped = defaultdict(list)
    for kw in sorted(all_keywords.keys()):
        first_letter = kw[0].upper() if kw else 'Other'
        grouped[first_letter].append((kw, all_keywords[kw]))

    for letter in sorted(grouped.keys()):
        content += f"## {letter}\n\n"
        for kw, sources in grouped[letter]:
            content += f"### {kw}\n"
            content += f"Found in: {', '.join(sources[:5])}"
            if len(sources) > 5:
                content += f" (+{len(sources)-5} more)"
            content += "\n\n"

    return content

def main():
    # Find all directories in docs
    folders = []
    for root, dirs, files in os.walk('docs'):
        folders.append(root)

    folders = sorted(folders)

    print(f"Generating folder documentation for {len(folders)} directories...")

    for folder in folders:
        print(f"Processing: {folder}")

        # Create index.md
        index_content = create_index_md(folder)
        with open(os.path.join(folder, 'index.md'), 'w') as f:
            f.write(index_content)
        print(f"  Created: {folder}/index.md")

        # Create doc.md
        doc_content = create_doc_md(folder)
        with open(os.path.join(folder, 'doc.md'), 'w') as f:
            f.write(doc_content)
        print(f"  Created: {folder}/doc.md")

        # Create sub.md
        sub_content = create_sub_md(folder)
        with open(os.path.join(folder, 'sub.md'), 'w') as f:
            f.write(sub_content)
        print(f"  Created: {folder}/sub.md")

    print(f"\nCompleted! Created 3 files × {len(folders)} folders = {len(folders) * 3} files")

if __name__ == '__main__':
    main()
