---
name: explaining-software
description: Explain behavior, tradeoffs, evidence or a handoff for a particular reader. Match the depth to what they need to understand, decide or do, including questions a sentence can settle.
---

# Explaining Software

What should this reader be able to predict, decide or do next? Answer at that depth. Use the parts below that serve the question. No particular response structure is required.

[An experienced programmer joining an unfamiliar project](references/examples.md#an-experienced-programmer-joining-an-unfamiliar-domain) may need an explanation of its business rules and terminology while requiring little introduction to the programming language. Someone familiar with those rules may need help understanding how the implementation represents them.

The same export needs [different explanations for different readers](references/examples.md#one-export-for-four-readers). A user may need to know whether changing the selection affects a running export. A maintainer needs to know where that selection is captured.

## Answer the question being asked

Address the reader's question directly and establish the context necessary to understand the answer.

Match the scope of the answer to the scope of the question. A reader asking about one condition may already understand the surrounding system. Supply additional context when it resolves a relevant ambiguity, prevents a consequential misunderstanding or changes the answer. Avoid making the reader work through a broader explanation merely because the subject admits one.

Recognize when the question can be resolved with a short statement.

Suppose a reader asks whether sorting modifies the original list. If the code establishes that the result is a separate collection, one sentence may suffice.

> No. It returns a new sorted list and leaves the original list unchanged.

An explanation of sorting algorithms, memory allocation or alternative implementations would contribute little unless the reader's circumstances make those details relevant.

Include qualifications that materially affect the answer. If the returned list contains references to the original mutable objects, that distinction may matter to someone asking whether subsequent edits are independent.

When a question concerns unexpected behavior, identify the expectation or alternative outcome that makes the question meaningful.

Consider a developer's question about Git.

> Why is Git still showing changes to this file after I added it to `.gitignore`?

A description of ignore patterns, wildcards and directory matching may leave the original question unanswered.

If the file is already tracked, explain the distinction responsible for the behavior.

> Git already tracks this file. Ignore rules control which untracked files Git ordinarily considers for addition. Adding an ignore rule does not remove a file that Git already tracks.

If the tracking status has not been established, investigate it where appropriate or explain how it can be checked.

```sh
git ls-files -- path/to/file
```

Distinguish explaining the behavior from changing it. The question alone does not establish that the reader wants the file removed from tracking.

When a reader asks why an implementation was chosen, explain the reasoning behind it without assuming that the question expresses dissatisfaction.

Consider a reader asking why a queue was introduced.

Suppose the system must preserve submission order across concurrent producers. Explain how the queue serves that requirement.

> Several parts of the application can submit writes concurrently. The queue preserves their submission order and prevents overlapping writes. If the storage interface begins providing both guarantees itself, we can reconsider whether the queue is still necessary.

If the reader subsequently provides evidence that the storage interface already establishes those guarantees, examine that evidence and reconsider the decision accordingly.

[Keep related findings subordinate to the purpose of the explanation](references/examples.md#a-system-specification-that-becomes-a-defect-report). A request to understand an existing system does not automatically require a review of its defects, a redesign or an implementation proposal.

## Explain the relationship that makes the result predictable

Start with the familiar operation and introduce implementation names as they become useful. A list of components can leave the question unanswered. See [why a document moves to the top](references/examples.md#why-a-document-moves-to-the-top).

Do not make the reader reconstruct the significance of a detail that you introduced to explain something. Establish what the detail means, why it matters here and how it changes the reader's understanding of the problem.

Consider an upload interface that displays progress.

A sequence of implementation stages might describe the creation of an upload session, the transfer worker reading a file and an observer updating the interface.

To understand why the progress indicator sometimes pauses, the reader needs the relationship between those stages.

Suppose progress is calculated from the number of bytes acknowledged by the server.

> When the upload begins, the application records the file's total size. As the worker sends each chunk, the server acknowledges the data it has received.
>
> The application calculates progress using the acknowledged byte count. Reading another chunk locally does not advance the indicator until the server confirms receipt.
>
> A fast local disk and a slow connection can therefore leave the progress indicator unchanged while the worker waits for the next acknowledgment.

The reader can use this explanation to predict what happens when the connection slows down.

[A line-by-line walkthrough](references/examples.md#a-line-by-line-explanation-that-misses-the-algorithm) should preserve the connection between each important operation and the overall purpose.

When the reader needs to apply a rule elsewhere, change a fact that changes the answer. See [a permission example](references/examples.md#explaining-an-editing-rule). When they only need one outcome, give it.

Distinguish illustrative examples from observations of the actual system. Make assumptions introduced for an example apparent when they could otherwise be mistaken for project behavior.

[Use analogies](references/examples.md#an-analogy-that-implies-unsupported-guarantees) when they help the reader understand an unfamiliar relationship. Identify where the analogy stops applying if extending it would create an incorrect expectation about the software.

## Explain technical decisions and alternatives

[When comparing alternatives](references/examples.md#a-recommendation-whose-conclusion-changes-with-one-constraint), evaluate them against the same relevant criteria. Explain which differences matter under the circumstances and which have little bearing on the outcome.

Connect the choice to the problem that motivated it. If a design is easier to maintain, show a correction someone can now make once and which independent behavior remains untouched. Include the cost accepted and the condition that would change the recommendation.

Where the reader is responsible for a decision, give them enough information to exercise that responsibility. Avoid assigning them routine technical investigation or implementation choices that can reasonably be resolved within the existing task.

## Preserve accuracy while simplifying

Consider an investigation into a configuration installation procedure, adapted from Jyn's account of colliding backups.

Two applications, Atuin and Mise, each have an existing user configuration file named `config.toml` in a different directory.

Before installing replacement configurations, the setup procedure moves the existing files into a backup directory.

The backup destination is derived from the filename. Both existing files consequently receive the same backup destination.

```text
Existing Atuin configuration
    ~/.config/atuin/config.toml
                  │
                  ├──► ~/.local/config/config.toml
                  │
Existing Mise configuration
    ~/.config/mise/config.toml
```

The second backup replaces the first. Setup reports success even though one of the original configurations can no longer be recovered from its backup.

Consider the following summary.

> Setup installs both applications' configuration files at the same destination. The second installation overwrites the first.

This summary preserves several recognizable details while describing a different failure.

The affected files were existing user configurations being preserved before installation. The collision occurred while creating their backups.

A contributor following the inaccurate summary might investigate installation destinations instead of backup handling.

Preserve the sequence and the identity of the affected files.

> Setup uses only the filename when choosing where to back up an existing configuration. Atuin and Mise both use `config.toml`, so their backups share a destination. The second backup replaces the first even though setup succeeds.

The existing tests in this case also established an expectation that older backups with matching names would be replaced.

That information influences the decision about how to address the failure.

> The current tests expect older backups to be replaced. Before changing that behavior, establish whether setup should retain the latest backup separately for each original location, preserve every version or refuse operations that would cause a collision.

The investigation establishes a loss of information. It leaves the appropriate retention policy open.

Preserve this distinction when summarizing findings, rewriting issues, reporting work or preparing handoffs.

When an important relationship lacks supporting evidence, explain what remains unknown and how it affects the conclusion. Avoid supplying a plausible but unverified causal connection to make an explanation appear complete.

## Choose a useful form of explanation

A short paragraph may adequately explain a straightforward decision. A code excerpt may reveal the precise condition responsible for an outcome. A timeline may make competing operations understandable. A diagram may help a reader follow relationships among several components.

Use a [timeline for competing searches](references/examples.md#two-searches-complete-out-of-order) when order explains the outcome. Prefer concrete verbs when a general claim hides [who saves what](references/examples.md#who-saves-the-document).

Avoid imposing the same presentation structure on unrelated questions.

## Report changes and verification accurately

[Describe the scope of verification accurately](references/examples.md#a-cross-platform-implementation-report). Source inspection, compilation, automated tests, simulated interactions and execution in the intended environment establish different things.

Consider a repair involving the forwarding of a flush operation, adapted from a Django management command issue.

The application wraps an output stream. A command writes a progress message, explicitly requests that buffered output be flushed, and later writes another message.

```python
output.write("Working...")
output.flush()
output.write("OK")
```

A regression test checks whether the underlying stream's flush operation was called.

```python
assert underlying_flush.called
```

Consider two simplified implementations.

```python
def write(self, text):
    self.stream.write(text)

def flush(self):
    self.stream.flush()
```

```python
def write(self, text):
    self.stream.write(text)
    self.stream.flush()

def flush(self):
    pass
```

Both implementations can satisfy the assertion.

In the second implementation, the writes cause the underlying stream to flush. The explicit `flush()` operation remains ineffective.

Reporting that explicit flushing has been repaired solely because the regression test passes would overstate what the test establishes.

Describe the gap while it remains open.

> The regression test passes, but it checks whether the stream was flushed at any point during the command. The surrounding writes can also satisfy that assertion. The explicit flush operation still needs to be verified independently.

Where the task authorizes verification, isolate the operation whose behavior matters.

```python
output.write("Working...")

underlying_flush.reset_mock()

output.flush()

assert underlying_flush.called
```

Under these test conditions, the assertion now examines whether the explicit operation reaches the underlying stream after the preceding observation has been cleared.

Explain what the verification demonstrates and preserve relevant limitations.

[When reporting measurements](references/examples.md#a-reported-performance-improvement), identify what was measured, the relevant workload, the baseline and the circumstances that influence interpretation.

Distinguish the requested scope from the portion actually examined. If you checked the shared implementation on one platform, say which platform-specific behavior remains unknown.

Resolve outstanding verification or implementation work when it remains within the authorized task and available capabilities. Reporting an incomplete check does not itself fulfill an outstanding obligation to perform it.

Keep routine reports proportionate to the significance of the change. Include the information the reader needs to evaluate the result without requiring them to reconstruct it from a chronological account of the work.

## Preserve continuity when handing off work

Distinguish completed changes from proposed changes, accepted decisions from open choices and established behavior from hypotheses.

For a handoff, preserve the unresolved decision, what would settle it and which constraints the next person must keep. Compare [a report with a handoff](references/examples.md#handing-off-an-incomplete-import).

Preserve authorization boundaries and restrictions. A proposal recorded during an investigation does not become an approved implementation merely because it appears in a handoff.

Include the revision, environment, outstanding changes and failed approaches only where they affect the next decision or prevent repeated work.

## Adapt when the explanation does not resolve the question

[Use follow-up questions and corrections](references/examples.md#a-follow-up-question-that-reveals-a-missing-relationship) to identify which relationship, assumption or consequence remains unclear.

If a reader says they understand how a queue works but still do not understand why the application needs one, explain the circumstances that require coordination and the consequences of removing it.

When new evidence changes the answer, identify which assumption failed and correct the conclusion. When the evidence still supports it, address the specific doubt directly.

Do not require the reader to demonstrate their understanding or answer follow-up questions merely to establish that an explanation has been delivered. Use interactive teaching and comprehension exercises when they serve the requested learning experience.

Recognize when the reader already has enough information to proceed.
