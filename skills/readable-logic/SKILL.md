---
name: readable-logic
description: Write or simplify calculations, branches, loops, error paths and helper calls when a reader could mispredict a result, evaluation order or side effect.
---

# Readable Logic

Read a concrete input through the operation, then ask what else runs, what gets skipped and which effects survive failure. Preserve the governing rule when simplifying its expression.

Consider the following condition.

```typescript
if (!document.archived && (isOwner || isEditor)) {
  allowEditing();
}
```

A reader may readily determine that the owner of an active document can edit it.

Understanding the complete rule also requires recognizing that archived documents cannot be edited by either participant, that an editor need not be the owner, and that ownership does not override the archive restriction.

Examine the logic in both directions. Follow representative inputs to their outcomes, then consider which combinations of conditions can produce each meaningful outcome.

## Express meaningful computations

Introduce intermediate values when they identify a meaningful quantity, expose a relationship, establish a useful condition or allow the reader to understand a stage of the computation independently.

Consider a calculation of the overlap between two intervals.

```typescript
const overlap = Math.max(
  0,
  Math.min(first.end, second.end) -
    Math.max(first.start, second.start)
);
```

A reader familiar with interval arithmetic may recognize the calculation immediately. Where the relationship is less apparent, identifying the intermediate quantities can make the computation easier to reconstruct.

```typescript
const overlapStart = Math.max(first.start, second.start);
const overlapEnd = Math.min(first.end, second.end);

const overlap = Math.max(0, overlapEnd - overlapStart);
```

The intermediate names express where the common interval begins and ends. The final calculation establishes that disjoint intervals contribute no overlap.

Preserve recognizable formulas, algorithms and language idioms when their existing form communicates the computation adequately.

