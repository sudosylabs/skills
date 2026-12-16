# Explaining Software · supplementary examples

These constructed cases show how the explanation changes with the reader's question or the evidence available. The measurements, application behavior and reports are illustrative. Use the actual project's facts when answering a reader.

Choose a case by the question you need to resolve.

- [An experienced programmer joining an unfamiliar domain](#an-experienced-programmer-joining-an-unfamiliar-domain)
- [A line-by-line explanation that misses the algorithm](#a-line-by-line-explanation-that-misses-the-algorithm)
- [An analogy that implies unsupported guarantees](#an-analogy-that-implies-unsupported-guarantees)
- [A system specification that becomes a defect report](#a-system-specification-that-becomes-a-defect-report)
- [A recommendation whose conclusion changes with one constraint](#a-recommendation-whose-conclusion-changes-with-one-constraint)
- [A reported performance improvement](#a-reported-performance-improvement)
- [A cross-platform implementation report](#a-cross-platform-implementation-report)
- [A follow-up question that reveals a missing relationship](#a-follow-up-question-that-reveals-a-missing-relationship)
- [One export for four readers](#one-export-for-four-readers)
- [Why a document moves to the top](#why-a-document-moves-to-the-top)
- [Explaining an editing rule](#explaining-an-editing-rule)
- [Two searches complete out of order](#two-searches-complete-out-of-order)
- [Who saves the document](#who-saves-the-document)
- [Handing off an incomplete import](#handing-off-an-incomplete-import)

## An experienced programmer joining an unfamiliar domain

A backend developer joining an inventory project asks why the application needs both `quantityOnHand` and `quantityAvailable`. In this warehouse, reservations are the only reason stock on the shelf might be unavailable for new orders.

> The warehouse has 100 units on the shelf. Customers have already reserved 25 of them. The warehouse can promise another 75 units to new customers.

What happens if a customer cancels a reservation for five units? Compare that with shipping five reserved units from the same starting point.

| Event | On hand | Reserved | Available |
|---|---:|---:|---:|
| Starting point | 100 | 25 | 75 |
| Cancel five reserved units | 100 | 20 | 80 |
| Ship five reserved units instead | 95 | 20 | 75 |

> Cancellation releases stock without moving anything. Shipping removes stock that was already promised. That is why shipping these units leaves availability unchanged.

A warehouse manager who knows those rules asks where to investigate an incorrect count after cancellation. Suppose the application computes availability on demand.

> The cancellation handler reduces the reserved quantity. The stock screen subtracts that quantity from the physical count when it loads. Check whether the reservation was released, then whether the screen loaded the updated count.

The programmer needed the business distinction. The manager needed the connection between a familiar operation and the implementation. If the warehouse also excludes damaged stock, account for that condition before presenting the subtraction as the complete rule.

## A line-by-line explanation that misses the algorithm

A contributor asks why this function compares each interval only with the last result. Assume valid closed intervals with comparable endpoints.

```python
def merge_intervals(intervals):
    merged = []

    for start, end in sorted(intervals):
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)

    return merged
```

Explaining that `merged[-1]` retrieves the last interval answers a question about Python. The contributor wants to know why earlier intervals can be ignored.

> Sorting puts the intervals in order of their starting points. Once a new interval begins beyond the end of the last group, every later interval must also begin beyond that group's end. We can leave that group alone for the rest of the scan.

Try `[(8, 10), (1, 5), (2, 3), (5, 7)]`. The first two intervals after sorting are `(1, 5)` and `(2, 3)`. The second fits inside the first, so taking the larger end keeps 5. The interval beginning at 5 extends the group to 7. The interval beginning at 8 starts a separate group. The result is `[[1, 7], [8, 10]]`.

A reader asking only whether touching intervals merge needs a shorter answer.

> Yes. A new group starts only when the next start is strictly greater than the previous end. Intervals that share the endpoint 5 merge.

If the application treats intervals as half-open and wants adjacent bookings kept separate, establish that policy before changing the comparison.

## An analogy that implies unsupported guarantees

Someone asks how a queue lets them continue editing while a report is generated.

> Think of dropping off a print job. Once the service accepts the job, you can get back to work while someone else prepares it.

This comparison explains how submission and processing can happen separately. It leaves out details that matter if the reader asks whether their reports will finish in order.

Suppose two workers take jobs in submission order. A long report goes to the first worker, then a short report goes to the second.

> Both reports can run at once. The second can finish first even though the workers picked them up in order.

If the reader asks whether the service can send two notifications, investigate how this system retries a job after a worker stops. The print-shop comparison supplies no evidence about retries, delivery guarantees or durability. A reader who already knows how queues work may need only the facts about these workers and the ordering they provide.

## A system specification that becomes a defect report

An exporter writes repository discussions to Markdown. Its specification must help a maintainer understand what can be exported. Investigation also found that interruption can leave a partial file.

The same findings support several different openings.

**For a specification**

> The exporter accepts a repository identifier and writes issues, pull requests and their discussion comments to Markdown. It can produce one combined file or a separate file for each discussion. If interrupted, it can leave a partial file at the destination. A file's presence alone does not establish that the export finished.

**For a defect report**

> An interrupted export leaves an incomplete Markdown file at the requested destination. In a reproduction with three discussions, interrupting the export after the second write left two discussions in the file. The downstream reader accepted it as a complete export.

**For a walkthrough**

> The exporter retrieves discussions one page at a time. For each discussion it fetches comments, renders Markdown and writes to the selected destination. In combined mode it appends each discussion as soon as it is ready. This explains how part of the output can survive an interruption.

The specification needs enough information to use the result correctly. The defect report needs the reproduction and impact. The walkthrough needs the relationship between incremental writes and partial output. Keep any proposed change to publication behavior separate from the description of the current implementation.

## A recommendation whose conclusion changes with one constraint

A reader asks whether the server should filter a list of documents. Compare the data the client already has, the cost of obtaining the rest and which records the client is allowed to receive.

**The client already has the complete permitted collection.**

> The client has all 40 documents it can display. Filtering them locally can update the list immediately without another request. I would use the existing client filter.

**The client has only the first page of a large collection.**

> A local search can miss a matching document on another page. If the search must cover the entire collection, apply the filter before pagination on the server. That also avoids transferring millions of documents for a single search.

If the control explicitly filters only the visible page, say so. The size of the full collection alone would not justify changing that operation.

**The collection contains records the client may not receive.**

> Restrict the result to permitted records before sending it to the client. Hiding a document in the interface still leaves the client with its contents. The client can further filter the permitted results for display.

This last constraint applies even to a collection of 40 documents. Explain which decision concerns disclosure and which concerns the convenience of searching within permitted data.

## A reported performance improvement

An agent reports that the application is “60% faster”. Suppose the available evidence is one run of each revision on the same machine using the same synthetic import file.

| Measurement | Before | After |
|---|---:|---:|
| Elapsed time for 10,000 records | 10 seconds | 4 seconds |
| Peak memory usage | 180 MB | 310 MB |

A reader evaluating whether to keep the change needs both measurements.

> In one run per revision, importing 10,000 synthetic records took 4 seconds after the change, down from 10 seconds. Elapsed time fell 60%. Peak memory rose from 180 MB to 310 MB. We haven't measured how much the timings vary or how the higher memory use affects smaller devices.

If the reader asks about throughput, the same observations give 1,000 and 2,500 records per second. That is a 150% increase in throughput. Both percentages describe the same runs, with different quantities in the comparison.

If the later revision includes both a parser change and batched writes, the comparison measures their combined effect. To attribute the difference to batching, compare otherwise equivalent revisions with and without batching. Do not convert an isolated measurement into a claim about typical production workloads or the application as a whole.

## A cross-platform implementation report

A shared document importer has native entry points on three operating systems. Suppose these are the available observations.

| Area | Evidence |
|---|---|
| Shared importer | Automated tests passed with a multiline CSV fixture. |
| macOS | The app built and imported the fixture through the file picker. |
| Windows | The app compiled. The import workflow was not exercised. |
| Linux | The native build stopped because a required dependency was unavailable. |

A reader asking whether the same import was verified on every platform needs a direct answer.

> Only macOS was verified through the file picker. The shared importer tests passed and the Windows app compiled. The Linux build stopped before the app could run because a required dependency was unavailable.

The file picker can supply a path, stream or file handle differently on each platform. Passing shared tests leaves those native interactions unverified.

If native checks are part of the assignment and the environments are available, continue with them. Use the same fixture and check the imported records on each platform. If a dependency remains unavailable, identify it from the actual build output and explain the remaining gap. If the assignment only covered shared parsing, a report on the shared behavior may suffice without implying platform coverage.

## A follow-up question that reveals a missing relationship

An agent explains that the application uses optimistic concurrency control. The reader replies, “I understand that. How can my changes still disappear?”

Suppose the investigation established that the server rejected an older revision and the editor then replaced its local buffer with the server's copy.

> The server rejected your save because another device had already saved a newer revision. The editor then loaded that newer revision over your local edits. The version check protected the server's copy. The reload is where the editor lost your changes.

The reader can now distinguish the server's decision from the editor's response to it. Repeating the definition of optimistic concurrency control would leave the reload unexplained.

If only the rejection is known, narrow the claim.

> The server rejected the older revision. That explains why the change was absent on the server. I still need to establish what replaced the text visible in the editor.

Suppose a later trace instead shows a successful save of revision 14 followed by a synchronization that applied an older snapshot to the editor.

> I was wrong about the save being rejected. The server accepted revision 14. The trace shows that the editor subsequently displayed an older snapshot. The next question is why the synchronization path accepted that snapshot.

The revised account identifies the observation that changes the conclusion. It also leaves open whether the server still holds revision 14 until that has been checked.

## One export for four readers

Consider an application that exports documents in the background. Suppose the application captures selected document identifiers when export begins and retrieves their contents when the background worker processes them.

Different readers may need different explanations of this operation.

A user wants to know whether they can continue working during an export.

> You can continue working while the export runs. The application will notify you when the file is available. If you edit a selected document before the exporter reads it, those changes can appear in the export.

A contributor wants to understand the implementation.

> The export command captures the selected document IDs and submits a background job. The worker retrieves each document, adds its contents to an archive and publishes the completed file. The interface observes the job's completion and displays the download link.

A product owner wants to know whether the exported documents represent the moment the export was requested.

> The selection is fixed when you request the export, but the contents are read later. An export can therefore contain documents from different moments in time. Reproducing the exact state at submission would require preserving or retrieving the corresponding versions.

A contributor wants to change that behavior.

> Start with the information stored when the export job is submitted. The job currently retains document IDs without their revisions. Examine whether the storage system can retrieve earlier revisions before deciding how the worker should obtain the requested contents.

The underlying facts remain consistent. The information selected and the depth of the explanation depend on the reader's purpose.

## Why a document moves to the top

Consider a reader asking how an application decides which documents appear in the recent documents list.

The following explanation identifies several implementation components.

> `RecentDocumentsService` retrieves documents through `DocumentRepository`. `RecentDocumentsViewModel` exposes the resulting collection to the interface.

A contributor might find those locations useful, but the explanation leaves the selection rule unresolved.

Suppose the application uses the most recent opening time, excludes archived documents and displays at most ten entries.

A more useful explanation would establish that behavior.

> The application remembers when you last opened each document. It excludes archived documents, orders the remaining documents by their last opening time and displays the ten most recent.
>
> Opening a document again moves it to the top. Editing an already open document does not change its position.

When the reader needs to locate or modify the implementation, connect that behavior to the relevant code.

> `recordDocumentOpened` updates the opening time. `listRecentDocuments` applies the archive filter, ordering and ten-document limit. The interface displays the resulting collection.

A contributor changing the number of displayed documents can now distinguish that responsibility from the operation that records activity.

## Explaining an editing rule

Consider the following editing rule.

```typescript
function canEdit(document: Document, user: User): boolean {
    return !document.archived &&
        (document.ownerId === user.id || user.isEditor);
}
```

The following example demonstrates one permitted case.

> Alice owns the document. The document is active, so Alice can edit it.

A reader who understands this case may still be unable to determine whether another editor can modify the document or whether ownership overrides archiving.

Explain the governing rule.

> A document can be edited by its owner or by someone with editor privileges while it remains active. Archiving prevents both groups from editing it.

Choose examples that expose the relevant distinctions.

| Archived | Owner | Editor | Can edit |
|---|---|---|---|
| No | Yes | No | Yes |
| No | No | Yes | Yes |
| No | No | No | No |
| Yes | Yes | Yes | No |

The final case establishes how the archive restriction applies even when the user satisfies both conditions that would ordinarily permit editing.

When the reader needs to apply the explanation beyond the demonstrated example, provide enough information to reason about a different case.

When the reader needs only the outcome of a particular case, explain the relevant condition without unnecessarily enumerating the entire rule.

## Two searches complete out of order

Consider a search interface that sometimes displays results for an earlier query.

Two requests can overlap.

| Time | Request A | Request B | Displayed result |
|---|---|---|---|
| 1 | Search for `ca` begins | | Previous results |
| 2 | | Search for `cat` begins | Previous results |
| 3 | | Returns matches for `cat` | `cat` results |
| 4 | Returns matches for `ca` | | `ca` results |

The application accepts each response when it arrives. The earlier request finishes last and replaces the results of the newer search.

The timeline makes the difference between submission order and completion order apparent.

If this sequence is a possible explanation rather than an observed execution, describe it accordingly. Establish whether the application permits the overlap and accepts obsolete responses before presenting it as the cause of an actual incident.

When using diagrams, make the relationships represented by connections and arrows understandable. Distinguish calls, data movement, ownership, dependencies and execution order when confusing them would change the interpretation.

When using code excerpts, include enough surrounding information to establish their meaning. Avoid requiring readers to understand unrelated implementation details before they can interpret the example.

Provide implementation references when readers need to locate, verify or modify the behavior. Explain what each significant reference contributes to the account.

Use headings, lists and tables when they help readers navigate, compare or distinguish information. Allow related ideas to develop together in prose when separating them would obscure their relationship.

## Who saves the document

Consider the following description.

> The introduction of a centralized document synchronization state reconciliation mechanism enables consistent cross-component pending update visibility and conflict resolution handling.

A reader must reconstruct what is shared, which components use it and what happens when their information differs.

Where the implementation establishes the following behavior, explain it directly.

> The editor and the background worker previously kept separate lists of pending changes. They now read the same list. When the worker finishes uploading a document, the editor can see that the upload is complete.
>
> If the server contains a newer version, the application keeps the local edit pending and asks the user which version to retain.

The second explanation uses more words while requiring less interpretation.

Keep related conditions and consequences close enough for the reader to follow their relationship.

Use consistent terminology for the same concept. Preserve distinctions between similar concepts when they influence the behavior being explained.

## Handing off an incomplete import

Consider an investigation into a CSV importer that mishandles quoted fields containing line breaks.

Suppose the parser has been corrected and its regression test passes, but the desktop import workflow remains unverified.

An implementation report to the person commissioning the work might say:

> The CSV parser now preserves line breaks inside quoted fields. The new regression test and the existing parser tests passed. I haven't verified whether the desktop importer passes complete records to the parser.

A contributor continuing the work needs additional information.

> The parser now accepts quoted fields spanning multiple physical lines.
>
> The regression fixture contains two records, with a line break inside the address field of the first record. Both records are parsed correctly when the complete input stream reaches the parser.
>
> The remaining question is whether the desktop importer preserves that input. Start at `importSelectedFile`, which constructs the reader passed to `parseRecords`.
>
> Run the same fixture through the desktop import workflow. If the parser receives fragments of the quoted record, inspect how the reader is constructed. If it receives the complete stream, follow how the parsed records are converted into imported objects.
>
> Preserve the existing single-line import behavior. The parser test alone does not establish that the complete desktop workflow is fixed.

The report communicates the current result. The handoff also preserves the point at which the investigation should resume and the observations that would influence the next decision.
