# Interaction Review · worked examples

- [A retry that sends twice](#a-retry-that-sends-twice)
- [A notice nobody saw](#a-notice-nobody-saw)
- [A confirmation worth keeping](#a-confirmation-worth-keeping)
- [A flow that needs no more probing](#a-flow-that-needs-no-more-probing)

## A retry that sends twice

A message shows “Couldn't send” with Try again. The reviewer presses it and the message appears. That looks like recovery. Inspect the recipient. If the first attempt arrived and only its reply was lost, the recipient now has two copies. Compare that with a failure before anything left the device, where trying again is harmless. Report the lost reply as the condition. A service that recognizes the repeated message and keeps one copy already resolves the concern.

## A notice nobody saw

An export finishes while the person works in another window. A notice appears for four seconds. The file exists, so the operation succeeded. Return after the notice has gone and try to learn the result from the original page. If the page still says “Preparing”, report the missing route to the outcome. If it names the finished file and its location, the brief notice is only a convenience.

## A confirmation worth keeping

A reviewer finds the extra step before closing a shared workspace annoying and proposes removing it. Closing disconnects six people and cannot be reversed. The dialog names both facts. Preserve it unless another protection covers the same mistake. The same dialog before closing an empty personal workspace protects nothing, and removing that case is a reasonable suggestion.

## A flow that needs no more probing

A switch changes the density of a local list. The reviewer toggles it, reverses it quickly, restarts the application and finds the chosen value in place. No other person or system is involved. Simulating a lost network reply would test something the feature does not use. Accept it. If the preference later synchronizes between devices, conflicting changes become a reason to look again.
