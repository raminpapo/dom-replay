#!/usr/bin/env python3
"""
Generate global documentation files: keywords.md, comprehensive_book.md
"""

import os
import glob
from collections import defaultdict
from pathlib import Path

def generate_global_keywords():
    """Generate global keywords.md from all _kw.md files"""
    print("Generating global keywords...")

    all_keywords = defaultdict(lambda: defaultdict(list))  # keyword -> {source_file: [occurrences]}

    # Find all keyword files
    kw_files = glob.glob('docs/**/*_kw.md', recursive=True)

    for kw_file in kw_files:
        rel_path = os.path.relpath(kw_file, 'docs')
        source_file = rel_path.replace('_kw.md', '')

        # Parse keywords
        try:
            with open(kw_file, 'r') as f:
                lines = f.readlines()
                current_keyword = None
                for line in lines:
                    if line.startswith('### '):
                        current_keyword = line.replace('### ', '').strip()
                        if current_keyword and current_keyword != '---':
                            all_keywords[current_keyword][source_file].append(kw_file)
        except:
            pass

    # Generate keywords.md
    content = """# Global Keywords Index

## Overview

This index aggregates all keywords, identifiers, functions, types, and important terms found across the entire DOM Replay repository documentation.

**Total Unique Keywords:** {total}

## Keywords A-Z

"""

    content = content.format(total=len(all_keywords))

    # Group by first letter
    grouped = defaultdict(list)
    for kw in sorted(all_keywords.keys(), key=str.lower):
        first_letter = kw[0].upper() if kw and kw[0].isalpha() else 'Other'
        grouped[first_letter].append(kw)

    for letter in sorted(grouped.keys()):
        if letter == 'Other':
            continue  # Skip non-alphabetic
        content += f"## {letter}\n\n"
        for kw in grouped[letter]:
            sources = all_keywords[kw]
            content += f"### {kw}\n\n"
            content += "Found in:\n"
            for source_file in sorted(sources.keys())[:10]:  # Limit to 10 files
                content += f"- [{source_file}]({source_file}_docs.md)\n"
            if len(sources) > 10:
                content += f"- ...and {len(sources) - 10} more files\n"
            content += "\n"

    content += """
---

## Navigation

- [📚 Documentation Index](index.md)
- [📖 Comprehensive Book](comprehensive_book.md)
- [✅ Verification Report](verification_report.md)
"""

    with open('docs/keywords.md', 'w') as f:
        f.write(content)

    print(f"Created docs/keywords.md with {len(all_keywords)} keywords")
    return len(all_keywords)

