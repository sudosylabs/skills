# Desktop commands and windows

Begin with one command that can originate in more than one place. Record the active window, relevant document, focused control, selected objects and contextual target. Invoke the command, change windows and try again. Inspect which object changed. Repeat with no applicable selection. A grayed command can be appropriate but cannot enforce the underlying authorization.

## macOS

An application menu can outlive a particular window. Inspect how the active scene supplies its command target and how text editing takes precedence when appropriate. Keep a second window open with a different selection. Close the last working window separately from quitting. Determine whether an independent task owner remains, how someone reopens its surface and what a later launch reconstructs. See [Apple's Mac fundamentals](https://developer.apple.com/videos/play/wwdc2021/10062/).

## Windows

Compare toolbar invocation with a keyboard accelerator when focus is in a child editor and when a flyout is open. Check the actual scope and any handled event before introducing a second listener. A contextual command on an unselected file needs a clearly established subject. Check both the menu and the resulting file. Inspect the UI Automation action where the control is custom. See [keyboard accelerators](https://learn.microsoft.com/en-us/windows/apps/design/input/keyboard-accelerators).

## GNOME and KDE

Identify the desktop, toolkit and conventions the application supports. Compare [GNOME menu guidance](https://developer.gnome.org/hig/patterns/controls/menus.html) with the relevant [KDE navigation patterns](https://develop.kde.org/hig/layout_and_nav/). In a GNOME application examine whether a command concerns the window or an object before placing it in a primary menu. In a KDE file browser examine the relationship of visible actions, menu commands and contextual access. Check keyboard navigation and reading direction in the actual toolkit. One Linux screenshot cannot settle the behavior of another desktop.

Use [the simulated workspaces](specimens.md#resolve-the-command) to rehearse the question. Verify the supported system to settle the route.
