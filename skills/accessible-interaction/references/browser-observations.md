# Browser observations

Recorded in Chromium 159.0.8154.6 on macOS at 1×. These are selected properties of non-ignored nodes read through the Chromium DevTools Protocol Accessibility.getFullAXTree. Each block filters by relevant roles and keeps the returned order. The flat excerpts omit parentage, many properties and other nodes. A missing property here is not a complete audit. They are browser evidence only, with no native adapter, audible speech or participant observations.

## Combined

Initial faulty grouping. Enter on the first transfer stopped Office. The apparent Details and Stop labels had no independent buttons.

```json
[
  {
    "role": "button",
    "name": "Reset"
  },
  {
    "role": "button",
    "name": "Advance 5%"
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  },
  {
    "role": "button",
    "name": "Field notes.pdf to Office · Sending · 64%"
  },
  {
    "role": "button",
    "name": "Field notes.pdf to Laptop · Sending · 25%"
  }
]
```

## Pieces

Initial fragmented treatment. Two repeated command pairs lack target names. Inspect actual tab order separately.

```json
[
  {
    "role": "button",
    "name": "Reset"
  },
  {
    "role": "button",
    "name": "Advance 5%"
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  },
  {
    "role": "progressbar",
    "name": "Progress",
    "value": 64
  },
  {
    "role": "button",
    "name": "Details"
  },
  {
    "role": "button",
    "name": "Stop"
  },
  {
    "role": "progressbar",
    "name": "Progress",
    "value": 25
  },
  {
    "role": "button",
    "name": "Details"
  },
  {
    "role": "button",
    "name": "Stop"
  }
]
```

## Grouped

Before activating Details for Office. Compare the two destination names, descriptions and progress values.

```json
[
  {
    "role": "button",
    "name": "Reset"
  },
  {
    "role": "button",
    "name": "Advance 5%"
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  },
  {
    "role": "region",
    "name": "Field notes.pdf to Office"
  },
  {
    "role": "region",
    "name": "Field notes.pdf to Laptop"
  },
  {
    "role": "progressbar",
    "name": "Progress for Field notes.pdf to Office",
    "value": 64
  },
  {
    "role": "button",
    "name": "Details for Field notes.pdf to Office",
    "desc": "Sending · 64%"
  },
  {
    "role": "button",
    "name": "Stop sending Field notes.pdf to Office",
    "desc": "Sending · 64%"
  },
  {
    "role": "progressbar",
    "name": "Progress for Field notes.pdf to Laptop",
    "value": 25
  },
  {
    "role": "button",
    "name": "Details for Field notes.pdf to Laptop",
    "desc": "Sending · 25%"
  },
  {
    "role": "button",
    "name": "Stop sending Field notes.pdf to Laptop",
    "desc": "Sending · 25%"
  }
]
```

## Stopped

After inspecting Office, advancing five points and using Space on Stop sending Field notes.pdf to Laptop. Office remained active at 69. Laptop stopped at 30.

```json
[
  {
    "role": "button",
    "name": "Reset"
  },
  {
    "role": "button",
    "name": "Advance 5%"
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  },
  {
    "role": "region",
    "name": "Field notes.pdf to Office"
  },
  {
    "role": "region",
    "name": "Field notes.pdf to Laptop"
  },
  {
    "role": "progressbar",
    "name": "Progress for Field notes.pdf to Office",
    "value": 69
  },
  {
    "role": "button",
    "name": "Details for Field notes.pdf to Office",
    "desc": "Sending · 69%"
  },
  {
    "role": "button",
    "name": "Stop sending Field notes.pdf to Office",
    "desc": "Sending · 69%"
  },
  {
    "role": "progressbar",
    "name": "Progress for Field notes.pdf to Laptop",
    "value": 30
  },
  {
    "role": "button",
    "name": "Details for Field notes.pdf to Laptop",
    "desc": "Stopped at 30%"
  },
  {
    "role": "button",
    "name": "Stop sending Field notes.pdf to Laptop",
    "desc": "Stopped at 30%",
    "disabled": true
  }
]
```

## Access

After a successful retry, displaying a practice code and reviewing a request with the tone off. Separately inspected static text for the leading zero.

```json
[
  {
    "role": "button",
    "name": "Reset"
  },
  {
    "role": "button",
    "name": "Expire code"
  },
  {
    "role": "button",
    "name": "Incoming request"
  },
  {
    "role": "button",
    "name": "Subtract one second"
  },
  {
    "role": "button",
    "name": "Add one second"
  },
  {
    "role": "button",
    "name": "Move"
  },
  {
    "role": "button",
    "name": "Discard"
  },
  {
    "role": "button",
    "name": "Undo",
    "disabled": true
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  },
  {
    "role": "button",
    "name": "Get another code"
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  },
  {
    "role": "button",
    "name": "Review request"
  },
  {
    "role": "button",
    "name": "Move marker"
  },
  {
    "role": "spinbutton",
    "name": "Seconds",
    "value": 18
  },
  {
    "role": "button",
    "name": "Save"
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  },
  {
    "role": "status",
    "name": "",
    "live": "polite"
  }
]
```

A separate static-text query found “Practice code 0 4 1 7 2 8”. After expiry the old digits were absent. This establishes text exposure only. Test the actual spoken grouping and replacement path with the supported technology.
