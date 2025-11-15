# get_instruments.py - Documentation

## File Metadata

**File Path:** `./local_helpers/get_instruments.py`
**File Name:** get_instruments.py
**File Size:** 340 bytes
**Lines:** 14
**Extension:** .py
**SHA256:** `a51c7efbd300e6847839bfe902a1ebe8d57e738848453c1afaea45f7476f0245`

## Complete Content

```python
import databento as db

client = db.Historical("YOUR_API_KEY")
data = client.timeseries.get_range(
    dataset="XNAS.ITCH",
    schema="trades",
    symbols="ALL_SYMBOLS",
    start="2024-05-21T15:00",
    end="2024-05-21T15:01",
)

df = data.to_df()

print(f"{len(df):,d} trade(s) for {len(df['instrument_id'].unique()):,d} instrument(s)")
```

## Purpose

This file contributes to the overall functionality of the DOM Replay project.

## Analysis

This file contains 24 words across 14 lines.

## Related Files

Files in the same directory or that reference this file.
