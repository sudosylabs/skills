# Color and Contrast · studies

## Measure the pair

Open the [pair calculator](../assets/pairs.html) in a browser. The studies are local and use no network. Change the foreground and compare the same Office row. The white, warm and selected grounds remain fixed.

![Three grounds, a teal ramp, equal HSL lightness, two uses of purple and sampled gradients. Some examples deliberately lose contrast.](../assets/pairs.png)

The initial #647973 gives 4.64, 4.37 and 3.83. Try #367B6A. The warm pair reaches 4.71 but selection falls to 4.13. #00735F gives 5.47 and 4.79 on those two surfaces. A darker foreground may compete with the name. An alternative is to change only the selected treatment or move the selection cue to an edge and mark.

The middle teal at OKLCH lightness 55% and hue 175° changed from #36816F at chroma 0.08 to #00936B at 0.20 in this browser’s 8-bit sRGB canvas. White text fell from 4.64 to 3.90. The board draws the converted bytes. Recheck the target renderer. In the purple example compare Details in the first panel with Send in the second.

For opaque sRGB, normalize each channel to 0–1. Divide values up to 0.04045 by 12.92. Otherwise raise ((value + 0.055) / 1.055) to 2.4. Weight the linear channels by 0.2126, 0.7152 and 0.0722. Divide the lighter luminance plus 0.05 by the darker plus 0.05. The labels round for display.

## Look between the endpoints

The first strip interpolates #FF0000 to #368CFF in encoded sRGB. Black gives 5.25 and 6.35 at the ends. At the rounded midpoint #9B4680 it gives 3.58 behind the date region. The rendered pixel at (480, 1000) in this capture was #9A467F, giving about 3.56. The gradient model and a nearby rendered sample need not agree byte for byte. The second keeps a dark blue to teal transition under white lettering. Its channels increase monotonically, so the lightest end sets the least contrast here. Try a flat local ground if changing the gradient would sacrifice the image. Five samples cannot certify arbitrary gradients, image content or every text position.

## Combine the states

Open the [row exercise](../assets/states.html). Focus the row, use Space to remove and restore selection, then move focus away. Compare the outside ring with the check and interior tint.

![Selected Office remains connected and keyboard focused while receiving.](../assets/states.png)

Enable Write failed and Dark. Refocus the row. Disconnect and compare a failed write with a transfer waiting for the computer. Hide the job. The connection and selection should remain intelligible.

![The selected row on a dark ground shows a failed write while Office remains connected.](../assets/failure.png)

![Under Competing cues the failure ground hides selection and a dot replaces the connection label.](../assets/competing.png)

Keep the failed job visible. Select Competing cues and focus the row. Press Space twice. The selection value changes, but the error ground wins and the check is hidden. Turn off Competing cues without clearing the failure and try again. Disconnect under grayscale. Compare what can be inferred from the dot with what the word tells you. This intentionally flawed alternative is a diagnostic control.

## Build from the material

Keep the same rows, commands and positions. Find the transfer to Tablet and decide which objects you would expect to activate.

![A neutral starting point uses gray documents and a charcoal command.](../assets/everyday-neutral.png)

The name, destination and action are distinguishable before adding hue. Keep this direction for a utility intended to recede beside color-sensitive work. For a more personal exchange, try echoing the bird throughout the window.

![Tinted headers, green supporting text and a green ground repeat the command hue across Tern.](../assets/everyday-wash.png)

The tinted direction gives the whole window a strong family resemblance. The same green now marks a static destination, a state and the action. I would concentrate that emphasis for this task. Compare the next image.

| Role | Everyday choice | What to check |
| --- | --- | --- |
| Ground | #FBF8EF | A warm field picks up the paper folds without the broad mint wash. |
| Filename and destination | #172E2C and #4C6561 | Retain a related ink for both while making the name easier to pick out. |
| Action and meter | #006953 | Reserve strong fills for the command and changing quantity. Shape and wording separate them. |
| Rules and track | #D8DACF and #DCE4DA | Quiet separators accompany alignment. The number also reports progress. Do not copy these values to the only boundary of a field. |
| File art | Coral, gold and sea green | Keep expressive variety local to the material. Real thumbnails could supply their own palette. |

## Compare appearances

![Tern uses a deep green command and meter on warm paper.](../assets/everyday.png)

![A pale green fill carries dark lettering against a low-light surface. The file artwork stays in color.](../assets/everyday-night.png)

Compare the command, supporting destination, progress track and the lower edge of the first file. The sea at the base of the first file nearly matched the dark ground. A fine light edge now follows the silhouette in the dark version. Judge the edge at working size before adding a heavier frame. Keep the filename visible. These are static studies. The calculator used a 960 px viewport, the row 900 and Tern 880 × 580, at 1×. Inspect the rendered interface before attributing preference or performance to a color.
