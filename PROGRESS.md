# 视频轻量优化版已发布并验收

2026-12-08 / Asia/Shanghai。[打开课程](https://fanqinzeng.github.io/eda-buffer-insertion-lesson07/?lang=zh#film)。中英两种配音各449.90秒，约7分30秒；较原版减少22.63秒（4.8%）。17章、45个配对讲解单元。13章详细推演、计算停顿和反例的讲稿及每单元时长保持不变；开头/结尾更简洁，电阻和电容改为共享基线的并排对照。未加快语速或字幕阅读节奏。

生产提交`1834695d0e8004fb685cf9ef3d4a7b91b070b5e9`，[Actions 48045483179](https://github.com/FanqinZeng/eda-buffer-insertion-lesson07/actions/runs/48045483179) completed/success。25项公开资源、完整线上Edge学习流程、实际449.90秒的双语影片、章节/语种/字幕/手机及全屏切换均通过。数值对照与独立画面审阅通过。未进行逐秒人工听审和真机触屏测试。

本轮证据：docs/qa/pacing.json、deployment.json、media.json、browser-online.json、player-online.json、mobile-captions-online.json和public-resources.json。前版7分53秒的验收在docs/qa/releases/depth-20261208；初版验收仍保留。此后仅文档提交不改变已部署site内容。

## 前序发布记录

# 算法深讲版已更新并公开验收

2026-12-08 / Asia/Shanghai。[打开课程](https://fanqinzeng.github.io/eda-buffer-insertion-lesson07/) · [English](https://fanqinzeng.github.io/eda-buffer-insertion-lesson07/?lang=en)。本轮按用户反馈重制两种配音影片，每种472.53秒，18个章节、47个中英配对讲解单元。同步伪代码、逐步计算、多角度案例和公平对照呈现优势及代价；字幕与讲义已同步。

生产提交`6c5d52696a828a2074fe879df8c88104cd420073`，[Actions 48008392226](https://github.com/FanqinZeng/eda-buffer-insertion-lesson07/actions/runs/48008392226) completed/success。25项公开资源、实际线上Edge完整学习路径与Python、双语播放与章节跳转均通过；375px的长双语字幕、关闭/恢复、全屏与返回也已实际验收。本课两部影片均完整解码、非静音，实际代表帧和独立审查通过。未做逐秒人工听审或真机触屏测试。

本轮证据：docs/qa/deployment.json、media.json、browser-online.json、player-online.json、mobile-captions-online.json、public-resources.json和independent-review.json。原短片发布证据保存在docs/qa/releases/initial-20261208。文档提交不改变已部署site内容。

## 历史发布记录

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
