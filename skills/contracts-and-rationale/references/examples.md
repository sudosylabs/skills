# Contracts and Rationale · supplementary examples

These worked cases use illustrative interfaces. Each states the relevant obligation or points out which fact is missing. Check the actual project's guarantees before transferring a conclusion.

Choose a case by the question you need to resolve.

- [A returned buffer that becomes invalid on the next read](#a-returned-buffer-that-becomes-invalid-on-the-next-read)
- [A snapshot that excludes pending changes](#a-snapshot-that-excludes-pending-changes)
- [A size field with a special encoded value](#a-size-field-with-a-special-encoded-value)
- [A documented exception that disagrees with implementation](#a-documented-exception-that-disagrees-with-implementation)
- [A test that verifies an internal interaction](#a-test-that-verifies-an-internal-interaction)
- [A usage example that compiles but teaches incorrect behavior](#a-usage-example-that-compiles-but-teaches-incorrect-behavior)
- [A local explanation versus a shared design decision](#a-local-explanation-versus-a-shared-design-decision)
- [A precise name that makes a comment unnecessary](#a-precise-name-that-makes-a-comment-unnecessary)
- [Where a payload begins](#where-a-payload-begins)
- [Two readers of a cache](#two-readers-of-a-cache)
- [What a search preserves](#what-a-search-preserves)
- [What a batch limit can establish](#what-a-batch-limit-can-establish)
- [The order of a returned collection](#the-order-of-a-returned-collection)
- [An import contract that diverged](#an-import-contract-that-diverged)
- [An upgrade instruction that never reaches the operator](#an-upgrade-instruction-that-never-reaches-the-operator)

## A returned buffer that becomes invalid on the next read

A scanner lends the caller a view of its current token. The next scan may reuse the same storage. A contributor wants to keep the first token as a label while reading the rest of the line.

```go
label := scanner.Bytes()
scanner.Scan()
useLabel(label)
```

With a scanner that reuses its buffer, reading "blue" after "gold" can change the label from "gold" to "blue". A short input on which the buffer happens to remain unchanged would make the mistake easy to miss.

A useful contract beside `Bytes` would say that the view may be overwritten by the next scan. Callers retaining the token across scans must make a copy. Given a successful first scan, this caller can take ownership of the bytes it needs.

```go
label := bytes.Clone(scanner.Bytes())
scanner.Scan()
useLabel(label)
```

The snippets isolate the lifetime question. A caller that also needs the second token must check whether that scan succeeded. A caller that finishes using the first token before advancing can use the view directly. If the interface already returns an independent copy, requiring another copy would misstate the caller's responsibility.

## A snapshot that excludes pending changes

A test harness edits the title of a draft. Its editor and its persistence layer both expose something called a snapshot. A contributor wants to check what reopening the saved draft would show.

```python
editor.rename("Revised")
assert editor.title == "Revised"
assert store.snapshot().title == "Original"

editor.save()
assert store.snapshot().title == "Revised"
```

In this harness, "Original" was the last successfully saved title and `save()` waits for persistence. The two observations before saving intentionally disagree.

A suitable contract for `store.snapshot()` is “Return the last successfully saved state. Exclude pending edits in open editors.” A heading such as “Current state” would leave the reader to guess which state is current.

If the test concerns what the user sees while editing, inspect the editor instead. If saving merely queues a write, wait for the established persistence signal before making the last assertion. Adding a delay would conceal which event makes the assertion meaningful.

## A size field with a special encoded value

Consider the page-size field in a SQLite database header. The field occupies two bytes. A 65,536-byte page is valid but its size exceeds the largest unsigned value those two bytes can hold. The file format assigns the encoded value 1 to that size.

A contributor sees a special case and proposes rejecting every encoded value smaller than 512. The proposal would reject a valid file.

```python
def decode_page_size(encoded):
    # The two-byte header field uses 1 for a 65,536-byte page.
    return 65536 if encoded == 1 else encoded
```

The example expands the special value after reading the field as a big-endian integer. It leaves validation to the surrounding parser. For example, 4096 passes through unchanged. An encoded value of 3 also passes through this helper and must still fail validation.

The contract of a reader returning page sizes should describe the size in bytes. Preserve the special encoding beside the decoder and use the same format rule when writing the header. A round trip through two routines that share the same mistake can succeed. Include an independently specified byte sequence such as `00 01` for the large page.

An unrelated format with a wider field has no reason to adopt this convention.

## A documented exception that disagrees with implementation

A lookup's published reference says that an unknown key raises `KeyError`. A test expects `None`. The current implementation satisfies the test.

```python
def lookup(records, key):
    return records.get(key)
```

A caller uses the exception to distinguish an absent entry from a stored `None`. Compare `lookup({}, "theme")` with `lookup({"theme": None}, "theme")`. Both return `None` today. The caller cannot distinguish them.

Check the reference version, the accepted behavior change, if any, and affected callers. If the published exception remains the obligation, indexing the mapping directly can restore the distinction for a plain dictionary. Check both cases and correct the conflicting expectation within the authorized fix.

If the project deliberately changed the lookup to return `None` for absence and no longer permits stored null values, update the stale reference for that version. Check how the earlier caller is supported. If the test and the example were copied from the same implementation, their agreement adds no independent evidence of that decision.

When the governing behavior is unresolved, report the discrepancy and the concrete consequence. A documentation-only task does not settle a choice that changes what callers can distinguish.

## A test that verifies an internal interaction

An importer sends a group of documents to a remote service. A test currently requires one call to the local repository.

```typescript
expect(repository.writeBatch).toHaveBeenCalledTimes(1);
```

A repository implementation can split one call into three submissions. Another can combine three local calls into one submission. The test can pass in the first case and fail in the second.

If the obligation is that each document becomes available exactly once, examine the resulting documents, including their identities and counts. Splitting a local write may be harmless.

Suppose instead the service charges per submission and the product promises one remote submission for a supported nonempty batch. Observe the requests at the service boundary. For a successful import of documents A and B, a recording transport might expose the following facts.

```typescript
expect(transport.submissions).toHaveLength(1);
expect(transport.submissions[0].documentIds.slice().sort()).toEqual(["A", "B"]);
```

Here the order of the identifiers within a submission is immaterial. If the requirement concerns one billable operation across retries, even counting transport attempts could be misleading. Establish what the service bills before choosing the observation.

## A usage example that compiles but teaches incorrect behavior

An older client configured the connection timeout with a string key. The current client accepts arbitrary option names and ignores unknown keys. It defaults to 30 seconds.

```typescript
client.setOption("connectionTimeoutMillis", 5000);
```

This still compiles and the example's request succeeds in 100 milliseconds. Neither observation establishes that the client applied the requested timeout.

Suppose the supported client recognizes `connectTimeoutMillis`. Use the key the client actually reads and check the effective setting through the project's existing test interface.

```typescript
client.setOption("connectTimeoutMillis", 5000);
expect(client.effectiveOptions().connectTimeoutMillis).toBe(5000);
```

Choosing a value different from the default exposes an ignored option. The check establishes configuration in this client. It cannot alone establish when an actual connection attempt will terminate.

Update the example that readers copy. If the older client remains supported under a separate version, preserve its working example there. A spelling from one version can be accurate in its own context and misleading in another.

## A local explanation versus a shared design decision

A calendar importer receives `2026-03-10T09:00:00+02:00`. Normalizing it to `2026-03-10T07:00:00Z` preserves the instant but loses the original offset.

If a single export routine must retain the supplied offset and the reason is confined to that routine, a short explanation beside the conversion may suffice.

```python
# The partner compares the exported local time and offset with the submitted values.
return format_with_offset(event.instant, event.source_offset)
```

Suppose import, persistence, synchronization and export all need to preserve the same distinction. Keeping four independent explanations of the rule makes a later change harder to assess. An existing format specification or decision record can hold the reasoning once.

> The partner checks the original local time and offset on export. We retain the supplied offset alongside the instant. Storing only the instant would make equal instants indistinguishable on export. Existing records without an offset cannot recover it from the instant alone. Revisit this requirement if the partner accepts any representation of the same instant.

Keep the information each reader needs at the relevant interface. The search operation can compare instants. The exporter needs the supplied offset and the policy for older records. Point to the shared decision where a contributor might otherwise discard the offset.

If the obligation is to reproduce the original text byte for byte, retaining the offset alone is insufficient. For example, `Z` and `+00:00` can represent the same offset. Confirm the obligation before choosing what to retain.

## A precise name that makes a comment unnecessary

A scheduling application stores a preferred interval and enforces a minimum interval set by an administrator.

```python
# Use the larger of the two intervals.
interval = max(a, b)
```

The comment describes the operation. The names leave the reader to infer which setting each value represents.

```python
effective_interval = max(requested_interval, minimum_interval)
```

The calculation is now apparent. Repeating it in prose adds little. A different question remains if a contributor is about to save the effective interval back into the user's preferences.

```python
# Keep the requested interval so it takes effect if the administrator lowers the minimum.
preferences.interval = requested_interval
```

A request for five minutes under a fifteen-minute minimum currently yields fifteen. If the minimum later drops to two, retaining the request restores the user's five-minute interval. Saving fifteen would lose that choice.

Keep this explanation when preserving the preference is an established requirement that the surrounding code leaves unclear. If the interface already distinguishes stored preferences from effective settings and makes the rule obvious, no additional comment may be necessary.

## Where a payload begins

Consider the following description.

```typescript
/**
 * Returns the offset of the message data.
 */
function payloadOffset(message: Message): number;
```

A consumer implementing a parser may need a more precise description.

```typescript
/**
 * Returns the zero-based byte offset of the first payload
 * byte, measured from the beginning of the message.
 *
 * The header is excluded from the payload.
 */
function payloadOffset(message: Message): number;
```

## Two readers of a cache

Consider a cache that stores the results of expensive computations.

Its public contract may establish that concurrent access preserves the consistency of the cache while permitting multiple callers to compute the same missing value before a result becomes available.

A caller considering whether to cache an operation with externally visible effects needs to understand that distinction.

```python
@lru_cache(maxsize=128)
def generate_preview(document_id):
    return render_preview(document_id)
```

Concurrent calls may perform the same rendering more than once. Whether that is acceptable depends on the operation.

Using the same caching mechanism around an operation such as sending a message would not establish that the message is sent exactly once.

A maintainer changing the cache implementation needs different knowledge.

Consider a simplified illustration of the eviction behavior used in CPython's cache implementation.

```python
previous_key = entry.key
previous_result = entry.result

entry.key = None
entry.result = None

update_cache_links()
remove_previous_key(previous_key)
```

The variable `previous_result` appears unnecessary because its value is never subsequently read.

However, releasing the last reference to the previous result can cause object cleanup code to execute while the cache's internal relationships are being modified.

That cleanup code may itself interact with the cache.

Retaining the reference until those relationships are consistent serves a purpose that ordinary examination of subsequent variable uses may not reveal.

```python
# Keep the evicted result alive until the cache links are
# consistent. Releasing it earlier can run object cleanup
# while the cache is being modified.
previous_result = entry.result
```

The caller needs to understand the concurrency guarantees. The maintainer needs to understand the lifetime and reentrancy constraint.

Preserve each explanation where its respective reader needs it.

## What a search preserves

Consider a search over a collection sorted in ascending order.

```typescript
function lowerBound(values: number[], target: number): number {
    let low = 0;
    let high = values.length;

    while (low < high) {
        const middle = Math.floor((low + high) / 2);

        if (values[middle] < target) {
            low = middle + 1;
        } else {
            high = middle;
        }
    }

    return low;
}
```

Recognizing binary search does not independently establish which boundary this particular implementation finds.

A consumer may benefit from the following contract.

```typescript
/**
 * Given values sorted in ascending order, return the first
 * index whose value is greater than or equal to target.
 *
 * Return values.length if every value is smaller.
 */
```

A contributor modifying the search may benefit from understanding the invariant maintained by the loop.

```typescript
// Values before low are smaller than target.
// Values at or after high are at least target.
```

The invariant explains which portions of the collection have already been classified and why the remaining search interval can shrink.

A comment that merely describes incrementing `low` or assigning `middle` to `high` contributes little when the statements already communicate those operations.

Use explanations of implementation mechanics when those mechanics are themselves difficult to understand and materially affect correctness.

## What a batch limit can establish

Consider a batch-processing operation.

```typescript
const MAX_BATCH_SIZE = 100;
```

An agent might add the following explanation.

```typescript
// Limit batches to 100 records to avoid excessive memory usage.
const MAX_BATCH_SIZE = 100;
```

The explanation is plausible. The constant alone provides insufficient evidence for it.

Several circumstances could account for the same value.

- An external service accepts at most 100 records per request.
- An earlier database driver imposed a relevant limitation.
- Measurements identified an appropriate balance between throughput and memory consumption.
- The value was selected as an initial default without a demonstrated requirement.

Each explanation influences a future maintainer's decision differently.

If the currently supported external service rejects larger requests, that constraint can be documented once established.

```typescript
// The import endpoint accepts at most 100 records per request.
const MAX_BATCH_SIZE = 100;
```

The current constraint may justify retaining the limit even when its original motivation is unknown.

Evidence that the endpoint currently imposes the limit does not establish that this was the historical reason for selecting it.

If measurements influenced the choice, preserve enough information about the workload, relevant conditions and results for a future contributor to determine whether those measurements remain applicable.

## The order of a returned collection

Consider an operation that returns a collection of active users.

```python
def test_find_active_users():
    users = [
        User(id=3, active=True),
        User(id=1, active=True),
        User(id=2, active=False),
    ]

    assert find_active_users(users) == [
        users[0],
        users[1],
    ]
```

The assertion establishes more than the exclusion of inactive users. It also requires a particular ordering of the results.

If the operation must preserve input order, the deliberately nonascending identifiers help distinguish that requirement from sorting by identifier.

The test can communicate the guarantee more directly through its name.

```python
def test_active_users_retain_input_order():
    # ...
```

If the operation permits any ordering, an exact sequence comparison may restrict otherwise correct implementations.

Where user identifiers establish the relevant identity and repeated occurrences matter, a comparison of occurrence counts may express the intended expectation more accurately.

```python
from collections import Counter

def test_returns_only_active_users():
    users = [
        User(id=3, active=True),
        User(id=1, active=True),
        User(id=2, active=False),
    ]

    result = find_active_users(users)

    assert Counter(user.id for user in result) == Counter([3, 1])
```

A set comparison would discard information about duplicate results. Determine whether that distinction matters before selecting the assertion.

Apply the same reasoning to internal interactions, error messages, serialization details, timing and other observable properties.

## An import contract that diverged

Consider an application that imports records from an external format.

```typescript
// The legacy importer cannot read records containing newlines.
const allowMultilineFields = false;
```

The application replaces its importer with one that supports multiline fields.

Several circumstances may influence the appropriate change.

If the previous importer's limitation was the only reason for rejecting multiline fields and that restriction is intended to disappear, update the behavior and the material describing it.

If another supported consumer still cannot process multiline fields, preserve the relevant restriction and explain the remaining constraint.

If the application independently requires each record to occupy a single physical line, describe that requirement instead of attributing the restriction to a dependency that no longer imposes it.

If the reason for retaining the restriction remains unresolved, distinguish that uncertainty from the established capabilities of the new importer.

Preserve useful historical reasoning while distinguishing it from the current contract. A superseded decision may remain valuable history without continuing to govern the current implementation.

When correcting an example or usage instruction, examine what a reader would actually copy or execute. Confirm that referenced names, options, operations and assumptions remain valid for the supported version.

Remove explanations that have become misleading or redundant. Retain knowledge that would otherwise be lost through the change.

Keep related updates within the scope of the work. An opportunity to improve one explanation does not independently justify rewriting unrelated documentation.

## An upgrade instruction that never reaches the operator

An application removes an obsolete configuration field. Older configuration documents containing the field are rejected by the new reader.

The implementation includes a precise error message. A private implementation report explains how to preserve customized settings before upgrading.

An operator installs the new version through the normal release channel. The application cannot start with the existing configuration, and the operator cannot access the implementation report.

The implementation decision may be appropriate. The information required to carry out the transition has been delivered to the wrong audience.

Put the relevant preparation, recovery and verification instructions in the upgrade documentation or release material the operator receives. Keep the reason for strict configuration parsing near the implementation when future contributors need it.

A development-only installation with one known operator may need only a short handoff. A supported upgrade across independently managed installations may require durable documentation and a tested recovery procedure.

Avoid establishing a permanent migration mechanism solely because an internal development configuration once needed manual adjustment.
