# 3D Character & Object Creator for Roblox (with Claude)

Turn a picture into a Roblox-ready 3D model. You show Claude an image of a character or object, and it builds the model in Blender, splits it into colored parts, and exports an FBX you can import into Roblox Studio.

Works with any art style: realistic, cartoon, anime, low poly, voxel and more.

## What you need

- Windows with an NVIDIA graphics card
- [Claude Code](https://claude.com/claude-code) (needs a Claude account)

Everything else is installed for you in the next step.

## 1. Install (once)

Open Claude Code in an empty folder and paste this:

> Install what is in this repository on my computer, following the README: https://github.com/G-antoni8/criador-de-personagens

Claude downloads the project and sets everything up. A few clicks stay yours (accepting installers, connecting Blender). When it finishes, **open that folder in Claude Code**. That is where you will work from now on.

Prefer to do it by hand? The steps are further down this page, under "Manual install".

**For Claude, when asked to install from the link:** clone the repository into the current folder (`git clone`; without Git, use Download ZIP), read the downloaded `CLAUDE.md`, and follow its "Install" section. When done, tell the person to open that folder in Claude Code.

## 2. Make a model (every time)

Each model takes three steps: a concept image, a multi-angle sheet, then the 3D model.

**Step 1: Make a concept image.**
Use any image generator and create one picture of your character or object, looking the way you imagine it.

**Step 2: Turn it into a multi-angle sheet.**
Claude needs to see the subject from several sides. In Claude Code, ask for the base prompt:

> Give me the character prompt

(or *"Give me the object prompt"*). Claude asks which style you want, then hands you a prompt to copy. Go back to your image generator, paste that prompt **together with your concept image**, and generate. You get one wide image showing the same character or object from the front, back, sides and more.

**Step 3: Let Claude build it.**
Open Blender and connect it: press **N**, open the **MCP for Blender** tab, click **Connect to Claude**. Then paste the multi-angle image into the Claude Code chat. Claude creates the 3D model in Blender and shows you check renders before exporting anything.

Want a better look in Blender? Add a note in the same message as the image, for example: *"Make it clean and bright, keep the colors flat."*

Shortcut: you can also start the skill directly with `/blender-creature`.

<details>
<summary>Manual install (only if you do not want Claude to do it)</summary>

### 1. Programs
- [Blender](https://www.blender.org/download/) 4.2 or newer
- [Python](https://www.python.org/downloads/)
- [Git](https://git-scm.com/download/win)
- [7-Zip](https://www.7-zip.org/)
- [Roblox Studio](https://create.roblox.com/) (only to import the finished model)

In PowerShell:

```powershell
winget install --id=astral-sh.uv -e
```
```powershell
py -m pip install pillow
```

### 2. Download this repository
**Code → Download ZIP** (or `git clone`). Keep it in an easy folder, such as `Documents\characters`.

### 3. Install the skill
In PowerShell, inside the repository folder:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
```
```powershell
Copy-Item -Recurse -Force ".\skill\blender-creature" "$HOME\.claude\skills\"
```

### 4. Hunyuan3D-2 (turns the image into 3D)
Use the ready-made Windows package, [Hunyuan3D-2 WinPortable](https://github.com/YanWenKun/Hunyuan3D-2-WinPortable), version [v3.3](https://github.com/YanWenKun/Hunyuan3D-2-WinPortable/releases/tag/v3.3) (not the official repository).

1. Download both files into the same folder: [part 1](https://github.com/YanWenKun/Hunyuan3D-2-WinPortable/releases/download/v3.3/Hunyuan3D2_WinPortable.7z.001) and [part 2](https://github.com/YanWenKun/Hunyuan3D-2-WinPortable/releases/download/v3.3/Hunyuan3D2_WinPortable.7z.002).
2. Open the `.001` with 7-Zip and extract so the folder ends up at `C:\AI\Hunyuan3D2_WinPortable`.
3. Tell Windows where it is, then **restart Claude**:

```powershell
setx HY3D_ROOT "C:\AI\Hunyuan3D2_WinPortable"
```

4. Download the AI model (from this repository's folder):

```powershell
& "C:\AI\Hunyuan3D2_WinPortable\python_standalone\python.exe" -s scripts\download_weights.py "C:\AI\Hunyuan3D2_WinPortable"
```

### 5. Connect Claude to Blender
With Blender closed:

```powershell
uvx mcp-for-blender setup
```

This repository's `.mcp.json` already contains the Blender connection. When you open the folder in Claude Code, accept the prompt. Fully close Claude (also in the system tray) and open it again. In Blender: press **N** → **MCP for Blender** tab → **Connect to Claude**.

### 6. Roblox Studio (optional)
Only if you want Claude to import and paint the model in Studio: in Studio, Assistant → **…** → Manage MCP Servers → **Enable Studio as MCP server**. Guide: [Roblox MCP](https://create.roblox.com/docs/studio/mcp).

</details>

## Files

| File | What it has |
|---|---|
| `HOW_TO_CREATE_A_CHARACTER.md` | the step-by-step guide Claude follows |
| `docs/reference-image-prompts.md` | the two base prompts (character and object) |
| `styles/` | style guides (low poly included) and a template for new ones |
| `docs/` | pitfalls, Roblox Studio, code examples |
| `scripts/` | tools and examples |
| `skill/` | the Claude skill |

## Safety

- The scripts are plain Python and Luau. You can ask Claude to explain them before running.
- The skill only works inside the `COL_<Name>` collection and leaves the rest of your Blender scene alone.
- The 3D generation runs on your own computer.

## FAQ

- **Does it work on Mac or Linux?** No. The Hunyuan package is Windows-only.
- **Do I need an NVIDIA card?** Yes, for the AI step.
- **Can I animate the result?** The process makes static models. For rigging, the skill has a `quad` mode (`clean_topology.py`); check small parts afterwards. Not tested.
- **Can I use it in my game?** The skill is MIT. The Hunyuan model has its own license: read it before earning money with a game.

## Credits

- **Original skill and method:** UIverse, in [claude-roblox-blender-skill-uiverse](https://github.com/VynoxGames/claude-roblox-blender-skill-uiverse), MIT license (copy in `skill/LICENSE`). [Video](https://youtu.be/GpquhIgPq0g) · [Discord](https://discord.com/invite/FtJFz6UGQX)
- **3D generation:** [Hunyuan3D-2](https://github.com/Tencent/Hunyuan3D-2) by Tencent (Tencent Hunyuan Community License).
- **Windows package:** [YanWenKun](https://github.com/YanWenKun/Hunyuan3D-2-WinPortable).
- **Claude–Blender link:** [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) by ahujasid.
- **Modeling:** [Blender](https://www.blender.org).
- **Guide, styles and improvements:** [G-antoni8](https://github.com/G-antoni8), made with Claude.