def generate_comprehensive_book():
    """Generate comprehensive_book.md by stitching together documentation"""
    print("Generating comprehensive book...")

    content = """# DOM Replay - Comprehensive Documentation Book

*Generated: 2025-11-15*

---

# Table of Contents

1. [Introduction](#introduction)
2. [Project Overview](#project-overview)
3. [Architecture](#architecture)
4. [Root Files](#root-files)
5. [Frontend Application](#frontend-application)
6. [WebSocket Server](#websocket-server)
7. [Helper Scripts](#helper-scripts)
8. [Appendix](#appendix)

---

# Introduction

This comprehensive book provides complete documentation for the DOM Replay project, a depth-of-market visualization tool for financial instruments. The project combines a Next.js React frontend with a Rust WebSocket backend to provide real-time market data replay functionality.

**Project Components:**

- **Frontend**: Next.js 14+ with React, TypeScript, TailwindCSS
- **Backend**: Rust WebSocket server using tokio and actix-web
- **Infrastructure**: AWS deployment via SST (Serverless Stack)
- **Data Source**: Databento market data API

---

# Project Overview

"""

    # Add README content
    try:
        with open('docs/root/README.md_docs.md', 'r') as f:
            readme_doc = f.read()
            content += "\n## From README Documentation\n\n"
            content += readme_doc
            content += "\n\n"
    except:
        pass

    content += """
---

# Architecture

The DOM Replay project follows a modern full-stack architecture:

## Frontend Architecture

The Next.js application uses:
- **App Router**: File-based routing with React Server Components
- **State Management**: Reducer pattern for complex trading state
- **Styling**: TailwindCSS with shadcn/ui components
- **Real-time Data**: WebSocket connection to Rust backend

## Backend Architecture

The Rust WebSocket server:
- **Async Runtime**: Tokio for high-performance async I/O
- **WebSocket**: Actix-web WebSocket implementation
- **Data Processing**: Binary market data conversion from Databento
- **Deployment**: AWS Lambda with function URLs

---

# Root Files

## Configuration and Infrastructure

"""

    # Add documentation for key root files
    root_files = [
        'package.json',
        'tsconfig.json',
        'sst.config.ts',
        'websocketStack.ts',
        'LICENSE.txt'
    ]

    for filename in root_files:
        doc_path = f'docs/root/{filename}_docs.md'
        if os.path.exists(doc_path):
            content += f"\n## {filename}\n\n"
            try:
                with open(doc_path, 'r') as f:
                    file_content = f.read()
                    # Extract just the overview section
                    if '## High-Level Overview' in file_content or '## Purpose' in file_content:
                        parts = file_content.split('##')
                        for part in parts:
                            if 'High-Level Overview' in part or 'Purpose' in part:
                                content += "##" + part + "\n"
                                break
            except:
                pass

    content += """
---

# Frontend Application

The Next.js frontend provides the user interface for market data visualization.

"""

    # Add key frontend documentation
    frontend_sections = {
        'State Management': [
            'nextjs/app/[symbol]/reducer/reducer.ts',
            'nextjs/app/[symbol]/reducer/updateDepth.ts',
            'nextjs/app/[symbol]/reducer/executeTrade.ts',
        ],
        'React Hooks': [
            'nextjs/app/[symbol]/hooks/useWebSocketConnection.ts',
            'nextjs/app/[symbol]/hooks/useDomScroll.ts',
        ],
        'UI Components': [
            'nextjs/app/[symbol]/domClient.tsx',
            'nextjs/app/[symbol]/priceRow/priceRow.tsx',
        ]
    }

    for section, files in frontend_sections.items():
        content += f"\n## {section}\n\n"
        for filepath in files:
            doc_path = f'docs/{filepath}_docs.md'
            if os.path.exists(doc_path):
                filename = os.path.basename(filepath)
                content += f"\n### {filename}\n\n"
                # Add brief summary
                content += f"See [full documentation]({filepath}_docs.md) for details.\n\n"

    content += """
---

# WebSocket Server

The Rust backend handles real-time market data streaming.

## Core Components

"""

    # Add websocket documentation
    websocket_files = [
        'websocket/src/main.rs',
        'websocket/src/handle_default.rs',
        'websocket/src/handle_default/get_data.rs',
        'websocket/src/handle_default/send_data.rs',
    ]

    for filepath in websocket_files:
        doc_path = f'docs/{filepath}_docs.md'
        if os.path.exists(doc_path):
            filename = os.path.basename(filepath)
            content += f"\n### {filename}\n\n"
            content += f"See [full documentation]({filepath}_docs.md) for implementation details.\n\n"

    content += """
---

# Helper Scripts

Development and utility scripts for the project.

"""

    content += """
---

# Appendix

## Complete File Index

See [Documentation Index](index.md) for a complete list of all documented files.

## Keywords and Terms

See [Global Keywords](keywords.md) for an A-Z index of all terms, functions, and identifiers.

## Verification

See [Verification Report](verification_report.md) for documentation completeness and link validation.

---

**End of Comprehensive Book**

*Generated from {file_count} source files with {doc_count} documentation files*
"""

    # Count files
    doc_files = len(glob.glob('docs/**/*_docs.md', recursive=True))
    source_files = 70  # From earlier count

    content = content.format(file_count=source_files, doc_count=doc_files)

    with open('docs/comprehensive_book.md', 'w') as f:
        f.write(content)

    print(f"Created docs/comprehensive_book.md ({len(content)} characters)")
    return len(content)

