# Browser observations

Recorded in Chromium 159.0.8154.6 on macOS at 1×. These are selected properties of non-ignored nodes read through the Chromium DevTools Protocol Accessibility.getFullAXTree. Each block filters by relevant roles and keeps the returned order. The flat excerpts omit parentage, many properties and other nodes. A missing property here is not a complete audit. They are browser evidence only, with no native adapter, audible speech or participant observations.

## Local

Office pending in local rows. Folder already changed to Pictures.

```json
[
  {
    "role": "checkbox",
    "name": "Ask before receiving",
    "checked": "true"
  },
  {
    "role": "checkbox",
    "name": "Always allow Office",
    "desc": "Files from Office can arrive even while you are away.",
    "disabled": true,
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "Show notifications",
    "desc": "System settings currently prevent notifications.",
    "disabled": true,
    "checked": "false"
  }
]
```

## Universal

Same pending state. Notice the missing programmatic explanation on Office and notifications.

```json
[
  {
    "role": "checkbox",
    "name": "Ask before receiving",
    "checked": "true"
  },
  {
    "role": "checkbox",
    "name": "Always allow Office",
    "disabled": true,
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "Show notifications",
    "disabled": true,
    "checked": "false"
  }
]
```

## Composed

Same pending state, with associated explanations restored.

```json
[
  {
    "role": "checkbox",
    "name": "Ask before receiving",
    "checked": "true"
  },
  {
    "role": "checkbox",
    "name": "Always allow Office",
    "desc": "Files from Office can arrive even while you are away.",
    "disabled": true,
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "Show notifications",
    "desc": "System settings currently prevent notifications.",
    "disabled": true,
    "checked": "false"
  }
]
```

## Direct Sound

Notifications off. The sound preference remains checked, unavailable and explained.

```json
[
  {
    "role": "checkbox",
    "name": "Managed by administrator",
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "Show transfer notifications",
    "desc": "Show a notice when a transfer finishes.",
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "Play a sound",
    "desc": "Turn on transfer notifications to use sound.",
    "disabled": true,
    "checked": "true"
  }
]
```

## Layered Sound

Same condition as the direct version. Compare the exposed state.

```json
[
  {
    "role": "checkbox",
    "name": "Managed by administrator",
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "Show transfer notifications",
    "desc": "Show a notice when a transfer finishes.",
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "Play a sound",
    "desc": "Turn on transfer notifications to use sound.",
    "disabled": true,
    "checked": "true"
  }
]
```

## Stripped

After a refused change. The two unnamed checkboxes still appear available.

```json
[
  {
    "role": "checkbox",
    "name": "Managed by administrator",
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "",
    "checked": "false"
  },
  {
    "role": "checkbox",
    "name": "",
    "checked": "true"
  }
]
```
