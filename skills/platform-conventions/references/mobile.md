# Mobile and mixed input

Consider a person reviewing a request on a phone, opening a picker and returning after the operating system has reclaimed the original view. Which operation did the result belong to? Restore the task identity before applying the selection. Check cancellation, permission changes and the lifetime of the selected resource.

## Android

Follow a list into a detail, then change the available window size. In a two-pane presentation the list may remain visible. In a compact presentation Back may return to the list. Preserve which record was opened, any current draft and the original operation. Try a deep link with no prior in-app history. Compare [Android's adaptive layouts](https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts) with the navigation model actually in use.

## iPhone and iPad

Compare a compact destination with a wider workspace. Inspect navigation titles, tool placement, dismissal, the software keyboard and a hardware keyboard. Verify selection and focus after returning from a temporary sheet. On iPad try multiple window sizes with the same pointer or keyboard. See [Apple's iPad design guidance](https://developer.apple.com/videos/play/wwdc2025/208/).

## Background work

Trace an outstanding transfer after leaving the foreground, after suspension where supported and after a fresh launch. Verify what the system actually permits for the operation. A restored progress record can describe earlier work even when no worker is currently running. If the task cannot continue, preserve an honest interruption state and a supported route back.
