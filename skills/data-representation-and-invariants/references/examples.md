# Data Representation and Invariants · supplementary examples

Choose a case by the question you need to resolve.

- [An arbitrary sentinel value](#an-arbitrary-sentinel-value)
- [An allocated buffer and its meaningful contents](#an-allocated-buffer-and-its-meaningful-contents)
- [Information lost through time conversion](#information-lost-through-time-conversion)
- [An invariant invalidated through another reference](#an-invariant-invalidated-through-another-reference)
- [A database constraint that establishes less than expected](#a-database-constraint-that-establishes-less-than-expected)
- [Reconstructing structured information from a display value](#reconstructing-structured-information-from-a-display-value)
- [A historical value and a derived value](#a-historical-value-and-a-derived-value)

## An arbitrary sentinel value

```typescript
const timeout = -1;
```

The application interprets `-1` as having no timeout.

Another operation interprets negative values as invalid input.

A third operation multiplies the duration by 1,000 to convert seconds to milliseconds.

The special meaning now depends on every consumer recognizing the sentinel and handling it before performing ordinary arithmetic.

A representation that distinguishes a finite duration from the absence of a timeout may simplify those operations.

However, an external API may require `-1` as part of its established contract. The conversion can remain at the appropriate boundary without requiring every internal consumer to understand that convention.

This is related to [Abseil's guidance on sentinel values](https://abseil.io/tips/171) and [Python's PEP 661](https://peps.python.org/pep-0661/), which demonstrates why a distinct sentinel can also be useful when ordinary absence is itself a legitimate value.

**Teaching objective:** Establish whether an exceptional value is an intentional part of the representation and how its meaning survives ordinary operations.

## An allocated buffer and its meaningful contents

A buffer contains 4,096 allocated bytes, of which 730 represent the current message.

An agent passes the complete buffer to a consumer that expects the message contents.

The available storage and the logical message have different lengths.

Establish which portion of the storage contains meaningful information, how that portion is determined and which operations can modify it.

Using a bounded view or an appropriate slice may communicate the distinction directly. Copying the entire message may be unnecessary when the lifetime and ownership of the underlying storage allow a view.

**Teaching objective:** Distinguish the physical storage available from the logical information represented within it.

## Information lost through time conversion

An application schedules an appointment for 9:00 every Monday in a particular geographic location.

An agent converts the first occurrence into a universal timestamp and generates subsequent occurrences by adding fixed seven-day intervals.

The schedule may shift relative to the intended local time when the regional clock changes.

A fixed instant and a recurring local-time rule express different information.

Establish whether the application needs a particular moment, a calendar date, a duration or a recurring rule, and which time-zone information is necessary to preserve that meaning.

**Teaching objective:** Choose a temporal representation according to the behavior that must survive future operations.

## An invariant invalidated through another reference

An application creates a collection of unique document identifiers.

The constructor validates that no duplicates exist, then stores the collection supplied by its caller.

The caller retains a mutable reference and subsequently adds a duplicate identifier.

The representation no longer satisfies the property established by its constructor.

Depending on the language and circumstances, the operation could acquire ownership, make a defensive copy, use an immutable representation or restrict the available modifications.

Examine the cost and actual guarantees of each approach. A shallow copy may still share mutable nested information.

**Teaching objective:** Establish whether an invariant survives the operations and references capable of changing the underlying information.

## A database constraint that establishes less than expected

A database includes:

```sql
CHECK (quantity > 0)
```

The application assumes that every record contains a positive quantity.

Under PostgreSQL's constraint semantics, an absent quantity may still satisfy the check.

If a quantity is mandatory, its presence and accepted range must both be established.

If the application supports records awaiting a quantity, an absent value may be legitimate.

**Teaching objective:** Verify the actual semantics of the mechanism enforcing a constraint and preserve valid absence where required.

## Reconstructing structured information from a display value

An application stores a person's full name as a single string.

It later attempts to recover given and family names by splitting the string at its first space.

Some names cannot be correctly interpreted through that rule.

Conversely, an application that requires every person to provide exactly two name components may prevent legitimate names from being represented correctly.

Establish which components the application genuinely needs, how they are obtained and whether preserving the original information is necessary.

**Teaching objective:** Additional structure can introduce incorrect assumptions about the domain just as easily as insufficient structure can discard information.

## A historical value and a derived value

An order contains the name of the product that was purchased.

The product catalog also contains the current product name.

An agent recognizes duplicated information and replaces the order's stored name with a reference to the current catalog entry.

Renaming a product now changes how historical orders appear.

If the order must preserve the information presented at purchase time, the stored name represents an independent historical fact.

If the application intentionally displays the latest catalog information, deriving it from the current product may be appropriate.

**Teaching objective:** Establish whether apparently redundant information represents the same fact at the same point in time.
