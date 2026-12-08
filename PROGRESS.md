# 算法深讲版：本地验收完成，正在更新公开站点

2026-12-08 / Asia/Shanghai。本轮按用户反馈重制双语算法视频：18个语义场景，47个中英配对讲解单元，每种配音472.53秒。增加同步伪代码、逐步数值、多角度控制变量案例和优势/代价对照。

新增数值对照、完整成片解码、桌面及手机真实Edge、长字幕与全屏切换均通过；讲义、章节和全文稿已同步生成。当前新版本正在发布，尚未以旧线上报告冒充新版验收。原版证据在docs/qa/releases/initial-20261208。

## 前序发布记录

# 公开发布已验收

2026-12-08 / Asia/Shanghai。课程已公开发布：[打开课程](https://fanqinzeng.github.io/eda-buffer-insertion-lesson07/) · [English](https://fanqinzeng.github.io/eda-buffer-insertion-lesson07/?lang=en) · [源码仓库](https://github.com/FanqinZeng/eda-buffer-insertion-lesson07)。

生产提交 `bd96b79fc65205808f73e48ff0bb434eec78d5ba`，[GitHub Actions 48003561885](https://github.com/FanqinZeng/eda-buffer-insertion-lesson07/actions/runs/48003561885) completed/success。公开 HTTPS 的25项资源与本地成品一致；实际 Edge 线上完整学习路径、真实 CPython 输出/异常/停止/超时/返回恢复、影片播放/章节跳转/语种与字幕切换均已通过。单片 145.30 秒，两种独立配音画面，均已完整解码。

本课按 eda-lesson-studio v2.1.0 制作，冻结副本和散列可复核。数值对照 160 组确定性输入。修复了独立审阅中可复现的问题，复测通过。尚未进行实体触屏测试与全片人工听审。报告在 docs/qa/deployment.json、public-resources.json、browser-online.json、player-online.json 和 media.json。后续仅文档提交不改变线上 site 内容。

## 本地制作与验收记录

# Buffer Insertion Lesson 07

2026-12-08 / Asia/Shanghai. The local lesson and its verification are complete. Public deployment is now verified; see the publication record above.

Issue #59, pinned upstream 003bcd49e3794e6cfd2680181cdbd347d673ad07, courses/learn_buffering/module02-07-slew-driven. The v2.1.0 frozen skill and source hashes passed scripts/check-transfer.py.

## Local checks

- Three Node test groups passed, including hand calculations, tolerance, zero-length and duplicate-ID handling, full JS/Python traces on 160 seeded nets, translation and threshold monotonicity.
- An isolated temporary course regenerated examples.mjs, examples.json, reading/index.html and video/data.json byte for byte from repository sources.
- Both language versions passed the 42 local resource/anchor and accompanying static checks. The notes, Python examples, fixtures, six explained questions and browser lab are complete.
- Edge exercised the real film, editable lab, both UI languages, exact displayed comparison operands, 375/390/768/1440 layouts, reading room and Worker CPython. Exception handling, timeout, manual Stop, live editing, blocked storage and BFCache return passed. See docs/qa/browser.json and docs/qa/player.json.
- Both 145.30-second 1920×1080/30 H.264 films contain separately recorded synthetic narration, AAC audio and embedded subtitles. The eight scenes have sixteen bilingual semantic units. Actual decoder and audio checks are in docs/qa/media.json.

The lab preserves the teacher’s absolute comparison tolerance and uses an authored HV route midpoint. The result gives pre-insertion estimates; it does not establish timing after insertion. Physical touchscreen use and complete manual listening review have not been performed.

Public source and verification records are linked above.
