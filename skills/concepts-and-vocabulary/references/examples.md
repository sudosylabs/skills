# Concepts and Vocabulary · supplementary examples

## Words that add length without adding meaning

```typescript
const retrievedUserDataResponse =
  await retrieveUserDataResponse();
```

Depending on the established behavior, this might be expressed as:

```typescript
const profile = await loadProfile(userId);
```

The relevant improvement is the identification of the information being retrieved.

Words such as `data`, `value`, `object`, `information` and `response` are useful when they distinguish actual concepts. They become unnecessary when they simply repeat the existence of a value.

**Teaching objective:** Evaluate the information contributed by each word.

## Identical representations with different units

```typescript
const duration = 30;
const timeout = 5000;
```

An operation combines the two values.

If one represents seconds and the other milliseconds, the distinction affects correctness.

```typescript
const durationSeconds = 30;
const timeoutMilliseconds = 5000;
```

In a project with an established duration type, expressing the units through that representation may be more appropriate.

**Teaching objective:** Make relevant distinctions discoverable without unnecessarily repeating information already guaranteed by the representation.

## Names that depend on the caller's perspective

Consider:

```typescript
const localDevice = getDevice(deviceId);
const remoteDevice = getDevice(peerId);
```

These names may be appropriate within an operation running on a particular device.

However, a shared transfer record can be interpreted by both participants. What one participant considers local, the other considers remote.

If the transfer has a defined direction, `sender` and `receiver` may communicate more stable roles.

If both participants can send and receive independently, those names may also be insufficient.

**Teaching objective:** Choose vocabulary appropriate to the perspective and scope in which the concept is interpreted.

## An ambiguous Boolean argument

```typescript
copyDocument(document, destination, true);
```

Does `true` mean:

- Overwrite an existing document?
- Preserve metadata?
- Include annotations?
- Perform the operation asynchronously?

If the language supports named arguments, the caller may be able to express the distinction directly. An existing option type or a locally named value may also be suitable.

An additional configuration object or public API redesign requires its own justification.

**Teaching objective:** Evaluate the meaning available to someone reading the call.

## A descriptive rename that breaks consumers

A Python library exposes:

```python
def export_document(path, format):
    ...
```

An agent changes `format` to `output_format`.

Existing positional calls continue to work.

An independently maintained consumer uses:

```python
export_document(path, format="csv")
```

That call now fails.

This is a real compatibility consideration discussed in [Python's PEP 570](https://peps.python.org/pep-0570/).

**Teaching objective:** A name can be part of an externally observable contract. Improving its wording must account for the consequences of changing it.
