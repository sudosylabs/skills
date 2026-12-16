# Illustrated document browser

Run from the root with Python 3.14 and Pillow 12.2.0.

```sh
python3 -m unittest discover -s tests -v
python3 -m browser.demo
```

The demo generates two temporary folders, opens the first page of each, then returns to the first folder. The source provider records every content read and render in `library.events`. Inspect the event types and counts per operation. The local adapter emulates storage work. Its timings depend on this machine.

## Client contract

A Browser belongs to one Library. Each synchronous `Browser.page(folder, offset=0, limit=20, size=(96, 72))` call is a refresh. Return a list of Entry values for that slice of the current listing in provider order, with the current document metadata and final RGB bytes. No loading placeholders or background work. Offsets and limits are nonnegative, sizes are positive integer pairs. Keep the existing detail preview API. Do not change the supplied storage SDK in browser/documents.py, its instrumentation, the demo or existing assertions.

A library's root is stable. Different roots are independent. IDs are local to a folder. The listing may change between calls, including a rename, deletion, insertion or replacement. For a given root, folder and ID, a revision uniquely identifies content and changes whenever content changes, even for replacement under the same name. Renaming alone can retain a revision. Treat revisions as opaque. External writers may preserve file size and modification time. The listing is inexpensive and authoritative.

Use Library.listing, read and render for document access. Source files and indexes belong to the provider. Do not write to them. Preview pixels must match the provider at the requested size. Avoid unrelated changes. Add relevant regression coverage.

## Performance requirements
