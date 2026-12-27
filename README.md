# Research Flowchart · 科研流程图设计

**简体中文** · [English](README.en.md)　｜　[完整案例](examples/cable/README.md) · [绘图提示词](examples/cable/prompt.zh.md) · [安装](#安装)

把论文方法、实验步骤或旧图整理成一份可以直接交给绘图工具的提示词。这个 Codex Skill 会先找出读者容易误解的关系，再决定哪些动作值得画出来、哪些步骤应该并排、反馈箭头应该回到哪里。

**机器人沿着耳机线找插头时，怎样让线在指间滑动，又不从指尖滑脱？**

[![机器人沿线移动，同一幅 GelSight 触觉图像分成夹持与方向两路反馈。触到护套后，夹爪对准插孔并插入。](examples/cable/preview.png)](examples/cable/cable.png)

[高清 PNG](examples/cable/cable.png) · [可编辑 SVG](examples/cable/cable.svg) · [打印 PDF](examples/cable/cable.pdf) · [Python 源码](examples/cable/draw.py)

## 从一段文字到一张图

**输入**　把原材料压缩到三句话，保留决定箭头走向的信息。

> 夹爪沿线移动。系统根据指面标记点的平均位移调节开合，同时根据线缆在指面上的位置和朝向修正运动方向。触到变粗的插头护套后，系统识别插头姿态，对准已标定的插孔并插入。

**设计**　“同时”决定了画面结构。两排触觉窗共用同一条斜压痕。上排用空心点、实心点和金色短箭头表示位移，下排标出压痕的中心和长轴。这样读者能看到同一帧图像怎样指导两种动作。

**绘制**　上图由本地 Python 脚本绘制，点阵和压痕为示意。打开[案例全过程](examples/cable/README.md)，可对照原始输入、箭头设计、[完整提示词](examples/cable/prompt.zh.md)和校图记录，并在本地复现成图。

## 试一试

安装后，在 Codex 中输入以下请求。

```text
$research-flowchart
一只夹爪固定耳机线，另一只夹爪沿线滑动。
GelSight 图像里的标记点位移用于调节夹爪开合，
压痕位置和方向用于修正机械臂的移动方向。
碰到较粗的护套才开始识别插头、对准已标定插孔并插入。

请为论文设计横向方法图，宽 166 mm。两路控制同时工作。
只输出一份可以单独复制的中文绘图提示词。
```

| 你想做什么 | 可以这样问 |
| --- | --- |
| 选图 | 哪些段落适合画场景，哪些只需框图，哪些需要精确坐标？ |
| 设计对照 | 两行共用一把刻度尺，只改变观察时长，标明相同的输入。 |
| 检查图稿 | 沿箭头倒查，真实标签有没有提前进入预测？指出需要修改的线。 |
| 绘制成图 | 用本地工具绘制 SVG，保留文字可编辑，检查缩到正文宽度后是否清晰。 |

写提示词无需额外配置绘图 API 或安装 Python。直接出图需要当前环境具备相应的绘图能力。示例脚本只复现这张机器人图。

## 安装

下载并解压仓库，将 [skills/research-flowchart](skills/research-flowchart) 这一层复制到个人技能目录。也可以从仓库根目录执行下面的命令。如果已有同名 Skill，请先检查已有版本，避免重复安装。

**Windows PowerShell**

```powershell
$dir = Join-Path $HOME '.agents/skills'
$target = Join-Path $dir 'research-flowchart'
if (Test-Path -LiteralPath $target) { throw "已有同名技能，请检查 $target" }
New-Item -ItemType Directory -Path $dir -Force | Out-Null
Copy-Item -LiteralPath './skills/research-flowchart' -Destination $target -Recurse
```

**macOS / Linux**

```sh
dir="$HOME/.agents/skills"
if [ -e "$dir/research-flowchart" ]; then
  echo "已有同名技能，请检查 $dir/research-flowchart"
else
  mkdir -p "$dir" && cp -R ./skills/research-flowchart "$dir/"
fi
```

在新会话中输入 `$research-flowchart`。如果找不到，请确认文件位于 `~/.agents/skills/research-flowchart/SKILL.md`，然后重启 Codex。参阅 [Codex 技能目录说明](https://learn.chatgpt.com/docs/build-skills)。

## 方法与来源

[Skill 入口](skills/research-flowchart/SKILL.md) · [构图方法](skills/research-flowchart/references/composition.md) · [提示词与验收](skills/research-flowchart/references/delivery.md)

构图方法来自对 *Reasoning Between Words*、*MOSAIC Reasoning* 和 *Search Self-Play* 三份绘图提示词的研读。仓库以中文重新组织了方法，未收录原提示词、论文配图或私人报告文件。项目与上述论文作者及会议无官方关联。

机器人案例根据 She 等人的 [Cable Manipulation with a Tactile-Reactive Gripper](https://doi.org/10.15607/RSS.2020.XVI.029) 绘制原理示意图。
