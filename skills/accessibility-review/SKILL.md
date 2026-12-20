---
name: accessibility-review
description: Review what evidence shows that people can complete a task through the supported accessible routes. Use when checking keyboard, screen reader, zoom or contrast support, judging an audit result or deciding what an accessibility claim can honestly say.
---

# Accessibility Review

Establish which tasks, people and environments the product supports, then examine whether the accessible experience works there. Match each conclusion to evidence that could have shown it to be false.

A clean automated report answers the questions its rules ask. Someone can still be unable to finish the task.

## Set the claim and its scope

Determine what the review must support. “This dialog can be completed by keyboard”, “this release introduces no new barriers” and “the product conforms to WCAG 2.2 AA” need very different examinations. Conformance applies to whole pages and complete processes. A checked component cannot establish it for the flow around it.

Find the applicable requirement, platform, browser and assistive technology from the project's own commitments. Where none are recorded, state the ones you used. Distinguish a requirement from advice and from a practice you prefer.

Choose complete tasks. Include the ordinary result, one mistake and its correction. A page can pass at rest and fail after the first action.

## Know what each kind of evidence shows

| Evidence | It can show | It leaves open |
| --- | --- | --- |
| Reading the source | A missing label, a removed focus outline | What the running page exposes |
| Automated rules | Many missing or invalid properties | Whether a name is true or a task can be finished |
| Accessibility tree | The role, name and state exposed now | Changes after input, speech output |
| Keyboard and zoom use | Reach, order, focus, clipping | Assistive technology behavior |
| Screen reader or voice control use | One combination as operated by the reviewer | How people who rely on it experience the task |
| Sessions with disabled people | Difficulty and success in real use | Untested tasks and conformance |

Use the cheapest evidence that can settle the question. A missing name can be proved from the tree. “The announcement is understandable” needs the actual speech and someone to judge it.

Each row can find what the row above missed. A specialist audit of a prosecution service produced a list of fixes, and [fourteen colleagues](references/examples.md#an-audit-and-fourteen-colleagues) who used assistive technology then found documents they could not open. Conformance and usability also fail separately. See [a link that meets the criterion](references/examples.md#a-link-that-meets-the-criterion).

Avoid reporting an imagined experience. “A blind user would be confused” is a guess. “The button is named Remove Map.pdf and removes Audio.wav” is a finding.

## Complete the task and look again

Operate the route with the intended input. After every consequential action check where focus went, what changed in the exposed structure and how the result becomes available. Compare the exposed command with the object it affected.

Try [the file list](references/specimens.md#the-same-report-twice). Two implementations begin with identical names, roles and order. Both report no unnamed and no duplicated controls. Remove the first file. In one version the remaining buttons keep the names of the files that used to occupy their rows. The report is still clean. Pressing “Remove Map.pdf” removes Audio.wav.

That failure depends on an action and on comparing a name with an effect. A check at page load cannot find it. Mail software has [shipped the same kind of mistake](references/examples.md#the-address-that-kept-its-old-name).

Make the ordinary mistake as well. A message can be visible, correctly worded and attached to nothing. See [a visible error](references/specimens.md#a-visible-error).

## Examine the routes people use

Select what applies to the task.

- **Keyboard.** Reach and operate everything, see where focus is and leave every temporary surface. Check where focus lands after an item disappears, including the first, the last and the only one. See [the last message in the stack](references/examples.md#the-last-message-in-the-stack).
- **Names and structure.** Compare each name, state and grouping with the visible meaning and actual behavior. Navigate by headings, controls and landmarks where the environment supports them.
- **Change and status.** Determine how someone learns about errors, progress and results without looking at that part of the window.
- **Enlargement and adaptation.** Use the supported zoom, text size, contrast, color and motion settings. Combine them with keyboard use when they plausibly interact.
- **Pointer and voice.** Check target size, alternatives to dragging and hover, and whether the visible words identify the command.
- **Time, sound and memory.** Look for a limit, a cue or a fact that is available only once or in one form.

Let the product decide the emphasis. An audio tool needs a careful look at captions and visual equivalents. A static article may need its reading order and enlargement checked and little else. See [a check that does not apply](references/examples.md#a-check-that-does-not-apply).

Two passing checks can meet in a failure. [A booking form](references/specimens.md#keyboard-and-zoom-together) works by keyboard at its usual size and can be read at 400%. Use the keyboard at 400% and three of its four fields receive focus where nobody can see them.

## Investigate what a tool reports

Reproduce an automated finding in the actual interface. It may identify a real barrier, a harmless pattern or a symptom of something else. Some rules ask for human judgment instead of reporting a failure. Do not count an unanswered question as a pass. See [a warning about contrast](references/examples.md#a-warning-about-contrast).

A report can be technically right and its obvious correction can still make things worse. The GOV.UK Design System kept [an attribute the specification did not allow](references/examples.md#an-invalid-attribute-that-helped) while it found out what the attribute did for people. The research then showed that a different problem mattered more.

Adding attributes until a report becomes clean can do harm. Prefer a correction that restores a native control's own behavior. See [a silenced report](references/examples.md#a-silenced-report).

Treat surprising output from assistive technology the same way. Compare the exposed tree, a known-good control and a second supported combination where one is available. The fault might lie in the product, the framework, the browser or the technology. People meet the barrier either way. The distinction decides who can correct it and whether you can offer a way around it. See [a fault in the browser](references/examples.md#a-fault-in-the-browser).

## Report the barrier

> **Remove buttons name the wrong file after the first removal.**
>
> Remove Map.pdf with the keyboard. Focus stays on a button still named “Remove Map.pdf” in the row for Audio.wav. Pressing Space again removes Audio.wav. Nothing announces either removal.
>
> People relying on the exposed name can remove a file they meant to send. Keep each name with its current file, give focus a safe destination and make the result available as a status. Observed with Space in Chromium 159 through its accessibility tree. No screen reader was used.

Describe who is blocked by the route and the function affected, without assuming one kind of person. A stale name affects someone using speech output or voice control. A hidden focus affects someone who uses a keyboard and can see.

Cite the criterion when the claim is about conformance and you have checked that it applies. Read its exact condition. Focus Not Obscured (Minimum) fails when the focused component is *entirely* hidden. A field with a sliver showing meets it and may still be miserable to use. Report that as a weakness and keep the citation honest.

Order findings by whether the task can be completed, the harm of a mistake and how often the barrier appears. Counting violations gives a missing decorative label the same weight as an unreachable Pay button.

Expect disagreement on judgment calls, even between experienced reviewers. Record the observation so another person can reach their own conclusion. See [two auditors](references/examples.md#two-auditors).

## Conclude within the evidence

State the tasks, versions, settings and technologies examined. Name a consequential route that remains untested and what would settle it. “Keyboard completion verified. VoiceOver not examined” is useful. “Accessible” conceals the gap. See [a claim that outgrew its evidence](references/examples.md#a-claim-that-outgrew-its-evidence).

After a correction, repeat the whole task and the check that originally missed it. Confirm that the visible experience and the other routes survived. When the supported routes work and the claim matches what was examined, accept the work. A small change to a native control may need only its name, its keyboard operation and its appearance at the supported zoom.

Seek people with relevant experience when the remaining question is about their experience. Further inspection by someone who does not rely on the route cannot answer it.
