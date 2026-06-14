---
title: Label orange shifted dull on the print proof because color was built in RGB, not the vendor's CMYK
date: 2026-05-28
category: client-work
severity: medium
problem_type: process-gap
root_cause: wrong-assumption
resolution_type: process-change
tags: [print-proof, cmyk, color-management, packaging, ember-lane]
---

# Label orange shifted dull on the print proof because color was built in RGB, not the vendor's CMYK

## Problem
The first physical print proof of the Ember Lane Smoked Habanero label came back with the cap-band orange looking noticeably duller and browner than it did on screen and in the client preview. The on-screen orange was bright and warm. The printed one looked muddy. The client noticed it before I did, which is the worst way to find a color problem.

## What didn't work
- Assuming the screen color was the real color. The proof is the real color; the screen is a guess.
- Re-exporting the same file at higher resolution. Resolution was never the issue, so this changed nothing.
- Nudging the orange brighter in the RGB file and re-proofing. It shifted again on press because the conversion to CMYK was still happening at the vendor, outside my control.

## Root cause
The artwork was built in a wide-gamut RGB color space. The vendor prints in CMYK, which cannot reproduce the most saturated oranges in that RGB space. When the file converted to CMYK at the vendor, the orange fell back to the nearest printable color, which was duller. The assumption that "what I see is what prints" is false for any saturated color near the edge of the CMYK gamut.

## Solution
- Set the working document to the vendor's CMYK profile from the start, not at export. Get the exact ICC profile name from the printer.
- Choose label colors while soft-proofing in that CMYK profile, so the dull version is the version I'm designing against the whole time.
- Order one combined physical proof of all SKUs before declaring any color final. Treat the physical proof, not the screen, as the source of truth.

## Prevention
Add a step to the start of every print-bound packaging project: ask the client for the printer's ICC profile and set the document to it before picking a single color. The check that would have caught this earlier is a physical proof ordered at concept stage for any saturated brand color, not at the end.

## Related areas
- Any project with a saturated brand color (reds, oranges, bright greens) headed to offset or digital press.
- Gift-box wraps print on a different stock than labels; the same color can shift differently on each. Proof both.

## Action items
- [ ] Add "get the printer's ICC profile and set the document color space" as the first step of the packaging project checklist.
- [ ] Order saturated brand colors as a physical proof at concept stage, not at final.
