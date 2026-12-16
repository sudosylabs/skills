# Independent Expectations · supplementary examples

These constructed examples illustrate how the source of an expectation changes what a check can establish. Use the obligations and evidence applicable to the project being examined.

Choose a case by the question you need to resolve.

- [A migration whose rewritten tests preserve the wrong behavior](#a-migration-whose-rewritten-tests-preserve-the-wrong-behavior)
- [A reference checker that shares the production parser](#a-reference-checker-that-shares-the-production-parser)
- [An existing consumer that reveals an undocumented obligation](#an-existing-consumer-that-reveals-an-undocumented-obligation)
- [A snapshot test recording an existing defect](#a-snapshot-test-recording-an-existing-defect)
- [A requirement that permits multiple correct outputs](#a-requirement-that-permits-multiple-correct-outputs)
- [A property that depends on a domain assumption](#a-property-that-depends-on-a-domain-assumption)
- [Expected results for a nondeterministic operation](#expected-results-for-a-nondeterministic-operation)
- [An independent reviewer working from the original request](#an-independent-reviewer-working-from-the-original-request)
- [Comparing character sequences](#comparing-character-sequences)
- [An independent temperature expectation](#an-independent-temperature-expectation)
- [What sorted output must preserve](#what-sorted-output-must-preserve)
- [A CSV round trip](#a-csv-round-trip)
- [Comparing service responses](#comparing-service-responses)
- [Active records in any order](#active-records-in-any-order)

## A migration whose rewritten tests preserve the wrong behavior

A document service moves to a new storage engine. Its previous integration test saved a document, opened it through a second client and compared its contents, title and revision with the submitted values. The replacement test checks that the new save operation returns success.

Both suites pass against their respective implementations. A contributor reports that the migration preserves document behavior.

Recover the original test's obligations before comparing pass counts. Suppose the first client saves revision 8 of a document titled “Winter” with the text “Snow”. Start with a fixture created independently of either storage engine.

| Observation | Existing service | Replacement |
|---|---|---|
| Save succeeds | Yes | Yes |
| Text read through a fresh client | Snow | Snow |
| Title | Winter | Untitled |
| Revision | 8 | 8 |

The old client's successful read and the agreed preservation of titles establish a discrepancy that the new success assertion cannot detect. A second read from the writer's own in-memory object could also conceal it. Compare through the supported consumer after the operation's promised completion point.

Suppose the migration deliberately replaces numeric revisions with opaque tokens. Exact equality with 8 would now reject a permitted change. If the consumer must still detect conflicting edits, check whether a client holding the earlier token can overwrite the newer revision. Preserve a separate title check. The decision to change revision representation settles nothing about titles.

## A reference checker that shares the production parser

An importer must preserve the fields in records produced by a supported partner. The reference checker uses the same parser as the importer.

```python
def import_records(text):
    records = parse_records(text)
    return store(records)


def expected_records(text):
    records = parse_records(text)
    return normalize(records)
```

The partner specifies that an escaped separator inside a field represents a literal separator. A known example has two fields, the identifier `7` and the title `North|West`.

```text
7|North\|West
```

Suppose the parser splits at every separator and keeps only the first two pieces. Both paths lose “West”. Comparing their outputs cannot establish that the title survived import.

Write the expectation directly from the partner's example. Read the stored record through the supported retrieval interface and compare the title with `North|West`. A second parser is unnecessary for this case.

If the question concerns how storage treats already parsed records, supply those records directly. Sharing a parser elsewhere does not invalidate a check that makes no claim about parsing. State which part of the operation the comparison covers.

## An existing consumer that reveals an undocumented obligation

An API describes its timestamps as ISO-formatted. A replacement normalizes all timestamps to UTC. The following values describe the same instant.

```text
2026-03-10T00:30:00+02:00
2026-03-09T22:30:00Z
```

A reporting application currently assigns each transaction to the date written in the timestamp. It puts the first representation in the March 10 report and the second in the March 9 report.

The existing consumer establishes that replacing the representation can change a report. Look for an approved reporting rule, a supported integration contract or a previously accepted report containing an event near midnight. A midday example where both dates agree cannot distinguish the rules.

If the commitment is to preserve the date at the transaction's original location, comparing instants alone misses the loss. Check the report for the applicable date and whether the consumer still has enough information to determine it. The original offset is one possible way to convey that information.

If the reporting policy explicitly requires UTC dates, the earlier grouping may itself be incorrect. Establish whether the migration includes that correction. A supported consumer may still need a transition even when its current result is wrong.

## A snapshot test recording an existing defect

A renderer's stored snapshot contains these amounts.

```text
Subtotal: 100.00
Tax:       20.00
Total:    100.00
```

A contributor changes the total to 120.00. The snapshot test fails.

Locate the input that produced the snapshot. Determine whether the subtotal includes tax, whether the tax line is informational and whether adjustments, credits or prior payments apply. Inspect what the snapshot was approved to establish. Approval of a page layout may leave the example amounts unexamined.

Suppose the order fixture specifies a tax-exclusive subtotal of 100.00, a tax of 20.00 and no other adjustments. An accepted invoice for the same order establishes a total of 120.00. The old snapshot preserved an incorrect amount. Check the remaining differences before updating it. A correct total would not justify an unrelated change to the currency or layout.

If the agreed subtotal already includes the 20.00 tax, adding it again would be incorrect. If the renderer is required to reproduce amounts supplied by another service, check the supplied total before deciding where a correction belongs.

A snapshot records a particular observation. Replacing it with the latest output cannot settle which amount the invoice owes.

## A requirement that permits multiple correct outputs

A route planner promises a shortest route by distance. The complete directed network for this example contains four connections.

```text
A → B     4 km
B → D     6 km
A → C     7 km
C → D     3 km
```

The reference returns `A → B → D`. The candidate returns `A → C → D`. Both routes have length 10 km. Enumerating this small network establishes that those are the only routes from A to D. Neither is shorter.

Check that the route starts at A, ends at D, uses permitted connections and has the minimum distance. A comparison of distance alone could accept a route with an invented connection. Exact equality with the reference would wrongly reject the other valid route.

Now add a direct connection from A to D of 10 km. If the agreed rule prefers fewer transfers among equally short routes, the direct route wins. If that preference is absent, any of the three routes remains acceptable.

For a large network, relying on the production route planner to establish the minimum can reproduce its error. A small independently enumerated network can settle a disputed rule without implementing a second general-purpose planner.

## A property that depends on a domain assumption

An agent proposes checking that adding an item with a positive price can never reduce the amount payable.

This store applies a discount of 15 when the subtotal reaches 100. There are no other adjustments.

| Cart | Subtotal | Discount | Payable |
|---|---:|---:|---:|
| Original | 95 | 0 | 95 |
| Add an item priced at 5 | 100 | 15 | 85 |

The proposed check reports a failure even though the promotion worked. The new item increased the subtotal by 5 and activated a discount of 15.

The price list establishes the subtotal. The approved promotion terms establish when the discount applies. Check those obligations separately, including whether the threshold itself qualifies. A subtotal of 101 cannot distinguish “at least 100” from “more than 100”.

If the operation computes only a sum of unchanged positive line prices, adding a positive line must increase that sum. The original property becomes useful once it is applied to the quantity and conditions for which it holds.

## Expected results for a nondeterministic operation

A scheduler assigns two tasks to available workers. Each worker has capacity for one task. Workers A and B can process images. Only B can process video.

For two image tasks, either assignment below satisfies the stated obligations.

| Assignment | Image 1 | Image 2 |
|---|---|---|
| Reference run | A | B |
| Candidate run | B | A |

Observe the complete set of assignments. Each requested task must appear once, each assigned worker must be eligible and neither worker may exceed capacity. Counting two assignments alone could conceal assigning the same task twice.

Replace Image 2 with a video task and require both tasks to be assigned in this round. The video must now go to B, leaving A for the image. Worker identity becomes consequential without requiring a fixed assignment for every input.

When comparing two schedulers, supply equivalent task arrivals and worker availability. Replaying a captured availability sequence can isolate the scheduling decision. It does not establish that the live availability feed is accurate.

If the project promises a specific tie-breaking rule for reproducible schedules, use that rule to evaluate otherwise interchangeable assignments. Repeating a result under one fixed random seed cannot establish the promise on its own.

## An independent reviewer working from the original request

A user asks to reduce repeated network requests while ensuring that successful edits are visible immediately. The implementation introduces a five-minute cache.

The author asks a reviewer to verify that entries expire after five minutes and concurrent access is safe. Those checks could pass while a successful edit remains invisible for the entire five minutes.

Give the reviewer the original objective, the supported read and edit operations, the meaning of successful completion and any accepted freshness policy. Ask what observations would establish the requested behavior.

A representative check can start with the record titled “Draft”.

1. Retrieve the record to populate the cache.
2. Retrieve it again without editing and observe whether another network request occurs.
3. Save a change to “Published” and wait for the established success signal.
4. Immediately retrieve the same record through the ordinary consumer.
5. Check that the consumer sees “Published” without waiting for expiration.

Use a baseline or an established request budget to judge the reduction in traffic. The edit and subsequent read establish freshness for this path. Inspecting the cache entry alone would leave the consumer's result unknown.

The reviewer can then examine how the change handles both obligations. Updating the cached value and invalidating it before a fresh read may both satisfy the visibility requirement. If the user also explicitly requires expiration after five minutes, check expiration separately.

A reviewer who has already read the solution can still recover an independent expectation from the request and consumer. A new reviewer given only the author's preferred mechanism may inherit the same omission.

## Comparing character sequences

Consider a utility intended to compare the textual contents of character sequences, adapted from a defect in Apache Commons Lang.

```java
String first = "abc";
StringBuilder second = new StringBuilder("abc");
```

Both objects represent the same sequence of characters.

Suppose the utility delegates comparison to the first object's `equals` implementation.

```java
return first.equals(second);
```

The concrete `String` implementation returns `false` when compared with the `StringBuilder`.

A test generated from the existing behavior might assert:

```java
assertFalse(StringUtils.equals(
    "abc",
    new StringBuilder("abc")
));
```

The test passes against the defective behavior and fails when the utility is corrected to compare textual contents.

Establish the meaning of equality required by the utility's contract.

If the operation promises content comparison across supported character sequence implementations, changing the representation while preserving the characters should preserve equality.

```java
assertTrue(StringUtils.equals("abc", "abc"));

assertTrue(StringUtils.equals(
    "abc",
    new StringBuilder("abc")
));

assertTrue(StringUtils.equals(
    new StringBuilder("abc"),
    "abc"
));

assertFalse(StringUtils.equals(
    "abc",
    new StringBuilder("abd")
));
```

The expectation follows from the required meaning of content equality.

If another operation deliberately requires equality between objects of the same concrete type, the appropriate expectation may differ.

Examine the governing semantics before preserving or replacing a conflicting assertion.

## An independent temperature expectation

Consider a function converting Celsius to Fahrenheit.

```python
def celsius_to_fahrenheit(value):
    return value * 9 / 5 + 32
```

A test might repeat the calculation.

```python
expected = value * 9 / 5 + 32

assert celsius_to_fahrenheit(value) == expected
```

This can detect some accidental changes to the implementation. It provides limited protection against a mistake in the formula repeated in both places.

Independently established reference values can examine the calculation through a different source.

```python
assert celsius_to_fahrenheit(0) == 32
assert celsius_to_fahrenheit(100) == 212
assert celsius_to_fahrenheit(-40) == -40
```

A relationship between executions can establish another kind.

```python
initial = celsius_to_fahrenheit(10)
increased = celsius_to_fahrenheit(20)

assert increased - initial == 18
```

This relationship examines the scale of the conversion. An incorrect constant offset could still satisfy it.

Choose evidence that can distinguish the particular mistakes relevant to the calculation.

Where appropriate, use independently established examples, hand-derived results, an alternative formulation, a trusted reference or a property derived from the governing rule.

For numerical operations, establish the applicable units, precision, rounding rules, tolerances and points at which intermediate values are rounded.

A more precise implementation cannot resolve an incorrectly specified calculation.

Avoid introducing an alternative calculation solely to create the appearance of independence. Examine whether the alternative shares the same interpretation, formula, data source or conversion that could contain the suspected error.

Simple reference cases may provide sufficient evidence without requiring another general-purpose implementation.

## What sorted output must preserve

For example, consider an operation that sorts a collection of numbers.

Several independently checkable properties follow from an ascending sort that must preserve every occurrence.

- Adjacent elements appear in nondecreasing order.
- Every input value occurs the same number of times in the output.
- Sorting an already sorted collection preserves its sequence of values.

Checking only the first property would allow an implementation that always returns an empty collection.

Checking only preservation of values would allow an implementation that returns its input unchanged.

Checking only that a second application leaves the result unchanged would permit several incorrect operations.

Determine which combination of properties expresses the relevant obligation.

Where the operation supports transformations with predictable consequences, compare related executions.

For an aggregate that represents the total size of a collection of ordinary files, adding a file of known size should increase the total by that size.

If the operation instead measures physical storage after compression or deduplication, that relationship may no longer hold.

## A CSV round trip

Consider a simplified implementation for encoding and decoding comma-separated fields.

```python
def encode(fields):
    return ",".join(fields)

def decode(text):
    return text.split(",")
```

A textual round trip can succeed.

```python
text = "Lagos,Paris, France"

assert encode(decode(text)) == text
```

The same implementation fails to preserve a collection containing a field with a comma.

```python
fields = ["Lagos", "Paris, France"]

assert decode(encode(fields)) == fields
```

The decoded result contains three fields.

```python
["Lagos", "Paris", " France"]
```

The first check establishes that the supplied text can be reconstructed after splitting and joining it.

The second examines whether the original field boundaries survive encoding and decoding.

If the promised behavior is preservation of the original fields, the semantic distinction between those two fields matters.

Now suppose both operations are changed to use a private escaping convention. They may reconstruct the original fields perfectly while producing files that other CSV implementations cannot interpret correctly.

If the format is intended for interchange, examine the representation against an applicable format specification, independently produced examples or a supported external consumer.

For example, a CSV representation of the original two fields can be:

```csv
Lagos,"Paris, France"
```

A reader using the agreed CSV conventions should recover exactly two fields.

If the representation is an internal format with no external compatibility requirement, a different encoding may legitimately satisfy the obligation.

Determine whether the operation must preserve exact bytes, represented values, relationships, ordering, identity, externally observable behavior or some combination of these.

A successful round trip establishes only the properties that the comparison examines.

## Comparing service responses

Consider a service being migrated from one implementation language to another.

The existing service serializes a structured message and supplies the resulting text to another system.

The two implementations produce the following representations.

```json
{"message":"caf\u00e9"}
```

```json
{"message":"café"}
```

A JSON parser can recover the same message from both representations.

If the consumer receives parsed JSON values, this difference may be immaterial.

If the serialized text itself becomes part of a prompt, signed representation, stored artifact or another operation that depends on the exact bytes, comparing only the decoded values may conceal a consequential difference.

Establish which representation reaches the consumer and what the compatibility obligation requires.

## Active records in any order

Consider an operation that returns every active record exactly once without guaranteeing order.

```text
Expected records: A, B, C
Observed records: C, A, B
```

An exact sequence comparison would reject the observed result.

If order is unrestricted, examine the identity and multiplicity of the returned records.

```python
from collections import Counter

assert Counter(record.id for record in result) == Counter(
    ["A", "B", "C"]
)
```

A set comparison would discard information about duplicate records and could accept an incorrect result.

If the operation promises to preserve insertion order, the exact sequence becomes consequential and should be examined.

Apply the same reasoning to internal function names, algorithms, data structures, allocation strategies, error wording and interactions between components.

An independently written check can impose an unsupported implementation requirement just as easily as a test written alongside the implementation.
