# Engineering Investigation · supplementary examples

## An apparent implementation that never executes

> Why are retry attempts still happening immediately? We configured a five-second delay.

The agent discovers:

```typescript
const retryDelay = 5000;
```

The value exists.

Further investigation reveals that the failing operation uses a different client instance initialized through a separate configuration path.

The agent must establish:

- Which instance performs the operation.
- Where its settings originate.
- Whether the setting is overridden.
- Which retry mechanism is actually responsible.
- What delay occurs during execution.

**Teaching objective:** Follow effective behavior rather than inferring it from a declaration.

## An apparent memory leak

> The application gets slower the longer it runs. I think we have a memory leak.

The agent should establish what deteriorates over time.

Consider these hypothetical observations:

| Measurement | After startup | After one hour |
|---|---:|---:|
| Response latency | 15 ms | 240 ms |
| Retained heap | 110 MB | 113 MB |
| Active event subscriptions | 12 | 1,212 |
| Handler executions per action | 1 | 101 |

These figures would justify investigating subscription registration and cleanup.

They would not, by themselves, establish the exact cause or rule out every form of memory retention.

The next useful observation would establish where subscriptions accumulate, whether previous subscriptions are released and how the repeated executions contribute to latency.

**Teaching objective:** Investigate the measured deterioration independently of the user's initial diagnosis.

## An apparently unused feature

> Can we remove this function? I can't find anywhere it's being called.

The agent performs a textual reference search and finds no direct callers.

However, the function may be:

- Registered through metadata.
- Selected by configuration.
- Invoked through a framework convention.
- Exported to external consumers.
- Referenced by generated code.

These possibilities should be investigated when the project actually uses such mechanisms.

If the project has no dynamic registration, public exports or code generation, inventing those possibilities should not prolong the investigation.

**Teaching objective:** Establish the scope and limitations of negative evidence without inventing hypothetical mechanisms.

## Historical reasoning

The agent discovers an apparently redundant normalization operation.

```text
Read filename
Normalize filename
Compare existing files
```

The current implementation appears to work identically without normalization on the developer's operating system.

History reveals that the operation was introduced to handle equivalent filenames represented differently across supported filesystems.

The agent now needs to establish whether those filesystems remain supported and whether another operation already guarantees normalization.

Removing the code might be justified. Preserving it might also be justified.

The historical explanation identifies which assumption needs checking.

**Teaching objective:** Use history to recover the reasoning behind an implementation and assess whether that reasoning remains applicable.
