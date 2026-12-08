# Buffer Insertion 07 · 哪条边需要缓冲器？

公开课程：[中文](https://fanqinzeng.github.io/eda-buffer-insertion-lesson07/) · [English](https://fanqinzeng.github.io/eda-buffer-insertion-lesson07/?lang=en) · [发布验收](docs/qa/deployment.json)

A bilingual interactive lesson on slew-driven buffer insertion, adapted from [the pinned teacher module](https://github.com/yongfu-li/eda-learning/tree/003bcd49e3794e6cfd2680181cdbd347d673ad07/courses/learn_buffering/module02-07-slew-driven) for [issue 59](https://github.com/yongfu-li/eda-learning/issues/59). The project serves static files from site/. Start locally with Python 3 and open the URL printed by the server. Use ?lang=en for English.

```sh
python3 scripts/serve.py --port 8197
```

Learners trace each original edge once, edit coordinates/RC/load/limit, step through placements, compare a branch-load counterexample, check six predictions, and run the independent reference in a real CPython Web Worker. All sounds, pictures, subtitles and narration are provided in Chinese and English. The expanded film follows a full pass at threshold 96, then isolates length, load, resistance, capacitance and threshold in controlled experiments. Its 17 scenes contain 45 semantic narration units. It and the Python runtime load on demand.

## Model

L = Manhattan distance, R = rL, C = cL, slew = 2.2 R (C + endpoint load), in normalized units. Pass when slew ≤ limit + 1e-9. The teacher net gives 44, 99 and 95.04. Limit 8 gives three insertions, 96 gives one and 99 gives zero. This lesson places a buffer halfway along the HV wire. The upstream arithmetic coordinate midpoint can miss that wire. Candidate insertions are recorded per original edge. The model does not evaluate post-insertion timing.

## Files and reproducibility

- site/assets/engine.mjs and site/downloads/reference.py implement independent scans. The lab, chart and movie trace use the JS result. The bilingual notes are in site/downloads/lesson.*.md.
- site/python/ contains an editable CPython workspace. scripts/build-python.py regenerates examples.mjs using the local reference, exercise and input fixtures.
- docs/video-depth-design.md maps every film comparison to its assumption, evidence and boundary. The 24 fixtures include a measured sixteen-edge scan. tests/verify_film_rows.py checks the exported film arithmetic independently in Python.
- video/story.json pairs semantic units across languages. video/data.json stores JS results, video/audio stores frozen narration and video/timeline.json records measured timings. See THIRD_PARTY_NOTICES.md, docs/research/source-semantics.md and docs/skill-transfer.json for attribution and provenance.
- docs/qa/ contains observed results. The rendering and browser commands require the Python packages in requirements-media.txt and a Chromium/Edge installation.

```sh
node --test tests/*.test.mjs
node scripts/export-data.mjs
python3 scripts/build-python.py
python3 scripts/build-python.py --check
python3 site/downloads/reference.py
python3 scripts/render-film.py --lang zh --stills
python3 scripts/render-film.py --lang en --sample
python3 scripts/render-film.py --lang zh
python3 scripts/render-film.py --lang en
python3 scripts/build_reading.py
python3 scripts/build_reading.py --check
python3 scripts/check-site.py
python3 scripts/verify-media.py
python3 scripts/check-browser.py --url http://127.0.0.1:8197/
```

Run scripts/speech.py only when changing the paired narration. Its external TTS service is required to replace speech. The committed frozen audio is sufficient for rendering both language versions offline. Browser QA accepts --browser for a Chromium executable at a different location. Run the local preview server in a separate terminal before browser QA.

New code uses MIT. New teaching text and animation use CC BY 4.0. Project deployment status is recorded in PROGRESS.md.

本轮算法深讲版：17 个场景、45 个配对讲解单元；每种语言约 7.50 分钟。同步伪代码、数值对照与多角度案例见 [视频教学设计](docs/video-depth-design.md)。
