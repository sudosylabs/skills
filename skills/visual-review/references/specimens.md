# Visual Review · studies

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
