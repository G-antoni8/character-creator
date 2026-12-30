# Taking the model into Roblox Studio

Only after the person's OK.

1. Upload the FBX from `models/<name>/export` (`open_cloud_invoke /assets/v1/assets`) and `insert_asset` (or File → Import 3D).
2. Paint part by part by name: SmoothPlastic; metal (brass) = Metal; empty `TextureID`. Example script: `scripts/paint_parts.luau`.
3. Anchor, turn the front the right way, feet on the floor.
4. Create an invisible `HumanoidRootPart` (PrimaryPart).
5. Check the colors against the sheet, up close, and save.

Scenery, tags and animations belong to each game.
