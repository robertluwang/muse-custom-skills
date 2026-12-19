---
name: "muse-video-prompt-skill"
description: "Prompt engineering workflow skill for Muse built-in video generation (Muse Video): six-part prompt templates → generation → multi-segment stitching → frame verification. Muse 内置视频提示词实战：写提示词 → 生成 → 拼长片 → 抽帧验证的完整闭环。"
---

# Muse Video Studio — 内置视频实战工作流

## Purpose
Muse 内置视频（Muse Video）从提示词到成片的完整闭环：写提示词、生成、长片分段拼接、抽帧验证。不做锁脸承诺；需要锁脸的线走 Seedance 第三方。

## Workflow
1. **镜头设计**（可选）：复杂镜头先定导演风格与镜头决策（景别/运镜/光线），产出的可执行 prompt 作为本流程的提示词素材。简单需求跳过。
2. **写提示词**：按 `references/prompt-template.md` 六段式模板写；镜头设计稿按模板字段归位。用户定稿后原样传入 `media.generate_video`，不擅自改写、扩写。对白语言/口音按用户当次指定，写法见 `references/dialogue.md`，单独标注后附加；用户没指定就不预设。
3. **生成**：纯文本优先；要用参考图时，先确认文件存在且文件名为 ASCII（中文文件名上传会被上游 400 拒绝）。能力边界见 `references/model-notes.md`。
4. **长片（>10 秒）**：按节拍拆成多段，每段一个独立提示词；后一段用前一段的 `resume_from_snapshot_id` 接续，保证人物场景连贯；最后 ffmpeg 拼接。见 `references/stitch-workflow.md`。
5. **验证**：每段用 `bin/extract_frames.py` 抽帧自查（脚本只调本地 ffprobe/ffmpeg，不联网、不读凭据；不想跑脚本时照模板手工抽帧即可）；正式审片按抽帧证据逐项核对提示词（单条/多版本/连续镜头都一样），结论要有帧证据。音频、口型、动态连贯性我看不见听不见，必须明说、交用户终验。
6. **沉淀**：每个实验写一张案例卡进 `references/cases/`（提示词要点、结果、偏差、教训）。

## 相关说明
- 上游原版引用的 cinematic-shot-design / ai-director-video-review 未安装，本地版已改为自包含流程；`references/integration.md` 仅作背景参考。

## Output Contract
- 成片视频文件（`workspace/prompt-experiments/<日期>/`）；长片额外交付拼接版，保留分段文件。
- 抽帧自查结论：哪些吃进了提示词、哪些偏了、偏差原因推测。
- 明确列出需用户终验的项（音频、口型、动态细节），不含糊。

## Operating Rules
1. 回复语言跟随用户当次使用的语言。
2. 提示词以用户定稿为准；我写的版本先给用户看，确认后再跑。
3. 不承诺人物锁脸、不保证参考图一定像——这是模型能力边界（见 `references/consistency.md`），动手前先说。
4. 单条 10 秒是硬上限；用户要更长，主动给分段拼接方案，不只丢一条 10 秒。
5. 参考图只传 ASCII 文件名；`/tmp` 是临时的，传图前先确认文件存在。
6. 每次生成后必须抽帧看过再交付；没看过的片子不说"没问题"。
7. 任何情况下不编造画面/声音细节——没验过的就说没验过。