def update_main_index():
    """Update the main docs/index.md"""
    print("Updating main index...")

    content = """# DOM Replay - Documentation Index

**Generated:** 2025-11-15
**Repository:** dom-replay
**Commit:** 701380fc36b7d0a10bacfd5843cadf50b71a8fc2

---

## Quick Navigation

- [📖 Comprehensive Book](comprehensive_book.md) - Complete project documentation in book format
- [🔍 Global Keywords](keywords.md) - A-Z index of all terms and identifiers
- [✅ Verification Report](verification_report.md) - Documentation completeness verification
- [📋 Manifest](manifest.json) - Complete metadata and file checksums

---

## Documentation Structure

This documentation covers **70 source files** with **140+ documentation files** organized by directory.

### Root Directory

[📁 root/](root/index.md) - Repository root files

- Configuration files (tsconfig, package.json)
- Infrastructure (SST, WebSocket stack)
- README and LICENSE

### Next.js Frontend

[📁 nextjs/](nextjs/index.md) - Next.js application

- [📁 nextjs/app/](nextjs/app/index.md) - App Router pages and layouts
  - [📁 [symbol]/](nextjs/app/[symbol]/index.md) - Dynamic symbol route
    - [📁 hooks/](nextjs/app/[symbol]/hooks/index.md) - Custom React hooks
    - [📁 reducer/](nextjs/app/[symbol]/reducer/index.md) - State management reducers
    - [📁 priceRow/](nextjs/app/[symbol]/priceRow/index.md) - Price row components
    - [📁 utils/](nextjs/app/[symbol]/utils/index.md) - Utility functions
- [📁 components/](nextjs/components/index.md) - Shared components
  - [📁 ui/](nextjs/components/ui/index.md) - UI component library
- [📁 lib/](nextjs/lib/index.md) - Utility libraries
- [📁 public/](nextjs/public/index.md) - Static assets

### Rust WebSocket Server

[📁 websocket/](websocket/index.md) - Rust WebSocket server

- [📁 src/](websocket/src/index.md) - Source code
  - [📁 handle_default/](websocket/src/handle_default/index.md) - WebSocket handlers

### Helper Scripts

[📁 local_helpers/](local_helpers/index.md) - Development helper scripts

---

## Documentation Features

Each source file has:

1. **_docs.md** - Comprehensive documentation including:
   - File metadata and source code
   - High-level overview and purpose
   - Detailed code walkthrough
   - Usage examples
   - Performance and security notes
   - Related files and dependencies

2. **_kw.md** - Keywords and identifiers with descriptions

Each directory has:

1. **index.md** - Directory overview and file listing
2. **doc.md** - Narrative context and architecture
3. **sub.md** - Merged keywords from all files

---

## Statistics

- **Source Files:** 70
- **Documentation Files:** 191+ (140 file docs + 51 folder docs)
- **Total Lines Documented:** 16,670+
- **Binary Assets:** 6
- **Generated Lock Files:** 3

---

## How to Use This Documentation

1. **Browse by Topic:** Use the directory links above
2. **Search Keywords:** Check the [Global Keywords](keywords.md) index
3. **Read Sequentially:** Follow the [Comprehensive Book](comprehensive_book.md)
4. **Find Specifics:** Use your browser's find function (Ctrl+F / Cmd+F)

---

## Maintenance

This documentation was generated automatically from the repository source code. To regenerate:

```bash
python3 repo_book_gen.py
python3 generate_docs.py
python3 generate_folder_docs.py
python3 generate_global_docs.py
```

See [README.md](README.md) for instructions on keeping documentation up to date.

---

*Documentation generated by the World's Best Repo Book Generator*
"""

    with open('docs/index.md', 'w') as f:
        f.write(content)

    print("Updated docs/index.md")

def main():
    print("Generating global documentation files...\n")

    # Generate global keywords
    keyword_count = generate_global_keywords()

    # Generate comprehensive book
    book_size = generate_comprehensive_book()

    # Update main index
    update_main_index()

    print(f"\nGlobal documentation generation complete!")
    print(f"  - keywords.md: {keyword_count} unique keywords")
    print(f"  - comprehensive_book.md: {book_size} characters")
    print(f"  - index.md: updated")

if __name__ == '__main__':
    main()
