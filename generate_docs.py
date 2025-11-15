#!/usr/bin/env python3
"""
Comprehensive Documentation Generator for DOM Replay Repository
Generates detailed _docs.md and _kw.md files for all source files
"""

import os
import json
import re
import hashlib
from pathlib import Path
from datetime import datetime
from collections import defaultdict

class DocumentationGenerator:
    def __init__(self, manifest_path='docs/file_manifest.json'):
        with open(manifest_path, 'r') as f:
            self.manifest = json.load(f)
        self.progress = []

    def get_file_category(self, filepath, extension):
        """Categorize file for appropriate documentation depth"""
        if extension in ['.md', '.txt']:
            return 'documentation'
        elif extension in ['.json', '.yaml', '.toml']:
            return 'configuration'
        elif extension in ['.ts', '.tsx', '.rs']:
            return 'source_code'
        elif extension in ['.css']:
            return 'stylesheet'
        elif extension in ['.py']:
            return 'script'
        elif extension in ['.mjs', '.js']:
            return 'javascript'
        elif extension in ['.lock']:
            return 'lockfile'
        elif extension in ['.ico', '.png', '.webmanifest']:
            return 'asset'
        else:
            return 'other'

    def read_file_safe(self, filepath):
        """Safely read file content"""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except:
            return None

    def extract_imports(self, content, extension):
        """Extract imports/dependencies from file"""
        imports = []
        if extension in ['.ts', '.tsx', '.js', '.jsx', '.mjs']:
            # TypeScript/JavaScript imports
            patterns = [
                r'import\s+.*?\s+from\s+[\'"](.+?)[\'"]',
                r'require\([\'"](.+?)[\'"]\)',
                r'import\([\'"](.+?)[\'"]\)'
            ]
            for pattern in patterns:
                imports.extend(re.findall(pattern, content))
        elif extension == '.rs':
            # Rust imports
            imports.extend(re.findall(r'use\s+([^;]+)', content))
        elif extension == '.py':
            # Python imports
            imports.extend(re.findall(r'(?:from|import)\s+(\S+)', content))
        return list(set(imports))

    def extract_functions(self, content, extension):
        """Extract function/component definitions"""
        functions = []
        if extension in ['.ts', '.tsx', '.js', '.jsx', '.mjs']:
            # Functions and arrow functions
            patterns = [
                r'function\s+(\w+)',
                r'const\s+(\w+)\s*=\s*(?:async\s*)?\(',
                r'export\s+(?:default\s+)?function\s+(\w+)',
                r'(\w+)\s*:\s*\([^)]*\)\s*=>',
            ]
            for pattern in patterns:
                functions.extend(re.findall(pattern, content))
        elif extension == '.rs':
            # Rust functions
            functions.extend(re.findall(r'fn\s+(\w+)', content))
        elif extension == '.py':
            # Python functions
            functions.extend(re.findall(r'def\s+(\w+)', content))
        return list(set(functions))

    def extract_types_interfaces(self, content, extension):
        """Extract type definitions and interfaces"""
        types = []
        if extension in ['.ts', '.tsx']:
            patterns = [
                r'interface\s+(\w+)',
                r'type\s+(\w+)\s*=',
                r'class\s+(\w+)',
                r'enum\s+(\w+)',
            ]
            for pattern in patterns:
                types.extend(re.findall(pattern, content))
        elif extension == '.rs':
            patterns = [
                r'struct\s+(\w+)',
                r'enum\s+(\w+)',
                r'trait\s+(\w+)',
                r'type\s+(\w+)\s*=',
            ]
            for pattern in patterns:
                types.extend(re.findall(pattern, content))
        return list(set(types))

    def extract_keywords(self, content, file_info):
        """Extract meaningful keywords from content"""
        keywords = set()

        # Add filename without extension
        keywords.add(Path(file_info['name']).stem)

        # Extract capitalized words (likely important terms)
        keywords.update(re.findall(r'\b[A-Z][a-z]+(?:[A-Z][a-z]+)*\b', content))

        # Extract CONSTANT_NAMES
        keywords.update(re.findall(r'\b[A-Z_]{3,}\b', content))

        # Extract camelCase and PascalCase identifiers
        keywords.update(re.findall(r'\b[a-z]+[A-Z]\w+\b', content))
        keywords.update(re.findall(r'\b[A-Z][a-z]+(?:[A-Z][a-z]+)+\b', content))

        return sorted(list(keywords))[:100]  # Limit to top 100

    def generate_file_path(self, original_path):
        """Generate documentation path from original file path"""
        # Remove leading ./
        path = original_path[2:] if original_path.startswith('./') else original_path

        # Handle root files
        if '/' not in path:
            return f'docs/root/{Path(path).name}'

        # Handle nested files
        dir_part = str(Path(path).parent)
        file_part = Path(path).name
        return f'docs/{dir_part}/{file_part}'

    def generate_documentation(self, file_info):
        """Generate comprehensive documentation for a file"""
        if file_info.get('is_binary') or file_info.get('error'):
            return self.generate_binary_docs(file_info)

        filepath = file_info['path']
        content = self.read_file_safe(filepath)
        if content is None:
            return None

        extension = file_info['extension']
        category = self.get_file_category(filepath, extension)

        if category == 'lockfile':
            return self.generate_lockfile_docs(file_info, content)
        elif category == 'source_code':
            return self.generate_source_docs(file_info, content)
        elif category == 'configuration':
            return self.generate_config_docs(file_info, content)
        else:
            return self.generate_generic_docs(file_info, content)

    def generate_binary_docs(self, file_info):
        """Generate documentation for binary files"""
        return f"""# {file_info['name']} - Binary File Documentation

## File Metadata

**File Path:** `{file_info['path']}`
**File Name:** {file_info['name']}
**File Size:** {file_info['size']:,} bytes
**File Type:** Binary File
**Extension:** {file_info['extension']}
**SHA256:** `{file_info['sha256']}`

## Description

This is a binary file that cannot be displayed as text. Binary files in this repository include:
- Image assets (PNG, ICO)
- Compiled binaries
- Compressed archives

## Usage

This file is used as a static asset in the project and is served directly to users or used during build processes.

## Related Files

This file may be referenced by:
- HTML files
- CSS files
- Build configuration
- Web manifests
"""

    def generate_lockfile_docs(self, file_info, content):
        """Generate abbreviated documentation for lock files"""
        lines = content.split('\n')
        preview = '\n'.join(lines[:50])

        return f"""# {file_info['name']} - Lock File Documentation

## File Metadata

**File Path:** `{file_info['path']}`
**File Name:** {file_info['name']}
**File Size:** {file_info['size']:,} bytes
**Lines:** {file_info['lines']:,}
**Extension:** {file_info['extension']}
**SHA256:** `{file_info['sha256']}`
**Generated:** Yes (automatically generated by package manager)

## Purpose

This is an automatically generated lock file that ensures reproducible installations of dependencies. It should not be manually edited.

## Source Preview (First 50 lines)

```
{preview}
...
(Truncated - {file_info['lines']:,} total lines)
```

## Characteristics

- **Automatically Generated:** This file is created and updated by the package manager
- **Version Locking:** Locks exact versions of all dependencies and sub-dependencies
- **Reproducibility:** Ensures consistent installations across different environments
- **Should Not Edit:** Manual changes will be overwritten

## Dependencies Count

This lock file contains {file_info['lines']:,} lines defining precise dependency versions.

## Related Files

- package.json (defines top-level dependencies)
- Cargo.toml (Rust projects)
- Build and CI/CD systems
"""

    def generate_config_docs(self, file_info, content):
        """Generate documentation for configuration files"""
        return f"""# {file_info['name']} - Configuration File Documentation

## File Metadata

**File Path:** `{file_info['path']}`
**File Name:** {file_info['name']}
**File Size:** {file_info['size']:,} bytes
**Lines:** {file_info['lines']}
**Extension:** {file_info['extension']}
**SHA256:** `{file_info['sha256']}`

## Complete Source

```{self.get_language_tag(file_info['extension'])}
{content}
```

## Purpose and Role

This configuration file defines settings and parameters for the project or specific tools.

## Key Configurations

{self.analyze_config(content, file_info['extension'])}

## Usage

This file is read by build tools, package managers, or runtime systems to configure behavior.

## Related Files

Configuration files often work together with:
- Source code that reads these settings
- Other configuration files in the project
- Build and deployment scripts
"""

    def generate_source_docs(self, file_info, content):
        """Generate comprehensive documentation for source code files"""
        extension = file_info['extension']
        imports = self.extract_imports(content, extension)
        functions = self.extract_functions(content, extension)
        types = self.extract_types_interfaces(content, extension)

        return f"""# {file_info['name']} - Source Code Documentation

## File Metadata

**File Path:** `{file_info['path']}`
**File Name:** {file_info['name']}
**File Size:** {file_info['size']:,} bytes
**Lines of Code:** {file_info['lines']}
**Language:** {self.get_language(extension)}
**Extension:** {file_info['extension']}
**SHA256:** `{file_info['sha256']}`

## Complete Source Code

```{self.get_language_tag(extension)}
{content}
```

## High-Level Overview

This module is part of the DOM Replay project, which provides depth-of-market visualization and replay functionality for financial instruments.

### Purpose

{self.infer_purpose(file_info['path'], file_info['name'], content)}

## Code Analysis

### Imports and Dependencies

{self.format_imports(imports)}

### Functions and Methods

{self.format_functions(functions)}

### Types and Interfaces

{self.format_types(types)}

## Detailed Walkthrough

{self.generate_code_walkthrough(content, extension)}

## Usage Examples

This code is used as part of the larger DOM Replay application. It integrates with other modules to provide complete functionality.

## Performance Considerations

{self.analyze_performance(content, extension)}

## Security Notes

{self.analyze_security(content, extension)}

## Related Files

{self.find_related_files(file_info['path'], imports)}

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
"""

    def generate_generic_docs(self, file_info, content):
        """Generate documentation for other file types"""
        return f"""# {file_info['name']} - Documentation

## File Metadata

**File Path:** `{file_info['path']}`
**File Name:** {file_info['name']}
**File Size:** {file_info['size']:,} bytes
**Lines:** {file_info['lines']}
**Extension:** {file_info['extension']}
**SHA256:** `{file_info['sha256']}`

## Complete Content

```{self.get_language_tag(file_info['extension'])}
{content}
```

## Purpose

{self.infer_purpose(file_info['path'], file_info['name'], content)}

## Analysis

{self.generic_analysis(content, file_info)}

## Related Files

Files in the same directory or that reference this file.
"""

    def generate_keywords_file(self, file_info, content):
        """Generate keywords markdown file"""
        if content is None:
            return "# Keywords\n\nBinary file - no keywords extracted"

        keywords = self.extract_keywords(content, file_info)
        imports = self.extract_imports(content, file_info['extension'])
        functions = self.extract_functions(content, file_info['extension'])
        types = self.extract_types_interfaces(content, file_info['extension'])

        kw_content = f"# {file_info['name']} - Keywords and Identifiers\n\n"

        all_keywords = {}

        # Add functions
        for func in functions:
            all_keywords[func] = f"Function or method defined in this file"

        # Add types
        for type_name in types:
            all_keywords[type_name] = f"Type, interface, or class definition"

        # Add imports
        for imp in imports[:20]:  # Limit imports
            all_keywords[imp] = f"External dependency imported by this file"

        # Add extracted keywords
        for kw in keywords[:50]:  # Limit keywords
            if kw not in all_keywords:
                all_keywords[kw] = f"Identifier or term used in this file"

        # Group by first letter
        grouped = defaultdict(list)
        for kw in sorted(all_keywords.keys()):
            first_letter = kw[0].upper() if kw else 'Other'
            grouped[first_letter].append((kw, all_keywords[kw]))

        # Generate markdown
        for letter in sorted(grouped.keys()):
            kw_content += f"## {letter}\n\n"
            for kw, desc in grouped[letter]:
                kw_content += f"### {kw}\n{desc}\n\n"

        kw_content += f"---\n\n**Total Keywords:** {len(all_keywords)}\n"
        return kw_content

    # Helper methods
    def get_language(self, ext):
        lang_map = {
            '.ts': 'TypeScript',
            '.tsx': 'TypeScript (React)',
            '.js': 'JavaScript',
            '.jsx': 'JavaScript (React)',
            '.mjs': 'JavaScript (ES Module)',
            '.rs': 'Rust',
            '.py': 'Python',
            '.css': 'CSS',
            '.json': 'JSON',
            '.toml': 'TOML',
            '.yaml': 'YAML',
        }
        return lang_map.get(ext, 'Unknown')

    def get_language_tag(self, ext):
        tag_map = {
            '.ts': 'typescript',
            '.tsx': 'typescript',
            '.js': 'javascript',
            '.jsx': 'javascript',
            '.mjs': 'javascript',
            '.rs': 'rust',
            '.py': 'python',
            '.css': 'css',
            '.json': 'json',
            '.toml': 'toml',
            '.yaml': 'yaml',
            '.md': 'markdown',
        }
        return tag_map.get(ext, '')

    def infer_purpose(self, path, name, content):
        """Infer file purpose from path and content"""
        if 'reducer' in path:
            return "This file implements reducer logic for state management, handling actions and updating application state."
        elif 'component' in path.lower() or '/ui/' in path:
            return "This file defines a React UI component used in the user interface."
        elif 'hook' in path:
            return "This file implements a custom React hook for shared logic and state management."
        elif 'util' in path:
            return "This file provides utility functions used throughout the application."
        elif 'type' in name.lower():
            return "This file contains TypeScript type definitions and interfaces."
        elif 'config' in name.lower():
            return "This file contains configuration settings for the project or tools."
        elif name == 'main.rs':
            return "This is the main entry point for the Rust application."
        elif name == 'lib.rs':
            return "This is the library root file for the Rust crate."
        else:
            return "This file contributes to the overall functionality of the DOM Replay project."

    def format_imports(self, imports):
        if not imports:
            return "No external imports detected."
        return "This file imports:\n" + "\n".join(f"- `{imp}`" for imp in imports[:20])

    def format_functions(self, functions):
        if not functions:
            return "No function definitions detected."
        return "Functions defined:\n" + "\n".join(f"- `{func}()`" for func in functions)

    def format_types(self, types):
        if not types:
            return "No type definitions detected."
        return "Types defined:\n" + "\n".join(f"- `{t}`" for t in types)

    def generate_code_walkthrough(self, content, extension):
        lines = content.split('\n')
        if len(lines) <= 10:
            return "This file is concise. See the complete source code above for full details."
        else:
            return f"This file contains {len(lines)} lines of code implementing the functionality described above. Key sections include imports, type definitions, logic implementation, and exports."

    def analyze_performance(self, content, extension):
        if 'websocket' in content.lower() or 'ws' in content.lower():
            return "This code handles WebSocket connections, which are performance-critical for real-time data streaming."
        elif 'reduce' in content.lower():
            return "This code uses reducer patterns for state management, providing predictable and efficient state updates."
        else:
            return "Standard performance characteristics for this type of module."

    def analyze_security(self, content, extension):
        issues = []
        if 'eval(' in content:
            issues.append("⚠️ Uses `eval()` which can be a security risk")
        if 'dangerouslySetInnerHTML' in content:
            issues.append("⚠️ Uses `dangerouslySetInnerHTML` - ensure content is sanitized")
        if 'process.env' in content:
            issues.append("ℹ️ Accesses environment variables - ensure sensitive data is protected")

        if issues:
            return "Security considerations:\n" + "\n".join(f"- {issue}" for issue in issues)
        else:
            return "No obvious security concerns detected. Follow general secure coding practices."

    def find_related_files(self, filepath, imports):
        related = []
        dir_name = os.path.dirname(filepath)
        related.append(f"- Files in `{dir_name}/`")
        for imp in imports[:5]:
            if imp.startswith('.'):
                related.append(f"- `{imp}` (relative import)")
        return "\n".join(related) if related else "Related files determined by imports and directory structure."

    def analyze_config(self, content, extension):
        if extension == '.json':
            try:
                data = json.loads(content)
                keys = list(data.keys())
                return "Configuration keys:\n" + "\n".join(f"- `{k}`" for k in keys[:20])
            except:
                return "JSON configuration file"
        else:
            return "Configuration settings defined in this file"

    def generic_analysis(self, content, file_info):
        word_count = len(content.split())
        return f"This file contains {word_count} words across {file_info['lines']} lines."

