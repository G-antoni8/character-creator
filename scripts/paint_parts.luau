-- Roblox Studio: paints the imported "Gentleman" model in one go.
-- 1) Import export/Gentleman.fbx (File > Import 3D).
-- 2) Click the imported model in the Explorer.
-- 3) Paste this script into the Command Bar (View > Command Bar) and press Enter.

local COLORS = {
	Coat = "1E2742", Lapel = "33416E", Vest = "B98A3A", VestCollar = "9A6A28",
	Shirt = "EEEAE0", Tie = "2546A8", Skin = "E9A87E", Hands = "E9A87E",
	Nose = "E59C74", Hair = "857A72", Eyebrows = "5E5048", Mustache = "4A2C1A",
	Eyes = "F7F4EE", Pupils = "3B2212", Mouth = "4A1418", Teeth = "F5F1E4",
	Tongue = "D8606C", Hat = "7A4426", LeatherBand = "3B2214", Brass = "C08A35",
	Lenses = "2C5562", WatchFace = "F0E8D2", Pointer = "A3221E",
	Shoes = "17171B", Cane = "141416",
}

local model = game.Selection:Get()[1]
assert(model, "Select the imported model in the Explorer before running")

local painted, missing = 0, {}
for _, p in model:GetDescendants() do
	if p:IsA("MeshPart") then
		local hex = COLORS[p.Name]
		if hex then
			p.Color = Color3.fromHex(hex)
			p.Material = (p.Name == "Brass") and Enum.Material.Metal or Enum.Material.SmoothPlastic
			p.TextureID = ""
			painted += 1
		else
			table.insert(missing, p.Name)
		end
	end
end
print("Parts painted:", painted, "| not in the color list:", table.concat(missing, ", "))
