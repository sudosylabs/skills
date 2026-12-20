# Information Architecture · comparisons and exercises

Begin with a goal. Before reading the explanation, identify where you would start and how you would recover from a wrong turn. The first two boards show destinations. The last two examples implement local navigation in JavaScript. Inspect unfamiliar code before opening it. Neither exercise contacts a device or stores changes beyond the page. Use the in-page return commands. Browser history and platform Back behavior are outside these exercises.

## Name or location

Where would you change the folder for future received files?

![Four views of the same download setting cross Receiving and Advanced with Download location and Destination persistence.](../assets/location.png)

Compare A with B, then C with D. The term and current folder stay fixed across each pair. The active category changes. Compare down a column to vary the name at the same destination. A is my starting point for ordinary file exchange. A specialist application could organize all storage destinations together if that reflects how operators work.

Try “Received files” and “Download location” under Receiving. Would you expect to inspect past downloads or change where future ones go? A single category can support both tasks if the destinations remain distinguishable.

These are views after arrival. To assess discovery, begin on a neutral settings page with the categories visible and the answer hidden. Give someone the goal without naming a category. Observe wrong turns, arrival, recognition and completion separately. Showing all four answers together would give away the location.

## Where the rule lives

![Studio's global incoming rule appears inside Office in A. B shows a device approval rule and a route to global settings. C shows that destination. D shows the separate scope of an active session.](../assets/scope.png)

In A someone may try to stop Office alone and affect every computer. B keeps Office's approval rule in its details and explains why no computer can currently connect. A link leads to C. A person coming directly to Settings can also reach the global rule. Avoid independent switches that drift apart. A synchronized second control could still mislead if its scope is unclear.

D illustrates a separate connected session. Control for this session, enduring approval policy and system permission have different lifetimes and owners. Leaving the session should not silently rewrite the enduring rule. Check the system route and return in the actual product.

## Change it and return

Open [Porter request preferences](../assets/requests.html). The rule governs future requests only. A pending request stays pending. The example deliberately omits accepting or declining files.

![Office has a pending request for Storyboard.pdf. The sender and request settings are both reachable.](../assets/incoming.png)

1. Start with Storyboard.pdf. Open About Office and block future requests. Return using Incoming request. Check the sender, file and current decision. Focus should return to About Office.
2. Open Request settings. Office should be blocked and Edit suite allowed. Block Edit suite, then allow Office here. Return and inspect the original request and the command that regains focus.
3. Reopen About Office. The available action should now be Block. Revisit settings and confirm Edit suite is still blocked. Reload to reset both.

![Request settings after the first change. Office is blocked while Edit suite remains allowed.](../assets/settings.png)

![Blocking Edit suite confirms only the change for Edit suite. Both computers are blocked at this step.](../assets/edit-suite.png)

Pause after changing Edit suite in step 2. A reference to “the current request” could now suggest a request from Edit suite. The confirmation names only Edit suite. When changing Office from the pending request, check that the message identifies both Office and Storyboard.pdf.

Two pages that remember their own changes independently could pass a visit to either page alone. Changing the same rule from both directions exposes that mistake. The second computer challenges an accidental global change. In a product where blocking resolves a pending request, verify the disposition and a route to review the block instead of restoring an obsolete action.

## Rediscover the rule

Block Office from About Office again. Go back to the request and choose Return to activity. This leaves the request pending. Without opening the request, use the Settings section to allow Office again. Back should restore focus to Request settings in Activity. Review the request and verify the change through About Office.

![Activity lists Storyboard.pdf and provides a separate route to request settings.](../assets/activity.png)

In the [request exercise](../assets/requests.html), choose “Try without a pending request” in the footer to open a fresh tab. In this separate scenario Office starts blocked. Allow requests from Office without using a sender, then leave and reopen settings to verify the change. There should be no message about a pending request.

![Activity with no pending requests retains access to settings.](../assets/empty-activity.png)

The first walkthrough checks return to real work. The second removes the contextual route entirely. A shortcut available only on an incoming request would strand someone who blocked the last sender. The starting states are fixtures. Reloading does not demonstrate persistence.

## Find a transfer again

Open [Porter transfer history](../assets/history.html). Find the recipient of Opening.wav in the short list. Decide whether filters would earn their room here.

![Six completed transfers in chronological order with recipient and time.](../assets/short.png)

Switch to the longer history. Find the archive delivered to Office on 16 December. Try recipient and date without entering a filename. Open Headland.zip and use Back to results. Confirm the same three matches remain and the inspected row regains focus.

![Office and 16 December restrict sixty deliveries to three records including Headland.zip.](../assets/filtered.png)

Now look for Opening.wav without clearing the earlier restrictions. No results can be accurate for the current query while misleading for the new task. Check the active restrictions, clear them and verify all sixty entries return. Search for Opening again. You should find six records. Search for Office alone to retrieve twenty deliveries by computer.

The longer example repeats filenames across dates. Check destination and time, including in the accessible name of each result. A comparison benefits from preserving the search. An explicit “Show all deliveries” should remove it. The fictional counts illustrate retrieval decisions and establish no threshold for adding filters.

## Inspection conditions

The boards use 980 CSS pixels. Exercise captures use a 760 × 480 initial viewport and full-page capture. Try the actual paths at a narrower width and with different inputs. Captures cannot establish context restoration, real device policy, observed discoverability or usability.
