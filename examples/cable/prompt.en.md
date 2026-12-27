# Drawing prompt · Following a cable by touch

Draw a landscape engineering figure with Chinese labels. It should show how a robot lets a headphone cable slide between its fingertips while keeping the cable from slipping out. Track one coral cable from the fixed gripper through the moving gripper to the plug. Show how the same contact image guides two simultaneous adjustments and what triggers the switch to insertion.

Use only the quoted Chinese labels and the hardware identifier UR5 in the figure. Keep the question, figure number, caption, and section numbers outside the artwork.

## Page and visual hierarchy

Use a white 166 × 104 mm canvas with a 1660 × 1040 working grid. Reserve the top two thirds for cable following. Place the contact scene on the left third and the two control paths in the remaining space. Leave a white channel between them for a single fork. Reserve a narrow horizontal lane below both paths for feedback. Place the insertion sequence in a warm off-white strip in the bottom quarter.

Label the left scene “指尖接触” and the right area “沿线移动时的两路反馈”. Give the two paths a shared pale lavender dashed perimeter and one thin horizontal divider. Keep the hardware scene open so the cable reads continuously.

## Left · Contact at the fingertip

Draw a small fixed gripper on a stand, labeled “固定夹爪”. To its right, show the wrist and short link of a UR5 carrying a larger moving gripper, labeled “活动夹爪”. Use slate housings, light steel joints, and two facing aqua fingertip pads. Thread a coral cable between them. Let the pads occlude the cable where appropriate. Finish the right end with a dark sleeve and a metal audio plug. A short blue arrow parallel to the cable points right and reads “沿线移动”.

Place a thin gold ring around the moving contact. Two fine leaders without arrowheads open onto a magnified window labeled “GelSight 触觉图像”. Inside it, draw an eight-column, five-row marker pattern and an elongated blue-violet imprint tilted upward to the right. Offset the imprint center slightly to the right of the pad midline. These marks illustrate the sensing principle.

From the right side of this window, draw a single dark signal line ending at a solid junction. Split it into two arrows, one entering each analysis window. Align the two left edges exactly. The magnification leaders carry no data.

## Upper row · Grip adjustment

Label this row “夹持调节”. Copy the contact window. Preserve the coordinates of the imprint and the current markers. Add hollow reference positions for six markers near the imprint and short gold arrows from those positions to the solid current dots. Label the three symbols “参考位置”, “当前位置”, and “位移”.

Draw one arrow into a single pale blue box. Set its lines to “标记点平均位移” and “（摩擦状态指标）”. The second line explains the first quantity. Arrow from this box to a pale lavender “PD 控制” node. Place “接触质量” above the controller and draw a separate downward arrow labeled “修正目标” into PD.

End with a cross section of the red cable between two opposing finger pads. Short double-headed blue arrows indicate adjustable spacing. Label it “调节夹爪开合”. Leave out force readings, friction coefficients, and invented calibration equations.

## Lower row · Steering

Label this row “方向调节”. Use the same window and imprint geometry, dim the marker field, and remove the displacement arrows. Outline the contact, mark its center, and draw an unarrowed long axis through it. A vertical dashed line to the left of the center marks the fingertip midline. Use the legend “压痕轮廓”, “压痕中心”, and “指面中心线”.

Route the window’s only output to a two-line box reading “深度重建” and “接触区分割”. Connect it downward to “PCA 位姿估计”, then right to “LQR 控制”. PCA receives the segmented contact area. Do not draw a shortcut from the window to PCA.

End the row with a top view of the moving gripper. Show a slanted cable with fixed finger spacing. From one origin draw a dashed gray arrow for the original direction and a blue arrow for the adjusted direction. Label the action “修正移动方向”. Keep this action aligned under the grip illustration.

## Feedback and task change

Use a slim brace to group the two physical actions. From its midpoint, route one teal dashed line down, left across the reserved lane, and up into the left edge of the original GelSight window. Label it “接触改变，更新触觉图像”. The brace groups actions on one gripper. Keep the controller outputs separate.

Start the bottom strip with “触到插头时”. Show the change from a narrow imprint to a wider sleeve under “细线压痕” and “护套变粗”. Circle the widening in gold. This condition introduces three frames connected by two short rightward arrows.

1. “识别插头与姿态” — Hold the wider sleeve and show a slightly tilted plug.
2. “对准已标定插孔” — Make the plug and socket coaxial. Leave a clearly visible gap with a short dashed centerline.
3. “执行插入” — Preserve the socket orientation and height. Hide the inserted part of the shaft behind the opening. Place a short blue arrow above the shaft pointing horizontally right along its axis.

## Style and checks

Use coral #ED6C59 for the cable, dark slate #24364B for hardware outlines, aqua #AAE8DE for pads, pale blue #E8F4FC for processing, lavender #EDE4F6 for control, gold #CB830E for local highlights, teal #23817E for feedback, and #FFFAEF for the bottom strip. Use Microsoft YaHei Bold for section headings, SimSun for Chinese labels, and Times New Roman for Latin text.

Check that covering the algorithm labels still leaves two distinct actions visible. The two analysis windows must align, the grip and steering paths must run in parallel, and the last motion arrow must point into the socket. Keep performance numbers, experimental readings, photos, and success icons out of the illustration.

Draw locally using vector geometry. Keep hardware, overlays, arrows, and text editable. Export SVG, PDF, a 4980 × 3120 PNG, and a matching 1660 × 1040 preview.
