# Readable Logic · supplementary examples

Choose a case by the question you need to resolve.

- [Equivalent Boolean expressions and De Morgan's laws](#equivalent-boolean-expressions-and-de-morgans-laws)
- [Nested alternatives versus guard clauses](#nested-alternatives-versus-guard-clauses)
- [Eager versus lazy collection evaluation](#eager-versus-lazy-collection-evaluation)
- [Empty collections and universal conditions](#empty-collections-and-universal-conditions)
- [A mutation embedded in an expression](#a-mutation-embedded-in-an-expression)
- [An unnecessary chain of intermediate variables](#an-unnecessary-chain-of-intermediate-variables)
- [Numerical rounding and reordered arithmetic](#numerical-rounding-and-reordered-arithmetic)
- [Repeated alternatives versus a generic helper](#repeated-alternatives-versus-a-generic-helper)
- [Following an operation through callbacks](#following-an-operation-through-callbacks)

## Equivalent Boolean expressions and De Morgan's laws

A print job requires both a loaded tray and a ready printer. With Boolean inputs, these expressions identify the same blocked jobs.

```typescript
const blocked = !(trayLoaded && printerReady);
```

```typescript
const blocked = !trayLoaded || !printerReady;
```

The first makes the complete prerequisite for printing visible. The second lists the individual reasons printing cannot proceed. Which phrasing is easier to use depends on the question the reader is answering.

Check the case where the tray is loaded but the printer is unavailable, then reverse the conditions. Both jobs must be blocked. Changing the second expression to `!trayLoaded && !printerReady` would let both through. Checking only the cases where both inputs agree would miss the mistake.

**Teaching objective:** Choose a formulation that communicates the rule. Use cases that distinguish the alternatives before accepting a simplification.

## Nested alternatives versus guard clauses

A preview requires a selection. Both supported rendering paths must update the caption after rendering succeeds.

```python
def show_preview(selection):
    if selection is None:
        return
    if selection.is_image:
        render_image(selection)
    else:
        render_text(selection)
    update_caption(selection)
```

The guard removes the case where no work is required. The remaining branches show two ways to produce a preview and their shared consequence.

Replacing the image branch with `return render_image(selection)` would skip the caption update for images. Moving the update into both branches would preserve the call on success but give the next editor two places to maintain it. If each branch truly finishes the entire operation, separate returns may be clearer.

**Teaching objective:** Establish what must still happen after each branch before moving an exit.

## Eager versus lazy collection evaluation

A caller wants to know whether any item is ready.

```python
any(is_ready(item) for item in items)
```

```python
any([is_ready(item) for item in items])
```

Suppose the second of three items is ready. The generator lets `any` stop after the second check. Building the list evaluates all three checks first.

If the third check raises an exception, the first expression returns `True` while the second raises. If every item must be inspected to produce a complete diagnostic report, make that obligation explicit rather than relying on an incidental eager evaluation.

**Teaching objective:** Compare the calls, their order and the point at which processing stops, even when two expressions normally return the same value.

## Empty collections and universal conditions

A download can start only when at least one file is selected and every selected file is available.

```python
def can_download(selected_files):
    return all(file.available for file in selected_files)
```

With no files selected, no file violates the condition. Python's `all` therefore returns `True`. The requirement also calls for a nonempty selection. For a list, both conditions can be expressed directly.

```python
def can_download(selected_files):
    return bool(selected_files) and all(
        file.available for file in selected_files
    )
```

This changes behavior for the empty list. A different rule, “all outstanding requests have been resolved,” may legitimately hold when there were no requests. Also check the input representation. The truth value of a generator object does not tell you whether it will yield an element.

**Teaching objective:** Distinguish a rule that applies to every element from a requirement that at least one element exists.

## A mutation embedded in an expression

A reader needs to know which page is returned and which page will be requested next.

```typescript
const page = pages[index++];
```

For an ordinary array and a local integer index, an explicit sequence can show both values.

```typescript
const page = pages[index];
index += 1;
```

Starting at index 2, both versions read page 2 and leave the index at 3 after a successful lookup. There is a subtle difference if indexed access can observe the index or throw. In the first version the increment happens before the property is read. In the second it happens afterward.

If that timing matters, preserve it explicitly.

```typescript
const pageIndex = index;
index += 1;
const page = pages[pageIndex];
```

**Teaching objective:** Establish which value an expression produces and when its mutation becomes observable, including when a later operation fails.

## An unnecessary chain of intermediate variables

```typescript
const documentTitleValue = document.title;
const trimmedDocumentTitleValue = documentTitleValue.trim();
const trimmedDocumentTitleLength = trimmedDocumentTitleValue.length;
const hasNonEmptyDocumentTitle = trimmedDocumentTitleLength > 0;
```

If the only question is whether the title contains a non-whitespace character, the reader can answer it directly.

```typescript
const hasTitle = document.title.trim().length > 0;
```

If the trimmed title also appears in a preview, retaining it as `trimmedTitle` can show that the preview and the check use the same value. A separate name for every mechanical step still adds little.

**Teaching objective:** Name an intermediate result when it gives the reader a useful concept or relationship to carry forward.

## Numerical rounding and reordered arithmetic

A layout engine allocates space for two adjacent elements, each half a pixel wide.

```typescript
const roundedSeparately = Math.round(leftWidth) + Math.round(rightWidth);
const roundedTogether = Math.round(leftWidth + rightWidth);
```

For two widths of 0.5, the first expression produces 2 pixels and the second produces 1. The decision is whether each element must occupy a rounded width or whether the combined span is rounded once.

Even when the rounding operation is implicit, grouping can matter. With JavaScript numbers, `(1e16 + -1e16) + 1` yields 1, while `1e16 + (-1e16 + 1)` yields 0 because the intermediate result loses precision.

**Teaching objective:** Identify where precision is lost and which rounding behavior the application requires before rearranging arithmetic.

## Repeated alternatives versus a generic helper

A report includes observations from the start of a window up to, but excluding, its end.

```typescript
if (observedAt < windowStart) return "before";
if (observedAt >= windowEnd) return "after";
return "inside";
```

The parallel comparisons make a deliberate asymmetry visible. A helper such as `outside(value, boundary, inclusive, upper)` would require the reader to interpret several flags to recover the same rule.

If many callers need the same classification, a single operation such as `classifyObservationTime` may let each caller rely on the complete rule. Keep the two comparisons visible inside that operation. For a nonempty window, an observation at the start belongs inside and an observation at the end belongs after.

**Teaching objective:** Preserve repetition that helps readers compare alternatives. Share a meaningful decision when consumers depend on the same rule.

## Following an operation through callbacks

A service updates an account and returns the committed receipt. An unchanged update returns its receipt without notifying connected clients. Notifications are best-effort refresh hints. Delivery happens independently, and delivery failure does not invalidate a committed update.

In the existing implementation, `withAccount`, `withPermission` and `withUpdate` return the result of their respective callbacks. After commitment, `afterUpdate` invokes its callback only for a change and always returns the receipt. The callback submits a hint through `refreshHints.enqueue`, a synchronous operation that never throws. Establish where each guarantee survives the simplification.

```typescript
return withAccount(id, account =>
  withPermission(account, actor, () =>
    withUpdate(account, update, result =>
      afterUpdate(result, () =>
        refreshHints.enqueue(result)
      )
    )
  )
);
```

Indentation is only one part of the difficulty. The reader needs to discover which function acquires resources, which one persists the update, whether a callback can run repeatedly and whether notification occurs before or after commitment.

Suppose loading and permission selection can happen explicitly, while the repository enforces the final update authority and commits the change.

```typescript
const account = await accounts.get(id);

await authorizeUpdate(actor, account);

const result = await accounts.update(actor, account, update);

if (result.changed) {
  refreshHints.enqueue(result);
}

return result;
```

The caller can now see when a hint is submitted and which value is returned. If the original operation waits for delivery, propagates delivery failures or guarantees eventual notification, this alternative changes the contract. Preserve those responsibilities before considering the simplification complete.

A callback can clarify the persistence portion of the same operation. The following excerpt shows only that portion. Submission of any hint and the return of the receipt still follow a successful commit.

```typescript
const result = await database.transaction(async tx => {
  const account = await accounts.lock(tx, id);

  await authorizeUpdate(actor, account);

  return accounts.apply(tx, account, update);
});
```

Here the callback describes work that belongs to a transaction. The surrounding operation owns commitment and rollback.

If the transaction can retry its body, an irreversible external action inside the callback could occur more than once. Keep such actions within an appropriate delivery mechanism.

Compare the reader's ability to predict behavior in each arrangement. Flattening control flow at the expense of resource safety or transactional correctness is an unsuccessful simplification.
