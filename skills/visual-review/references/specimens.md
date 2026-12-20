# Visual Review · studies

- [Two differences](#two-differences)
- [The same design with harder content](#the-same-design-with-harder-content)
- [Two tabs and no answer](#two-tabs-and-no-answer)
- [Review a complete window](#review-a-complete-window)

Harbour is a fictional check-in desk. Staff use the list to decide which vehicle still needs measuring. Open [the list](../assets/boarding.html) with `#approved`, `#shifted`, `#detached`, `#demanding` or `#revised` and reload after changing the fragment. The fixed renders use 760 × 480 at 1×.

## Two differences

Study the approved list. Decide whose trailer needs measuring.

![Three bookings. The trailer warning sits directly beneath Tom Reyes, well above Ife Bello.](../assets/approved.png)

Now ask the same question of two revisions.

![The same list with all of its content slightly lower in the window.](../assets/shifted.png)

![The same list with the trailer warning closer to Ife Bello than to Tom Reyes.](../assets/detached.png)

| Render | Warning below Tom | Warning above Ife | Pixels that differ from approved |
| --- | --- | --- | --- |
| Approved | 4 px | 47 px | 0 |
| Shifted | 4 px | 47 px | 15,922 |
| Detached | 32 px | 19 px | 4,364 |

Distances run between the row and text boxes, so visible gaps are slightly larger. The count includes any pixel whose color changed. A tolerance changes the totals. Here, ignoring differences of 25 or less in every channel leaves 14,116 and 3,698. The smaller total still belongs to the more consequential change.

The approved render deliberately omits the line between Tom and Ife so that distance alone carries the association. A finished product could keep that line. These images establish the geometry. Whether staff would actually measure the wrong vehicle needs observation.

## The same design with harder content

The arrangement below matches the approved one. Only the bookings changed.

![Two bookings read Margarethe Lindqvist-Anderss… with nothing to tell them apart except their deck.](../assets/demanding.png)

One booking is a bicycle and the other a car with a trailer. The deck differs, but that does not say which vehicle is which. Report this against the design's fixed name column. The implementation reproduced it accurately.

![Both names wrap, showing bicycle and car and trailer. Lines separate all three bookings.](../assets/revised.png)

The revision wraps names and restores the missing line. It spends height to do so. The first two bookings grow from about 39 px to 46 px. Check a full sailing before accepting that cost. Moving the vehicle into its own column could meet the same need with shorter rows.

## Two tabs and no answer

Folio keeps documents in tabs. The page text below never names the document, so the strip has to answer. Cover the second and third windows and decide what is open in the first.

![Three windows. Four tabs with one darker. Two tabs with one darker. Two tabs where Plan is white and continuous with the page.](../assets/tabs.png)

In the first window Plan stands out because three others match. The second uses exactly the same colors for the same states. Nothing matches anything now. Plan may be darker because it is open, or Minutes lighter for the same reason. The third joins the open tab to its page, so the answer comes from the connection and does not depend on counting.

A design presented with four tabs would pass a quick review. The number of items was the hidden condition. John Gruber raised this objection to [the two-tab case in Safari 15](https://daringfireball.net/2021/10/the_tragedy_of_safari_15_quote_unquote_tabs). His was a published critique and not a measurement of how many people chose wrongly. Neither is this original study.

Another remedy might suit another product. A check beside an item in a short menu also states the relationship outright. If the strip always holds at least four fixed items, the first treatment may be sufficient. Verify that the product enforces it.

Open [the strips](../assets/tabs.html) to change the colors. The capture is 760 × 400.

## Review a complete window

Staff choose a booking in the list and act on it in the panel. They compare lengths to fill the lanes. Record length is the next step for the selected booking. Printing is occasional. Study the approved window with that work in mind.

![The approved window. Tom Reyes has a distinct green row with a dark edge, matching the panel. Lengths align on the right. Only Record length is filled.](../assets/sailing-approved.png)

Here is the build. Make your own list before continuing. Mark each entry as a required correction, a question or nothing.

![The built window. The sidebar is wider, the title and corners differ slightly, Tom's row blends with its striped neighbors, lengths align on the left and Print list is also filled.](../assets/sailing-built.png)

Each departure was also applied alone to the approved window and compared with it.

| Departure | Pixels alone | Judgment |
| --- | --- | --- |
| Sidebar 192 px, was 184 | 26,856 | Nothing to correct. The list keeps its columns and nothing is cut. |
| Selected row nearly matches the stripe | 23,343 | **Correct first.** The panel has lost its visible source. |
| Lengths align left | 4,277 | **Correct.** 11.4 and 4.4 no longer line up by place value. |
| Print list filled | 2,992 | **Correct.** An occasional command now equals the next step. |
| Title 25 px, was 24 | 2,427 | Nothing, unless the type scale is binding. Then 25 is not a step in it. |
| Corners 9 px, were 7 | 214 | The same. One token could explain every corner. |

The largest count belongs to a harmless change. The order of consequence cannot be recovered from the column of numbers.

The selection deserves the closest look. Its fill moved from #CFE5E0 to #EEF4F2 and the stripe is #F3F7F6. Tom's neighbors happen to be striped, so three rows form one pale band. A plain white row would have hidden the problem. The panel still says Tom Reyes, which limits the harm. Someone who reads the name is safe. Someone who glances at the list is not helped.

The seventh problem is missing from the table because the build copied it faithfully. State depends on hue alone in both windows. Record it against the design, as in [a flaw in the approved picture](examples.md#a-flaw-in-the-approved-picture).

![The corrected window restores the selected row, right-aligned lengths and one filled command, and adds Boarded or Waiting beside each dot. The wider sidebar remains.](../assets/sailing-corrected.png)

The correction leaves the sidebar, title and corners alone. Compare the vehicle and state columns with the build. The words took their room from the gaps between columns, and the longest vehicle still fits. A longer translation of Waiting needs another look.

Change the conditions and the answer changes. If this window must match a printed specification, the sidebar is a broken commitment. If staff never compare lengths, left alignment may be a preference. The table records a judgment for this desk.

Open [the window](../assets/sailing.html) with `#approved`, `#built` or `#corrected` and reload after changing the fragment. The captures use 1080 × 680 at 1×. The example is static. It cannot show whether choosing another row updates the panel.
