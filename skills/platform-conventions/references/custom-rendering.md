# Custom rendering and system integration

A drawing engine can own pixels while a system editor owns text input. Determine whether styling or composition can deliver the intended result while keeping the platform's selection, composition and accessible text implementation.

For a custom dropdown, follow the selected item in both directions.

1. Change the selection using ordinary input. Inspect the application value, rendered label, framework node, platform value and focus.
2. Invoke selection through the supported accessibility action. Verify which item changed, what feedback appeared and where the next interaction goes.
3. Reorder or remove items and reopen the popup. Check stable identity, exposed bounds, offscreen state, dismissal and return.

A custom text editor also needs to account for text ranges, grapheme boundaries, marked text, caret geometry, candidate placement, clipboard commands, undo and synchronization between selection and exposed values. Check actual languages and scaling factors. Keep a smaller system editing surface where it fulfills the job.

If the framework reports focus on the opener while the platform reports the window, preserve both observations. Inspect adapter updates, focus routing and the exact application revision before assigning a cause. No spoken result follows from either observation alone. Compare [Windows custom automation peers](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/custom-automation-peers) and [GTK accessibility interfaces](https://docs.gtk.org/gtk4/section-accessibility.html) when working in those environments.
