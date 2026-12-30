# Prompts for the multi-angle reference image

Two base prompts: one for characters, one for objects. They work for **any style**; the style is a placeholder you fill in.

## How it works

The person asks Claude: **"Give me the character prompt"** or **"Give me the object prompt"**.

**For Claude:**
1. Ask: **"Character or object?"** (skip if the request already says).
2. Ask for the style (realistic, cartoon, anime, low poly, voxel, clay, hand-painted, pixel-art look...). Never assume one. If the person attached a concept image, describe the style you see in it and confirm.
3. Fill `[STYLE]` with a short description of the style in English. If the person described the subject, fill the other `[ ]` too; if not, leave them and offer help (what it is, parts and colors, details, which side).
4. Send the finished prompt in one block to copy. Tell the person to paste it **together with their concept image** in the image generator.

## Character

```
Reference sheet of [WHO + clothes, colors and accessories]. Style: [STYLE].

One wide image, plain white background, the SAME character in 6 views, side by side:
front, back, left side, right side, front three-quarter, and a head close-up.

A-pose, arms away from the body, legs slightly apart. Same size, same colors and same details in every view, feet on the same line. No perspective, even lighting, no shadows, no text, nothing cropped.
```

## Object

```
Reference sheet of [WHAT + shape, colors and details]. Style: [STYLE].

One wide image, plain white background, the SAME object in 5 views, side by side:
front, back, side, top, and front three-quarter.

Same size, same colors and same details in every view. No perspective, even lighting, no shadows, no text, nothing cropped.
```

## What each view is for

| View | Used for |
|---|---|
| Front three-quarter | generating the model's shape |
| Front and back | width, colors and details on both sides |
| Sides | depth and profile |
| Close-up of the face (character) | eyes, mouth and accessories |
| Top (object) | details seen from above |

Before using the image, check that every view shows the same subject. If one view came out different, ask again and say which view is wrong.
