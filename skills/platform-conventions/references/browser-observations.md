# Browser observations

Recorded in Chromium 159.0.8154.6 on macOS at 1×. These are selected properties of non-ignored nodes read through the Chromium DevTools Protocol Accessibility.getFullAXTree. Each block filters by relevant roles and keeps the returned order. The flat excerpts omit parentage, many properties and other nodes. A missing property here is not a complete audit. They are browser evidence only, with no native adapter, audible speech or participant observations.

## Editing

Initial fields and destinations. Both links appear despite different keyboard behavior. All three textboxes expose the same value.

```json
[
  {
    "role": "textbox",
    "name": "A　Browser field",
    "value": "Marsh at dawn"
  },
  {
    "role": "textbox",
    "name": "B　Drawn imitation · intentionally incomplete",
    "value": "Marsh at dawn"
  },
  {
    "role": "textbox",
    "name": "C　Adapted browser field",
    "value": "Marsh at dawn"
  },
  {
    "role": "link",
    "name": "Recordings"
  },
  {
    "role": "link",
    "name": "Recordings"
  }
]
```
