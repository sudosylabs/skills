# Design Decisions · supplementary examples

## Introducing a dependency

### Situation 1

An application needs to display a duration in a fixed, existing internal format.

```text
02:35:12
```

The operation has a small and well-defined input range, and the project's existing utilities can perform the required conversion.

Introducing a comprehensive date and time library would add installation, integration and maintenance obligations without addressing an established limitation.

### Situation 2

An application schedules recurring appointments across geographic time zones and must correctly account for daylight-saving transitions and changes in regional time zone rules.

Manually maintaining offsets would make the application responsible for information that changes independently of its code.

A suitable platform capability or maintained dependency may significantly reduce the complexity and correctness burden.

**Teaching objective:** Evaluate the responsibility acquired or delegated through a dependency. The number of lines required for the initial implementation is an incomplete measure of its cost.

## A configuration option that nobody needs to configure

An agent is implementing a retry operation.

It introduces:

```yaml
retry:
  enabled: true
  maxAttempts: 3
  initialDelay: 500
  multiplier: 2
  maxDelay: 10000
  jitter: true
```

The agent explains that this makes the implementation flexible.

But who is responsible for selecting those values?

What circumstances require changing them?

Which combinations are valid?

If the application has one known operating environment and the retry policy is determined by the behavior of the operation, internal defaults may be appropriate.

If independent deployments have materially different operating conditions, and operators need to adjust the policy without rebuilding the application, configuration may be justified.

The requirement for variability determines whether the option should be exposed.

**Teaching objective:** Every exposed choice becomes a responsibility for someone. Establish who needs that choice and what they are expected to understand.

## Choosing an appropriate user interface

This example is inspired by the UK Government Digital Service's [research into entering dates of birth](https://designnotes.blog.gov.uk/2013/12/05/asking-for-a-date-of-birth/).

Consider two requests.

> Allow users to enter their date of birth.

> Allow users to select an available appointment next month.

Both involve selecting a date.

For a date of birth, the user usually knows the answer already. A calendar that requires navigating through decades may create unnecessary effort. GDS found that direct text entry improved aspects of the experience compared with long dropdowns.

For an appointment, the user may need to compare nearby dates, availability and days of the week. A calendar can help communicate those relationships, alongside an accessible means of entering the date. [GOV.UK's date guidance](https://design-system.service.gov.uk/patterns/dates/) distinguishes these use cases.

A reusable date picker does not automatically make it the right interface for every date-related task.

**Teaching objective:** Evaluate the design through the activity the user is performing and the information they need to make their choice.

## A narrow correction versus a redesign

An existing import operation occasionally accepts duplicate records.

An investigation establishes that two import paths apply inconsistent identity rules.

One approach corrects the missing check in the affected path.

Another establishes a shared representation of record identity and updates both paths to use it.

If the issue is isolated, the existing rules are otherwise consistent, and an urgent maintenance release requires a narrowly verifiable correction, the local fix may be justified.

If conflicting definitions of identity have already caused repeated defects across several consumers, and the current assignment permits structural improvements, the shared representation may justify a more substantial change.

Consider what each approach resolves, what it leaves behind and what must be verified before it can be delivered.

**Teaching objective:** Evaluate both the cost of intervention and the cost of preserving the existing design.

## When an experiment is worth conducting

A team is considering replacing an existing image-processing pipeline with a native implementation.

The proposed replacement is expected to improve performance.

Before committing to the replacement, investigate:

- Whether image processing contributes significantly to the reported delay.
- Whether the proposed implementation can operate on representative images.
- Whether conversion and transfer costs reduce the expected benefit.
- Whether equivalent output quality can be preserved.

A focused comparison using the most demanding supported workload might resolve the decisive uncertainty without requiring a complete rewrite.

If the investigation establishes that decoding is responsible for only a small fraction of the delay, replacing the decoder may offer little benefit.

If the existing pipeline dominates processing time and a representative experiment demonstrates substantial improvement without unacceptable differences, the replacement deserves further consideration.

**Teaching objective:** Choose the smallest authorized investigation that can materially influence an expensive decision.

## Identical inputs with different intentions

This example is inspired by Amazon's [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/).

Consider an application that allows users to create virtual machines.

An agent wants to avoid duplicate creation when a request is retried.

It proposes calculating a hash of the request parameters and rejecting subsequent requests with an identical hash.

That appears reasonable until we consider that a user might deliberately create two machines with identical specifications.

The parameters describe the requested machine. They do not necessarily identify the user's intention to perform a particular operation.

A caller-provided operation identifier could distinguish retries from independent creation requests.

This introduces additional storage, coordination and lifecycle responsibilities. Those costs may be justified because the system must distinguish two legitimate operations that appear identical when examining their parameters alone.

**Teaching objective:** Establish which information determines the required behavior before selecting a seemingly convenient mechanism.

## Comparing a shared execution mechanism with direct calls

An application uses a command dispatcher for opening, renaming, deleting and exporting documents.

A contributor proposes replacing it with direct function calls because the dispatcher requires registration and several intermediate types.

Trace what a direct call would need to preserve.

Opening a document may require only selecting the correct handler. Renaming and deleting may participate in undo history, keyboard shortcuts, menus and scripting. Exporting may run asynchronously and support cancellation.

A direct function is a credible replacement for an operation that needs none of the dispatcher's additional capabilities.

If several entry points depend on command availability, undo registration and consistent execution, removing the dispatcher could distribute those decisions across the application.

Consider whether the dispatcher can retain its useful responsibilities while individual operations become easier to implement and understand.

If the dispatcher's only remaining responsibility is calling a function already available to its single consumer, removing it may be the complete improvement.

Establish which complexity belongs to the supported behavior and which follows from the chosen mechanism.
