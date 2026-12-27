# From a methods paragraph to a tactile robotics figure

[Project home](../../README.en.md) · [简体中文](README.md) · [Full drawing prompt](prompt.en.md)

Squeeze too hard and the cable stops sliding. Loosen the grip too far and the cable may escape. **How can the same fingertip contact tell the robot both how tightly to grip and which way to steer?**

## 1. Source text

This self-contained input paraphrases the [cable manipulation study by She et al.](https://doi.org/10.15607/RSS.2020.XVI.029). Paste it into Codex with the skill installed.

```text
$research-flowchart
One gripper anchors a headphone cable. A UR5 moves a second gripper
along it. Mean displacement of the black markers on the GelSight pad
serves as a proxy for friction. A PD controller adjusts finger spacing.
Contact quality updates its target.
Meanwhile, the system reconstructs depth from the same tactile image,
segments the cable contact patch, and uses PCA to estimate position
and orientation. An LQR adjusts the arm's direction of travel.
Both actions change what the sensor sees in the next frame.
When the imprint widens at the plug sleeve, the robot identifies
the plug, estimates its pose, aligns it with a calibrated socket,
and inserts it.

Design a 166 × 104 mm landscape figure with Chinese labels.
Show why the controls run concurrently and what triggers insertion.
Return only a detailed drawing prompt. Omit performance claims.
```

## 2. Translate the relationships into marks

| Cue in the text | Drawing decision | Why it matters |
| --- | --- | --- |
| Same tactile image | One fork feeds two aligned copies of the imprint. | Both views refer to one observation. |
| Mean displacement | Connect hollow reference dots to current dots with short gold arrows. | Displacement gives an indirect indication of friction. |
| Meanwhile | Give finger spacing and steering separate rows. | Neither controller feeds the other. |
| Next frame | Route one teal dashed line back to the tactile view. | Motion changes the next measurement. |
| When the imprint widens | Introduce the three plug actions in a separate bottom strip. | Insertion occurs only at the end of the cable. |

## 3. From prompt to code

[English drawing prompt](prompt.en.md) · [Full Chinese prompt](prompt.zh.md)

The prompt makes “same image” a checkable constraint. Copy the contact geometry and change only the annotations. The [Python script](draw.py) uses one function for all three views. Both analysis windows start at x = 564. The last argument selects the overlay.

```python
tactile(109, 443, 0)  # Original contact
tactile(564, 160, 1)  # Marker displacement
tactile(564, 438, 2)  # Contact contour, center, and long axis
```

## 4. Final figure

[![A shared tactile image guides grip and steering. A change in the cable profile triggers plug localization, alignment, and insertion.](preview.png)](cable.png)

[Full PNG · 4980 × 3120](cable.png) · [Editable SVG](cable.svg) · [Print PDF · 166 × 104 mm](cable.pdf)

The figure retains its original Chinese labels. Read **夹持调节** as grip adjustment and **方向调节** as steering. The bottom strip starts at **触到插头时**, when the gripper reaches the plug.

**Three checks before export.** Segmentation precedes PCA. The aligned plug leaves a gap, then the socket conceals part of the shaft during insertion. The teal path returns to the tactile image. The linked prompt includes these revisions.

The local Python script draws the entire figure. Marker positions, displacements, and imprints are schematic. The drawing contains no measured sensor values.

## 5. Rebuild locally

Tested on Windows with SimSun, Microsoft YaHei Bold, and Times New Roman Regular and Bold in the system fonts directory. Fonts are not bundled. Run these commands from the repository root.

```powershell
python -m pip install -r examples/cable/requirements.txt
python examples/cable/draw.py
```

The script writes four files to `examples/cable/build/` and leaves the originals intact. Edit [draw.py](draw.py) to adjust the layout, labels, or colors. Use the PDF to view or print without the local fonts.

Research credit · She et al., [Cable Manipulation with a Tactile-Reactive Gripper](https://doi.org/10.15607/RSS.2020.XVI.029), Robotics: Science and Systems, 2020.
