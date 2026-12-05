# Alignment, order and pacing

## Estimating the anchor (step 5)

- Look at each image and mark the shape's centre and radius in source pixels. Work from the full-size file, not a thumbnail, and write down the size you measured against.
- For a near-circle (a plate seen at a slight angle), use the radius of the larger axis so the whole shape fits the target.
- For a triangle, star or arch, use the centre of its bounding box and half of the longer side as r.
- A quick check: draw a circle at (cx, cy, r) on the image with Pillow, view it, and nudge until it hugs the shape.
- If the shape is cut by the image edge or hidden by something, drop the image. A good miss is better than a drifting anchor.

## Target

Default target is the frame centre with radius 0.28 of the shorter side (`"target": {"cx": 0.5, "cy": 0.5, "r": 0.28}`). Use a smaller r if the sources are small images, because upscaling beyond 4x gets a warning and looks soft.

## Order and pacing

- Alternate dark and bright images, and alternate close-ups with wide scenes, so each cut reads as a change.
- Put the most striking image last; the loop's end is what people remember.
- 10 to 14 shots in 5 seconds (about 0.35 to 0.5 seconds each) reads as a match cut. Fewer than 6 reads as a slideshow.
- Mix at least four libraries.
- Keep the shape word the same across the batch. For a second cut, change it (triangle, star, spiral) and rerun from step 3.