def main():
    print("Starting documentation generation...")
    gen = DocumentationGenerator()

    files_processed = 0
    docs_created = 0

    for file_info in gen.manifest['files']:
        # Skip binary files, docs, and generated scripts
        if (file_info.get('is_binary') or
            file_info['path'].startswith('./docs/') or
            'repo_book_gen.py' in file_info['path'] or
            'generate_docs.py' in file_info['path']):
            continue

        print(f"Processing: {file_info['path']}")

        # Generate documentation
        docs = gen.generate_documentation(file_info)
        if docs:
            # Determine output path
            doc_path = gen.generate_file_path(file_info['path'])
            doc_file = f"{doc_path}_docs.md"

            # Ensure directory exists
            os.makedirs(os.path.dirname(doc_file), exist_ok=True)

            # Write documentation
            with open(doc_file, 'w') as f:
                f.write(docs)
            docs_created += 1
            print(f"  Created: {doc_file}")

            # Generate keywords
            content = gen.read_file_safe(file_info['path'])
            keywords = gen.generate_keywords_file(file_info, content)
            kw_file = f"{doc_path}_kw.md"
            with open(kw_file, 'w') as f:
                f.write(keywords)
            docs_created += 1
            print(f"  Created: {kw_file}")

        files_processed += 1

    print(f"\nCompleted!")
    print(f"Files processed: {files_processed}")
    print(f"Documentation files created: {docs_created}")

if __name__ == '__main__':
    main()
