#!/usr/bin/env python3
"""
World's Best Repo Book Generator - File Classifier and Metadata Collector
Scans repository and classifies files for documentation generation
"""

import os
import json
import hashlib
import mimetypes
from pathlib import Path
from datetime import datetime

# Binary file extensions
BINARY_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.ico', '.pdf', '.zip',
                     '.tar', '.gz', '.bz2', '.exe', '.dll', '.so', '.dylib',
                     '.woff', '.woff2', '.ttf', '.eot', '.mp4', '.mp3', '.avi'}

# Large lock files and generated files
GENERATED_FILES = {'pnpm-lock.yaml', 'package-lock.json', 'Cargo.lock', 'yarn.lock'}

def is_binary_file(filepath):
    """Check if file is likely binary"""
    ext = Path(filepath).suffix.lower()
    if ext in BINARY_EXTENSIONS:
        return True

    # Try reading first 8KB to check for null bytes
    try:
        with open(filepath, 'rb') as f:
            chunk = f.read(8192)
            if b'\x00' in chunk:
                return True
    except:
        return True
    return False

def get_file_info(filepath):
    """Get comprehensive file metadata"""
    try:
        stats = os.stat(filepath)
        with open(filepath, 'rb') as f:
            content = f.read()
            file_hash = hashlib.sha256(content).hexdigest()

        is_binary = is_binary_file(filepath)
        is_generated = Path(filepath).name in GENERATED_FILES

        # Count lines for text files
        lines = 0
        if not is_binary:
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = sum(1 for _ in f)
            except:
                lines = -1

        return {
            'path': filepath,
            'name': Path(filepath).name,
            'size': stats.st_size,
            'sha256': file_hash,
            'is_binary': is_binary,
            'is_generated': is_generated,
            'lines': lines,
            'extension': Path(filepath).suffix,
            'modified': datetime.fromtimestamp(stats.st_mtime).isoformat()
        }
    except Exception as e:
        return {
            'path': filepath,
            'error': str(e),
            'readable': False
        }

def scan_repository(root_path='.'):
    """Scan and classify all repository files"""
    files = []
    excluded_paths = {'.git', 'node_modules', 'docs', '__pycache__', 'target', 'dist', 'build'}

    for root, dirs, filenames in os.walk(root_path):
        # Remove excluded directories
        dirs[:] = [d for d in dirs if d not in excluded_paths]

        for filename in filenames:
            filepath = os.path.join(root, filename)
            # Convert to relative path
            rel_path = os.path.relpath(filepath, root_path)
            info = get_file_info(filepath)
            files.append(info)

    return files

def generate_file_manifest(files):
    """Generate complete file manifest"""
    manifest = {
        'generator_version': '1.0.0',
        'generated_at': datetime.now().isoformat(),
        'repo_source': 'http://local_proxy@127.0.0.1:46680/git/raminpapo/dom-replay',
        'commit_sha': '701380fc36b7d0a10bacfd5843cadf50b71a8fc2',
        'commit_date': '2024-08-07 21:17:11 +0000',
        'total_files': len(files),
        'files': files,
        'summary': {
            'text_files': sum(1 for f in files if not f.get('is_binary', False) and 'error' not in f),
            'binary_files': sum(1 for f in files if f.get('is_binary', False)),
            'generated_files': sum(1 for f in files if f.get('is_generated', False)),
            'errors': sum(1 for f in files if 'error' in f),
            'total_size_bytes': sum(f.get('size', 0) for f in files if 'size' in f),
            'total_lines': sum(f.get('lines', 0) for f in files if f.get('lines', 0) > 0)
        }
    }
    return manifest

if __name__ == '__main__':
    print("Scanning repository...")
    files = scan_repository('.')

    print(f"Found {len(files)} files")

    # Generate manifest
    manifest = generate_file_manifest(files)

    # Save to docs directory
    os.makedirs('docs', exist_ok=True)
    with open('docs/file_manifest.json', 'w') as f:
        json.dump(manifest, f, indent=2)

    print(f"\nSummary:")
    print(f"  Text files: {manifest['summary']['text_files']}")
    print(f"  Binary files: {manifest['summary']['binary_files']}")
    print(f"  Generated files: {manifest['summary']['generated_files']}")
    print(f"  Total lines: {manifest['summary']['total_lines']}")
    print(f"  Total size: {manifest['summary']['total_size_bytes']:,} bytes")
    print(f"\nManifest saved to docs/file_manifest.json")
