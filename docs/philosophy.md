# What the collection values

**Making the collection portable does not require making it philosophically neutral.** It expresses a view of engineering while leaving language, architecture and tooling open.

## A change should earn its maintenance cost

Imagine adding a keyboard shortcut to archive a document. The menu already invokes the archive command. If the shortcut system accepts a command identifier, connecting the two may be the whole change. A second implementation would give a future correction two places to reach.

Now suppose the shortcut acts on a selection while the menu always acts on the current document. Share the archive rule and preserve the distinct ways of selecting a target. A common helper that silently picks the current document would erase a real requirement.

## Test a design with two changes

Find a correction that should reach every caller. Then find a variation that should affect only one. Trace who would edit what and which behavior could accidentally change. Use existing requirements or history to ground both questions. Thinking through a change is often enough.

## Check the premise

A test can share the implementation's mistake. A reviewer can inherit it from an explanation. Decide what would count as success, where that expectation comes from and what observation could prove it wrong. Avoid requiring one architecture when several fulfill the promise.

## Recognize completion

If a public field changes, a checked-in client generated from that field may also need updating. Finish that responsibility. Replacing the generator is a separate choice. Ask what remains owed and which answer could change the next decision. Time spent solving an optional mechanism's problems is time unavailable for the original goal.

[Read the foundation](../foundation.md) · [Sources](../research/README.md)
