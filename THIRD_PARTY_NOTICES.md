# Sources and licenses

Lesson topic and teacher fixture: Yongfu Li / eda-learning, revision 003bcd49e3794e6cfd2680181cdbd347d673ad07, courses/learn_buffering/module02-07-slew-driven and common/tiny_buf.json. The source snapshot includes its license. This lesson adopts a halfway point on the HV route. See docs/research/source-semantics.md.

New code: MIT. New notes, storyboards and animation: FanqinZeng, CC BY 4.0. The JavaScript and independent Python engines are new implementations. Generic player/Worker mechanisms reuse the author’s MIT Placement Lesson03 implementation. No prior-course movie is copied.

Generic player, Worker, reading and film tools follow the author’s Congestion 05 and Legalization 04 lesson repositories. This lesson supplies its own net diagrams, edge traces, notes and animation scenes.

Narration uses synthetic voices zh-CN-XiaoxiaoNeural and en-US-JennyNeural through Microsoft Edge TTS. Audio is frozen by semantic unit. Rebuilding speech depends on that external service; no ownership of the voice models or service is claimed.

Movie fonts Noto Sans SC Regular and JetBrains Mono Regular use SIL Open Font License 1.1; exact font files and license copies are in video/fonts/. These verified cached font assets originate from Su3037/learning-clustering commit f0b40a2d93283da52813315f1880f263ee3bef0b. Website reading text uses system fonts.

Bundled, unmodified Pyodide 0.28.3 runtime: MPL-2.0, https://github.com/pyodide/pyodide/tree/0.28.3 . License copies are in site/vendor/pyodide/LICENSE and LICENSE-CPython.txt. This project’s MIT license does not replace those licenses.

Pillow, NumPy, edge-tts, imageio-ffmpeg and Playwright are production/QA dependencies, not website runtime services. See requirements-media.txt and the build scripts.