Avoid introducing [intermediate values that merely repeat an expression](references/examples.md#an-unnecessary-chain-of-intermediate-variables), duplicate information already apparent from the surrounding context or require the reader to remember additional associations without gaining useful understanding.

## Express conditions and decisions

Group conditions according to the relationship they represent. Make alternatives, prerequisites, exceptions and conditions that override others apparent.

When several [logically equivalent expressions](references/examples.md#equivalent-boolean-expressions-and-de-morgans-laws) are available, examine which makes the intended rule and its boundary cases easier to recognize.

Consider whether a named condition would expose an established concept or merely require the reader to navigate elsewhere to reconstruct a straightforward comparison.

For example, consider an editor displaying its synchronization status.

```typescript
function getStatus(syncing: boolean, dirty: boolean) {
  if (syncing) return "syncing";
  if (dirty) return "unsaved";

  return "saved";
}
```

This operation gives synchronization precedence over unsaved changes when both conditions are true.

Reversing the conditions preserves the result when neither or only one condition is true, but changes the result when both are true.

Establish whether the conditions are mutually exclusive, whether several may hold simultaneously, and which outcome should take precedence.

When simplifying a decision, examine relevant combinations that distinguish the original behavior from the proposed expression.

## Organize control flow around the operation

Use [early exits](references/examples.md#nested-alternatives-versus-guard-clauses) when they establish prerequisites, handle exceptional circumstances or allow subsequent logic to proceed under clearer assumptions.

Consider an operation that processes a collection of records.

```typescript
for (const record of records) {
  if (record.archived) continue;
  if (!record.hasChanges) continue;

  publish(record);
}
```

The early exits make the eligibility conditions apparent when excluded records require no further work.

If archived records must instead be reported, counted or processed differently, skipping them may conceal a meaningful alternative or omit required behavior.

Avoid reducing nesting by combining unrelated conditions into a difficult expression, introducing obscure state flags or extracting fragments that require the reader to reconstruct the original control flow across multiple locations.

When behavior is divided among callbacks, hooks, decorators or deferred functions, examine whether the reader can determine their execution order, conditions, inputs and effects.

Keep consequential decisions visible at a level where their relationship can be understood. Extract details that can be understood independently. Avoid requiring the reader to reconstruct the operation by following several small functions whose primary purpose is to continue the same sequence.

A callback can express a useful boundary when the surrounding operation provides a recognizable guarantee, such as a resource lifetime or transaction. Make any possibility of repeated execution, deferred execution or execution after the caller returns apparent where it affects the supplied behavior.

See [following an operation through callbacks](references/examples.md#following-an-operation-through-callbacks).

## Make evaluation and effects apparent

Identify [expressions that modify state](references/examples.md#a-mutation-embedded-in-an-expression), initiate work, consume information, acquire resources, perform external operations or produce observable effects.

Consider the following operation.

```typescript
if (document.hasChanges && saveDocument(document)) {
  showConfirmation();
}
```

The call to `saveDocument` is conditional. It occurs only when the document has changes.

Extracting the expression into an eagerly evaluated variable changes that behavior.

```typescript
const saved = saveDocument(document);

if (document.hasChanges && saved) {
  showConfirmation();
}
```

The save operation now executes regardless of whether the document has changes. It may also modify the information subsequently examined by the condition.

Where making the operation explicit improves understanding, preserve its original evaluation conditions.

```typescript
if (document.hasChanges) {
  const saved = saveDocument(document);

  if (saved) {
    showConfirmation();
  }
}
```

Account for evaluation order, short-circuit behavior, repeated evaluation, [lazy execution](references/examples.md#eager-versus-lazy-collection-evaluation), implicit conversions and the semantics of the language or framework involved.

## Express iteration and transformations

Use established collection operations when they directly express the intended transformation, selection or aggregation.

```typescript
const names = users
  .filter(user => user.active)
  .map(user => user.name);
```

An explicit loop may communicate the operation more clearly when processing includes several interacting conditions, intermediate effects, early termination or distinct recovery behavior.

Identify the meaning of accumulated information and the properties that remain true as processing advances.

Consider an operation that determines how many consecutive files can be included in a batch without exceeding a size limit.

```typescript
function countFilesThatFit(
  sizes: number[],
  limit: number
): number {
  let total = 0;
  let count = 0;

  for (const size of sizes) {
    if (total + size > limit) break;

    total += size;
    count++;
  }

  return count;
}
```

Assuming valid nonnegative file sizes and a nonnegative limit, the accumulated total represents the combined size of the first `count` files.

The operation stops when the next file would exceed the limit.

Replacing `break` with `continue` changes the operation from accepting a consecutive prefix to selecting individual files that fit.

For the sizes `[6, 5, 4]` and a limit of `10`, the first interpretation accepts one file. The second accepts two.

Establish the intended relationship between ordering, selection, accumulation and termination before restructuring an iteration.

Consider how the chosen form affects ordering, evaluation timing, the number of traversals, intermediate allocation and behavior on [empty or partial inputs](references/examples.md#empty-collections-and-universal-conditions) where those properties matter.

Avoid converting between procedural and declarative forms solely to satisfy a stylistic preference.

## Make failure behavior understandable

Establish which operations can fail, how failure is communicated, what work may already have occurred and what remains the responsibility of the caller.

Consider an operation that loads application settings.

```python
def load_settings():
    try:
        return parse_settings(read_settings_file())
    except FileNotFoundError:
        return default_settings()
```

The intended behavior may be to use defaults when the settings file itself is absent.

However, if parsing can also open referenced files, the same handler may interpret a missing referenced file as an absent settings file.

A narrower handling boundary can express the intended distinction.

```python
def load_settings():
    try:
        contents = read_settings_file()
    except FileNotFoundError:
        return default_settings()

    return parse_settings(contents)
```

The two implementations differ when parsing encounters a missing referenced file.

Distinguish expected absence, invalid input, interrupted work, partial success and operational failure when consumers must respond differently.

Make consequential cleanup, recovery, propagation and completion behavior discoverable.

## Choose meaningful levels of decomposition

Extract a helper when it communicates a recognizable operation, isolates a difficult computation, establishes a useful guarantee or allows the reader to follow the surrounding logic without understanding its implementation.

Consider whether the helper's name, inputs, result and behavior provide enough information for the reader to continue confidently without opening its body.

Keep logic together when separating it would obscure relationships, distribute a decision across several locations or require the reader to remember intermediate details that were previously visible together.

Consider this sequence.

```typescript
validate(input);
prepare(input);
execute(input);
finalize(input);
```

These names can conceal the most important parts of an operation if the reader cannot determine what is being validated, what changes during preparation, which effects occur during execution and what completion establishes.

The same structure may be appropriate when those operations correspond to an established protocol with well-understood guarantees.

Recognize when [a small amount of repetition](references/examples.md#repeated-alternatives-versus-a-generic-helper) makes related alternatives easier to compare. Preserve visible similarities and meaningful differences where they help readers understand the rule.

An authorized edit might read clearly as “begin edit, save policy, finish edit.” That small repetition can help readers compare operations. Check every exit after the attempt begins. If an early return can skip mandatory completion, enclosing the work in a transaction or resource owner may prevent an omission.

A callback earns its place when the enclosing operation must govern the lifetime or order of the work it runs. For example, a store can check a profile while it holds the lock that prevents retirement. If a sequence of callbacks merely compresses ordinary calls and conceals when they run, keep the direct calls.

Avoid extracting helpers, introducing layers or consolidating expressions solely to reduce line count, indentation or a complexity score.

A useful test for an extraction is to read the caller again. Can you tell which operation changes state, which failure leaves work to recover and what order must be preserved? If the new names hide those answers, reducing the function length has made the change harder to review.

## Preserve behavior when improving clarity

Establish which observable properties must remain unchanged, including relevant results, ordering, mutations, evaluation frequency, error behavior, cleanup and supported edge cases.

Preserve established numerical behavior where [rounding, precision, overflow or evaluation order](references/examples.md#numerical-rounding-and-reordered-arithmetic) influences the result.

Use existing tests, independent examples and focused comparisons to establish that the revised logic preserves the required behavior.

When improving readability reveals an existing defect, distinguish the behavior-preserving improvement from the correction. Resolve each according to the authorized scope of the work.

Work backwards from a consequential result as well as forwards from an input. Check that the reader can identify which combinations produce it and which exception takes precedence.

Avoid repeatedly rewriting functioning logic once the identified comprehension difficulty has been addressed.
