# outage-overlap

Measure total outage time and peak simultaneous incidents.

## Quick start

Python 3.12 with the standard library. Review the source before use.
From the project root, in a Unix-like shell, run

```sh
python3 src/main.py < examples/sample.json
```

## How it works

Input is a list of integer minute intervals [start,end) with start <= end. Ignore zero-length intervals. Return total minutes covered by one or more intervals as downtime, maximum concurrent incidents as peak and merged sorted intervals as windows. Touching endpoints merge for windows but do not overlap for peak.

## Example input

```json
[
  [
    2,
    8
  ],
  [
    1,
    4
  ],
  [
    12,
    15
  ]
]
```

## Expected output

```json
{
  "downtime": 10,
  "peak": 2,
  "windows": [
    [
      1,
      8
    ],
    [
      12,
      15
    ]
  ]
}
```

## Tests

```sh
python3 -m unittest discover -s tests -v
```

The suite checks 10 cases, including malformed JSON.
Malformed JSON should exit with status 2 and leave standard output empty.

## Scope

Use the input structure above. The tool reads one document into memory.
The examples use synthetic data. Inputs outside the documented schema are unsupported.

The CLI is in `src/main.py`. The calculation is in `src/tool.py`.
AI-assisted implementation generated through ASTAFOFO Forge.
