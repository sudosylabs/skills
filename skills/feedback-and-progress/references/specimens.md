# Feedback and Progress · studies

## Follow the recipient

Open [Porter's delivery exercise](../assets/delivery.html). These local exercises run in memory with fictional events. Reset to compare a nearby case. The study controls can advance a peer while sender details are hidden.

1. Send a request. Decline it and inspect Office. Reset, send again and approve.
2. Transmit 0–60, lose the connection, reconnect and repeat 40–60. Compare the traffic count with the unique data held by Office. Transmit 60–100.
3. Before verifying, inspect the available files. The bar is full and the library is empty.

![One hundred MB acknowledged after 120 MB transmitted. Office has no available file yet.](../assets/verify.png)

4. Hide details. Verify and save on Office. Lose the receipt. Reopen details. Compare the sender with Office's library.

![Delivery remains unconfirmed at the sender while Office has one Archive.zip under offer-17.](../assets/missing.png)

5. Check delivery. Deliver the replacement receipt. Verify one file still exists. Checking this offer retrieves its outcome without a new approval or distribution. Compare a fresh run without retransmission. Both can end with one available file.

In this example each integer represents one MB. Office acknowledges received ranges immediately and verification is a separate simulated event. The library stores one result per offer. This demonstrates neither real transport durability nor the safety of retrying an arbitrary service. A product without an outcome lookup owes an honest explanation of uncertainty.

## Check before starting again

In the [delivery exercise](../assets/delivery.html) submit, approve and transmit both ranges. Compare these paths.

- Verify and save, lose the receipt, then check delivery. Deliver the replacement receipt. Office should still have one file under the original identity.
- Instead of verifying, close the offer without saving or replying. Check delivery. Office has a terminal record for that specific offer and no file. Starting another offer requires fresh approval.
- In either case enable Lookup unavailable before checking. Compare the sender with Office. The sender cannot tell those outcomes apart. Restore lookup and check again.

![The authoritative closed offer permits a new request without claiming that an unavailable lookup proves absence.](../assets/absent.png)

![The lookup is unavailable even though Office already saved the original.](../assets/uncertain.png)

While the earlier result is uncertain, deliberately prepare a different offer and send it. Accept, upload, verify and deliver the receipt. The exercise saves another copy under a new identity. A check of the first offer would not have done so.

![Two separately approved operations produce Archive.zip and Archive (2).zip under distinct offer identities.](../assets/duplicate.png)

This exercise models one current offer at a time. Preparing another retires the sender's previous view. Office retains its records. Treat the second offer as a deliberate comparison, not a recommended automatic retry.

## Separate writes from replies

Open [Relay preferences](../assets/ordering.html). Save Office laptop, keep typing Office laptop — Paris, then finish the first save. Compare the input, saved name and stored value. The next save can now submit the newer text.

Issue On then Off. Apply 2, deliver reply 2, apply 1, deliver reply 1. Read the last confirmation and the actual Office state. Reset, choose Reject older revisions before issuing changes and repeat.

![Arrival order leaves Office On even though the latest requested value and visible confirmation say Off. The name draft remains unsaved.](../assets/late.png)

![Rejecting the superseded revision keeps Office Off with the same visible confirmation.](../assets/ordered.png)

As a control, apply 1 and 2 in order but deliver reply 2 before reply 1. The last earlier reply should not replace the newer confirmation. This example deliberately exposes the danger of presenting only the latest confirmation. It models one writer and two server policies. A product should reconcile a consequential discrepancy before someone relies on the result.

## Reconcile and correct

Keep the arrival-order comparison open after both writes and replies. Check effective access. Office reports On although the last confirmation was Off. Ask for Off again, apply the new request and deliver its reply. Recheck Office. The discrepancy clears only once the intended rule is established.

![A check reveals the mismatch and offers Request Off again without first turning access on.](../assets/reconcile.png)

Try On, Off, On. Apply 3, 1, 2 and deliver replies 1, 3, 2. Request On should still look unavailable in the original controls. Check the effective rule and use the explicit correction. Verify request 4 independently. This bounded example waits for all replies before checking. A lost reply needs a separate lookup or timeout policy. A real permission surface should reconcile automatically where the risk justifies it.

## Reverse a transition

Open [Field notes](../assets/motion.html). Try Show inspector and Hide inspector before the panel settles. Slow inspection gives time to reverse. Compare Queue every change, Reverse from here and Ease into place. Switch recordings during movement. Check the target after a rapid sequence.

![Reduced motion shows Ferry interview with its correct location, saved favorite and no queued transitions.](../assets/motion.png)

Save a favorite, close with Escape and select the other recording. Check both the saved collection and the focused destination. Turn on reduced motion midway. The requested panel state should settle immediately without changing the saved collection. System reduced motion also suppresses the exercise animation. See [the motion reference](motion-and-transitions.md) for what the timing evidence can establish.
