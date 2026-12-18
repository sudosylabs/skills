# Traceable Behavior · supplementary examples

These constructed examples state the behavior of each project. Check which guarantees hold in the project you are working on before adopting a change.

Choose a case by the question you need to resolve.

- [An implementation that is never registered](#an-implementation-that-is-never-registered)
- [Two ways of updating the same record](#two-ways-of-updating-the-same-record)
- [An operation inside a transaction](#an-operation-inside-a-transaction)
- [A listener registered repeatedly](#a-listener-registered-repeatedly)
- [A configuration change that appears ineffective](#a-configuration-change-that-appears-ineffective)
- [Save and Save As](#save-and-save-as)
- [Changing generated code](#changing-generated-code)
- [An operation that partially succeeds](#an-operation-that-partially-succeeds)
- [What an undo operation should count](#what-an-undo-operation-should-count)
- [Two fallbacks in an editor](#two-fallbacks-in-an-editor)
- [When declarations run and when reports are ready](#when-declarations-run-and-when-reports-are-ready)
- [A notification overwritten by refresh](#a-notification-overwritten-by-refresh)
- [Cancelling an export](#cancelling-an-export)
- [A decision that changes while waiting](#a-decision-that-changes-while-waiting)
- [Recovering an outcome after the target disappears](#recovering-an-outcome-after-the-target-disappears)

## An implementation that is never registered

An application supports importing notes from Markdown files. A contributor finds a working Markdown reader and a passing test that calls it directly. The desktop import dialog still rejects `.md` files.

The dialog chooses a reader by extension. The two applications initialize their readers separately.

```typescript
function startDesktop(readers: Readers) {
    readers.register(".txt", readText);
}

function startCommandLine(readers: Readers) {
    readers.register(".txt", readText);
    readers.register(".md", readMarkdown);
}
```

The test establishes that the reader understands Markdown. Only the command-line application makes it available. A useful check starts with a fresh registry, runs the desktop initialization and asks the dialog to import a Markdown file.

If desktop import is required and the reader supports that environment, register it through the existing desktop mechanism. Leave the parser alone. If the desktop build deliberately excludes Markdown support, the difference between the two registrations is intentional.

A third application may discover readers from a manifest. Follow the manifest it actually loads before adding an explicit registration that could run twice.

## Two ways of updating the same record

A catalog displays a cached copy of each article. Saving an article through its editor updates the database and invokes a registered listener that invalidates the cached copy. A bulk editing tool uses a direct update that skips those listeners.

```python
def rename_in_editor(article, title):
    article.title = title
    article.save()

def rename_in_bulk(article_id, title):
    articles.update_title(article_id, title)
```

Warm the cache with the title “Draft”. Rename the article to “Release notes” through each path, starting from the same state each time. Both database reads return “Release notes”. Only the editor path causes the next catalog lookup to fetch the new title. Starting with an empty cache would conceal the difference.

If the bulk operation promises immediate visibility, follow the project's existing cache invalidation mechanism. Check which records changed and when the new values become visible. Calling every article's save method may also run unrelated listeners, such as sending editorial notifications.

If the bulk tool already invalidates the affected entries once at the end of the batch, trace through that step before adding work to each update.

## An operation inside a transaction

A library places a hold on a book and records the member's position in the queue. Both writes belong to one transaction. A message tells the member the hold was placed.

```python
with database.transaction():
    hold = create_hold(member, book)
    send_confirmation(hold.id)
    add_to_queue(hold)
```

If adding the queue entry fails, the transaction rolls back both database writes. The message has already left the application. The member receives a confirmation for a hold that does not exist.

Suppose the database interface already supports a callback that runs after a successful commit and is discarded on rollback.

```python
with database.transaction():
    hold = create_hold(member, book)
    add_to_queue(hold)
    database.on_commit(lambda hold_id=hold.id: send_confirmation(hold_id))
```

Moving the send to the last line inside the transaction would still allow it to precede a failed commit. The callback makes the dependency on commitment visible. Check both a failed queue write and a failed commit.

A failure to send after commitment leaves the hold in place. If the application also promises eventual delivery, examine how it records and resumes pending notifications. A callback alone provides no such guarantee.

## A listener registered repeatedly

A document panel subscribes to selection changes every time it opens. The event source keeps each subscription until explicitly removed.

```typescript
function openPanel(panel: Panel) {
    selection.subscribe(item => panel.show(item));
}
```

Open the panel, close it, reopen it and change the selection once. Two callbacks now run. They may even paint the same result, concealing the duplicate work. If reopening creates a new panel, one callback still targets the old instance.

Here the subscription returns a removal function and the panel accepts a one-time close handler.

```typescript
function openPanel(panel: Panel) {
    const unsubscribe = selection.subscribe(item => panel.show(item));
    panel.onceClosed(unsubscribe);
}
```

Follow one complete open and close cycle. Check that a closed panel receives no subsequent selection changes and that another panel's subscription survives. Removing every listener when one panel closes would break the other panel.

If the framework already disposes subscriptions with the panel, use that lifetime. If the same panel can be opened repeatedly without closing, the example's close handler alone cannot prevent duplicate subscriptions.

## A configuration change that appears ineffective

A user changes the download directory in a settings file. The next download still goes to the old directory.

```python
def start_downloader(options, settings):
    directory = options.directory or settings.download_directory
    return Downloader(directory)
```

In this program a nonempty command-line directory overrides the file. The downloader retains the selected directory for its lifetime.

Start with the file set to `inbox`. Change it to `archive` while the downloader is running. An existing downloader continues to use `inbox`. A new process that reads the updated file uses `archive`, unless it was started with an override such as `--directory incoming`.

These observations distinguish precedence from the moment the value is read. Reloading the settings file cannot override a command-line choice. Updating the settings object alone cannot replace the value already captured by the downloader.

If changes apply on restart, make that behavior clear where users change the setting. If the project supports live changes, follow the existing update path to the component that chooses the destination for each new download. Establish separately what should happen to downloads already in progress.

## Save and Save As

An editor supports two operations on a document that already has a path. Save overwrites that file. Save As asks for a destination, including any required overwrite confirmation, and changes the active path only after a successful write. The document cannot be edited during these operations.

```typescript
async function save(document: OpenDocument) {
    await writeDocument(document.path, serialize(document));
}

async function saveAs(document: OpenDocument) {
    const destination = await chooseSaveDestination(document.path);
    if (destination === undefined) return;

    await writeDocument(destination, serialize(document));
    document.path = destination;
}
```

A change to the serialized format belongs in the shared serializer. A change to the initial directory shown by the destination picker belongs to Save As. The two calls to `writeDocument` make the destination choice visible at each site.

Start with `notes.txt`. Save As chooses `minutes.txt`. If the write succeeds, the next Save writes to `minutes.txt`. After cancellation or a failed write, the next Save still targets `notes.txt`. Inspecting only the contents of the new file would miss a mistake in the active path.

An operation called Save a Copy might write exactly the same bytes and deliberately retain the original path. Preserve that difference when sharing the writing logic.

## Changing generated code

A command-line tool rejects `--format json`. Searching for the error leads to a generated parser. Its header identifies the source declaration and the project's generation command.

```text
Input declaration     cli/options.toml
Generated parser      generated/options.py
Generated help        docs/options.txt
```

The declaration currently permits only text and CSV. A JSON formatter already exists for a separate interface.

```toml
[format]
choices = ["text", "csv"]
```

Editing the generated parser might make one invocation succeed until regeneration. It would also leave the help unchanged. Trace the accepted value from the parser to the command's formatter selection. The existence of a JSON formatter elsewhere does not establish that it is available to this command.

If the command should support JSON, update the authoritative declaration and connect the formatter where needed. Use the existing generator and the project's convention for tracked outputs. Check that the generated help advertises the same choice the command accepts and that the command actually produces JSON.

If the declaration already includes JSON and regeneration restores the missing choice, investigate how the build obtained a stale parser. Adding another choice to the declaration would address a different problem.

## An operation that partially succeeds

An import creates one contact per row. Each successful call commits independently. The third row is rejected because the source contains an invalid date.

```python
def import_contacts(rows):
    for row in rows:
        contacts.create(row)
```

The caller receives an error. The first two contacts remain in the address book. Correcting the date and retrying the complete file creates those contacts again if the store accepts duplicates.

Follow what survives the failure. If the existing importer reports the first uncommitted row, the source is unchanged apart from that correction and the failing call is known to have created nothing, the caller can resume at row three. A lost response after a successful write would invalidate that assumption. Check the stored result before repeating a write whose outcome is unknown.

If the entire import runs in one transaction that rolls back on rejection, the same error leaves no contacts from this attempt. Resuming at row three would skip two valid contacts. Retrying the whole corrected file may be appropriate.

Make the unit of commitment and the information available to the caller apparent. Choose recovery behavior from those guarantees and the import's requirements.

## What an undo operation should count

Consider a program that maintains a collection of records and allows a deletion to be undone.

Its deletion operation contains the following update.

```python
def delete_record(record):
    records.remove(record)
    session.change_count += 1
```

A contributor implementing restoration might reasonably conclude that restoring a record is another change.

```python
def restore_record(record):
    records.add(record)
    session.change_count += 1
```

The meaning of the counter depends on how the program uses it.

Elsewhere, the program determines whether it needs to rewrite the collection when the session ends.

```python
if session.change_count != 0:
    write_records(records)
```

Suppose the established purpose of the counter is to track outstanding changes, and restoring a deleted record completely reverses one such change.

Restoration should decrease the count.

```python
def restore_record(record):
    records.add(record)
    session.change_count -= 1
```

If the counter instead records how many actions the user performed, both operations may correctly increase it.

The individual statements are understandable in either implementation. Determining the appropriate update requires understanding the relationship between the operation and the consumer of its result.

Where that relationship is difficult to recover, consider whether a more precise representation, a meaningful operation, closer placement or an explanation of the governing rule would make it apparent.

## Two fallbacks in an editor

Consider an editor that supports navigating to the declaration or definition of a symbol.

A declaration request may pass through several meaningful stages.

```text
Declaration request
    → Protocol handler
    → Analysis interface
    → Declaration lookup
    → Navigation target
```

The analysis implementation may recognize declarations that differ from their corresponding definitions.

```typescript
function findDeclaration(symbol: Symbol): Location | undefined {
    const declaration = findExplicitDeclaration(symbol);

    if (declaration) {
        return declaration;
    }

    return findDefinition(symbol);
}
```

The protocol handler may also provide a fallback when analysis cannot produce a result.

```typescript
function handleDeclaration(request: DeclarationRequest) {
    const position = resolvePosition(request);
    const target = analysis.findDeclaration(position);

    if (target) {
        return toProtocolLocation(target);
    }

    return handleDefinition(request);
}
```

A contributor investigating why a declaration request navigates to a definition needs to distinguish the fallback provided by the analysis implementation from the fallback provided by the protocol handler.

A change to the meaning of declaration lookup may affect every consumer of the analysis interface. A change to how the protocol responds to an unavailable result may belong exclusively to the protocol handler.

Examine the relationship between these stages before changing or consolidating them. Similar fallback operations may fulfill different obligations.

## When declarations run and when reports are ready

Source order alone may be insufficient to establish execution order.

```typescript
function confirmDeletion(document: Document) {
    dialog.onConfirm(() => {
        deleteDocument(document.id);
    });

    dialog.open();
}
```

Registering the confirmation handler does not delete the document. Deletion depends on a subsequent interaction.

Understanding the operation may also require knowing how long the registration remains active, which document the callback refers to and what happens if the dialog closes without confirmation.

Determine the execution semantics of the mechanism being used. An event listener may execute immediately, initiate deferred work or run later under the control of another component.

Consider a service that publishes reports and notifies subscribers of their availability.

```typescript
await reports.publish(report);
await notifySubscribers(report.id);
```

If `publish` completes successfully only after the report becomes available to subscribers, the caller can rely on that guarantee.

The reader can understand why notification follows publication without examining temporary files, storage synchronization or the internal publication process.

If `publish` completes when the report has merely been accepted for processing, the same sequence does not establish that the report is available.

Where the existing publication mechanism supports observing completion, the distinction might be expressed through operations such as:

```typescript
const publication = await reports.enqueue(report);

await publication.waitUntilAvailable();
await notifySubscribers(report.id);
```

A system that performs notification through a publication-completed event may appropriately express the same relationship through that event.

Choose a mechanism consistent with the system's actual execution and completion guarantees.

## A notification overwritten by refresh

Consider a notification interface in which a user marks a notification as read.

```typescript
function markAsRead(id: NotificationId) {
    notifications.update(id, { read: true });
}
```

The notification continues to appear unread.

Examining only `markAsRead` may leave the behavior unexplained.

Consider a background refresh that replaces the current list with the result of an earlier request.

```typescript
async function refreshNotifications() {
    const snapshot = await api.fetchNotifications();

    notifications.replace(snapshot);
}
```

The following sequence is possible when these operations can overlap.

```text
A background refresh requests the notification list.
The user marks notification 42 as read.
The local notification changes to read.
The earlier refresh returns a snapshot containing the unread notification.
The application replaces its current list.
Notification 42 appears unread again.
```

The local update succeeded. Its effect was subsequently replaced.

Repeating the update inside `markAsRead` would leave the relationship between the competing changes unexplained.

Determine which information the application treats as authoritative, when a refresh result remains applicable and how local changes are reconciled with incoming data.

The appropriate response depends on the system's synchronization requirements. Discarding an earlier response, merging changes or obtaining a more recent representation may produce different behavior.

Make the circumstances governing those decisions understandable where the application accepts or applies the result.

Distinguish an observed sequence from a possible sequence. Establish that the relevant interactions can occur before introducing mechanisms to manage them.

## Cancelling an export

Consider an export operation that writes temporary files.

```typescript
function cancelExport() {
    exportJob.cancel();

    removeTemporaryFiles();
}
```

Whether cleanup is appropriate at this point depends on what `cancel` establishes.

If cancellation returns only after the export has stopped using its temporary files, the ordering may be sufficient.

If cancellation merely signals the export to stop, cleanup can begin while the export is still writing.

Where the job provides a way to observe termination, the relationship might be expressed as follows.

```typescript
async function cancelExport() {
    exportJob.requestCancellation();

    await exportJob.waitForTermination();

    removeTemporaryFiles();
}
```

If the export operation already owns its temporary resources and releases them when it terminates, the caller may only need to request cancellation. Duplicating cleanup in the caller could interfere with that responsibility.

## A decision that changes while waiting

A service grants temporary access to a resource. Starting an operation requires the permission to be effective when the service admits the operation.

```go
at := clock.Now()

if err := acquireResource(ctx, resourceID); err != nil {
    return err
}

return admit(userID, resourceID, at)
```

The resource is busy. The caller waits for 20 seconds. Its permission expires after 10 seconds.

The permission record is unchanged throughout the operation. Reading it again after the wait still produces the wrong decision if eligibility is evaluated against the earlier instant.

Where the service owns the relevant clock and admission coordination, the decision might instead use the instant established after acquiring the resource.

```go
if err := acquireResource(ctx, resourceID); err != nil {
    return err
}

return admit(userID, resourceID, clock.Now())
```

Establish whether another wait or independent change can invalidate this observation before admission. The placement of a clock read alone does not establish atomicity.

Now consider a reservation system that guarantees an accepted request its place in a queue until processing begins. Eligibility may deliberately depend on the acceptance instant. Rechecking an incoming request's eligibility at processing time could violate that guarantee.

Determine what the service promised before choosing the observation.

## Recovering an outcome after the target disappears

A user replaces a shared file. The server commits the replacement, but the response is lost. A colleague subsequently removes the file.

The original user retries with the same operation identifier.

An implementation that begins by loading the current file reports that it no longer exists. That answer describes the present file and leaves the original replacement unresolved.

If the service promises to retain completed outcomes, establish the caller's authority to recover the outcome, verify that the request corresponds to the original operation and recover its retained receipt.

A new replacement against the deleted file should still fail. Reusing the identifier with different input should follow the conflict rules. A caller who has lost access may be unable to receive some or all of the retained information.

If the service explicitly limits result recovery to the lifetime of the resource or a stated retention period, respect that boundary and communicate the remaining uncertainty.

Avoid recreating a deleted resource merely to make the retry appear successful.
