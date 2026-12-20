# Visual Hierarchy · comparisons

## Which fact matters

![Three departures with the same labels, values and alignment. The first emphasizes labels, the second all values and the third only the departure time.](../assets/values.png)

Find the platform, then find the time. A stable starting column can help when locating an unfamiliar field. Emphasizing all values can help comparison. An imminent departure can justify making the time especially prominent. The [editable study](../assets/values.html) varies weight and color together in C. It does not isolate hue.

## Ordinary work and an incident

Signalroom is a fictional service monitor. Compare the same overview at the same width. A period of elevated latency does not itself establish an outage. Here the service reports the outage separately.

![Six healthy services in a dark console. All services are healthy, no uploads are waiting.](../assets/signal-normal.png)

![Storage is unavailable and uploads are queued. Every healthy status, trend and summary value also receives strong color.](../assets/signal-loud.png)

![Identical incident with calmer healthy states and summary values. The storage row and the incident summary retain their emphasis.](../assets/signal-balanced.png)

![Same incident with even routine values and trends receding.](../assets/signal-quiet.png)

In the three incident views, the geometry, wording, amber treatment and data stay fixed. Find the affected service and the next action. Then compare API and Search latency. The quietest version may make triage easier while making routine comparison harder. Preserve the detail required by the actual task. The trend lines have separate scales and cannot rank services by absolute latency. The missing storage value is unknown, not zero.

Compare normal and incident views separately to inspect what remains stable through a change in priorities. These are rendered examples. None measures gaze, search time or operator preference.

## One palette three priorities

Porter is a desktop file utility. Find what is in flight, where it is going and what pressing Send would do.

![The utility title and three totals occupy the first part of the window above a transfer and a prepared delivery.](../assets/porter-overview.png)

![Sending to Office and its progress lead the page. A different file is ready to go to Edit suite.](../assets/porter-work.png)

The second treatment promotes the recipient from a 24 px heading below the totals to a 30 px heading near the top. Larger type and more space make the filename stand out. The bar grows from 6 to 10 px. Summary remains in the header. Check the cost of hiding the counts for someone reconciling today's deliveries.

![A request from Office leads the left column. The transfer to Office remains visible underneath.](../assets/porter-request.png)

The request changes the state. Decline and Accept have equal treatment. The question, file names and consequence have room together. Does the filled Send command still compete too strongly? Its recipient is different. If the next outgoing delivery can wait, consider deferring it while the person decides.

The palette stays fixed. Several other cues change together. These snapshots are alternative arrangements, not a safe animation sequence. Inserting the request above a live transfer would move Pause. Protect an active target before adopting that change.

## Inspect the studies

Use 924 CSS pixels for the departure board. The incident views use 970 × 500 with full-page capture. Porter uses 920 × 600. Open the static HTML at 100% zoom and inspect the full page. The fixed renders preserve the original comparison when local fonts or available space differ. Board headings and frames explain the alternatives and are separate from the product.
