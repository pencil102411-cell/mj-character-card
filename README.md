# mj-character-card

**MJ V9 三格角色资产卡**：把角色设定写成一整段能直接贴进 Midjourney V9 的提示词，一次出一张 16:9 角色卡——左 1/4 正面全身、中 1/4 背面全身、右 1/2 正脸大特写，连续灰底、没有分割线。

采用 [Agent Skills](https://agentskills.io) 开放格式，Claude Code、Codex 等支持该格式的 agent 可以直接安装。

## 能做什么

| 任务 | 交付 |
| --- | --- |
| 写角色卡提示词 | 按“版式背景 → 骨相五官 → 发型穿搭 → 肤质光线 → 参数”五块合成一行；古装仙侠默认中文（偏美型），现代剧默认英文（偏写实），也可两版都要 |
| 给一部剧批量出卡 | 版式、光线、参数统一，只换长相和造型，整套卡风格一致 |
| 反复微调 | 每个角色一份档案（设定表 + 当前提示词 + 版本记录），改哪项换哪项，不往后堆词 |
| 返修 | 排版散、脸平、像网红、像动漫、背面发型不对等问题，对应到该改的那一块 |
| 处理成视频参考卡 | 用脚本抹掉左格小脸的五官，整张卡只剩右侧一张正脸，避免视频模型串脸 |

只写提示词，不替你提交 Midjourney 生成。MJ 的场景图和剧情静帧用 [mj-cinematic-prompts](https://github.com/pencil102411-cell/mj-cinematic-prompts)；GPT-image、Nano Banana、即梦的四栏设定卡用 [character-scene-asset-prompts](https://github.com/pencil102411-cell/character-scene-asset-prompts)。

## 安装

仓库根目录就是技能目录。克隆到所用 agent 的技能目录，文件夹名保持 `mj-character-card`。

Windows PowerShell（Codex 把 `.claude` 换成 `.codex`）：

```powershell
git clone https://github.com/pencil102411-cell/mj-character-card.git "$HOME\.claude\skills\mj-character-card"
```

macOS / Linux：

```bash
git clone https://github.com/pencil102411-cell/mj-character-card.git ~/.claude/skills/mj-character-card
```

安装后新开一个会话生效。以后更新：进入该目录执行 `git pull`。

抹脸脚本需要 Python 和两个库，只写提示词可以不装：

```bash
pip install opencv-python numpy
```

## 使用示例

直接描述需求即可触发，也可以显式调用：Claude Code 输入 `/mj-character-card`，Codex 输入 `$mj-character-card`。

```text
用 MJ 做一张古装仙侠女主的角色卡：昆仑剑派弟子，18 岁，双眼皮，门派服要素雅飘逸。
```

```text
眼睛改成双眼皮，衣服再素一点，其他不动，中英文两版都改。
```

```text
这张角色卡选定了，帮我把左边的小脸抹掉，要喂给视频模型。
```

单独运行抹脸脚本（原图不改，另存为 `角色卡_单脸.png`）：

```bash
python scripts/erase_left_face.py 角色卡.png
```

## 目录

| 文件 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 四条规律、写作流程、检查清单、微调和返修 |
| [references/模板与词库.md](references/模板与词库.md) | 中英文模板、参数、五官和服装词库、依据与未核实项 |
| [scripts/erase_left_face.py](scripts/erase_left_face.py) | 抹掉左格五官 |

## 来源和验证情况

方法整理自博主“影核”的视频《MJ V9｜一段提示词出电影角色卡》，词序、中英文差别、长度、去头成功率等数据是博主自述的测试结果。模板、词库、微调流程和抹脸脚本是本仓库自己写的，其中排版做过一轮出图验证，词库还没有逐条验证。哪些有官方依据、哪些没有，写在[模板与词库](references/模板与词库.md)文末。
