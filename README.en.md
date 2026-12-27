# Research Flowchart

[简体中文](README.md) · **English**　|　[Walkthrough](examples/cable/README.en.md) · [Drawing prompt](examples/cable/prompt.en.md) · [Installation](#installation)

Turn a methods section, lab protocol, or draft diagram into a drawing prompt. This Codex skill identifies what readers might misinterpret, then decides which actions to illustrate, which steps run in parallel, and where each feedback arrow should end.

**How can a robot let a headphone cable slide between its fingers without losing its grip?**

[![One GelSight image guides both grip and steering. The robot follows the cable until it feels a wider sleeve, then aligns and inserts the plug.](examples/cable/preview.png)](examples/cable/cable.png)

[Full-size PNG](examples/cable/cable.png) · [Editable SVG](examples/cable/cable.svg) · [Print PDF](examples/cable/cable.pdf) · [Python source](examples/cable/draw.py)

## From a paragraph to a figure

**Input** · Three sentences capture the essential relationships.

> A gripper slides along a cable. The robot adjusts the finger spacing based on average marker displacement while it steers the arm using the cable’s position and orientation on the fingertip. When the gripper reaches the wider sleeve, the robot estimates the plug pose, aligns it with a calibrated socket, and inserts it.

**Design** · The word “while” determines the layout. Two rows show the same diagonal imprint. The top row tracks marker displacement with hollow dots, solid dots, and short gold arrows. The lower row marks the center and long axis of the imprint. A single observation guides two simultaneous actions.

**Drawing** · A local Python script draws the figure above. The original labels are in Chinese. The [English walkthrough](examples/cable/README.en.md) explains the labels, traces the arrows, and shows how to reproduce the figure from source. The tactile patterns are schematic.

## Try it

After installation, send this request to Codex.

```text
$research-flowchart
One gripper holds a headphone cable while a second slides along it.
In a GelSight image, marker displacement guides finger spacing.
The position and orientation of the imprint guide arm motion.
Only when the gripper feels the wider sleeve does the robot locate
the plug, align it with a calibrated socket, and insert it.

Design a 166 mm wide figure for a paper. Show both controls running
in parallel. Return only a self-contained drawing prompt in English.
```

| Goal | What to ask |
| --- | --- |
| Choose a format | Which passages need an illustration, a simple flowchart, or a precise plot? |
| Compare conditions | Align both rows on one scale. Vary only the observation time and mark the shared input. |
| Review a draft | Trace the arrows backwards. Can the predictor see the ground truth before evaluation? Identify any misplaced edges. |
| Draw the figure | Use local tools to create an editable SVG. Check readability at the final print width. |

Writing prompts requires no additional image API or Python setup. Rendering depends on the tools available in your session. The example script reproduces this specific robot illustration.

## Installation

Download and extract the repository. Copy the inner [skills/research-flowchart](skills/research-flowchart) directory into your personal skills directory, or run the commands below from the repository root. Check for an existing copy before installing a second one.

**Windows PowerShell**

```powershell
$dir = Join-Path $HOME '.agents/skills'
$target = Join-Path $dir 'research-flowchart'
if (Test-Path -LiteralPath $target) { throw "Already installed at $target" }
New-Item -ItemType Directory -Path $dir -Force | Out-Null
Copy-Item -LiteralPath './skills/research-flowchart' -Destination $target -Recurse
```

**macOS / Linux**

```sh
dir="$HOME/.agents/skills"
if [ -e "$dir/research-flowchart" ]; then
  echo "Already installed at $dir/research-flowchart"
else
  mkdir -p "$dir" && cp -R ./skills/research-flowchart "$dir/"
fi
```

Start a new session and enter `$research-flowchart`. If it does not appear, check that the file is at `~/.agents/skills/research-flowchart/SKILL.md` and restart Codex. See the [Codex skills guide](https://learn.chatgpt.com/docs/build-skills).

## Methods and credits

[Skill instructions](skills/research-flowchart/SKILL.md) · [Composition guide](skills/research-flowchart/references/composition.md) · [Prompt and review guide](skills/research-flowchart/references/delivery.md)

The core guides are in Chinese. They draw on three figure prompts for *Reasoning Between Words*, *MOSAIC Reasoning*, and *Search Self-Play*. The repository excludes the original prompts, paper figures, and private report files. This project is independent of the authors and conferences.

The robot illustration explains the method described by She et al. in [Cable Manipulation with a Tactile-Reactive Gripper](https://doi.org/10.15607/RSS.2020.XVI.029).
