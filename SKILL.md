---
name: space-cgi-artist
description: Self-improving craft notes for making physically accurate space CGI (Blender 5.x from Python, numpy compositing, local TTS narration) for YouTube Shorts and long videos - frame-0 hooks, small human figures in landscapes, landscape render settings, narration prosody, sound, packaging. Every rule carries its evidence and status (TESTED / STUDIED). Use when planning, modelling, rendering, narrating or packaging a space-sky video, or drawing a human/astronaut figure for one; update it after every lesson.
---

# Space CGI Artist (living skill, v0.1.0, 2026-12-09)

One skill that gets better every time. **After each lesson or each finished video: add or correct a rule here,
bump the version, add a CHANGELOG line.** A rule moves from STUDIED to TESTED only after it worked in our own render,
narration or analytics. Remove rules that our own results disprove.

## The learning loop (use for every new craft skill)
1. Study a tutorial frame by frame (transcript -> key timestamps -> ffmpeg frames -> read the values on screen).
2. Pick a real reference (photo, master's work) of the same subject. Study only; never reuse it in a video.
3. Make it (PIL/numpy drawing or a Blender script).
4. Compare side by side at full size AND at the size it appears in the video; list 3 differences.
5. Fix the biggest one, max 3 rounds; keep before/after; write the rule here.

## 1. Frame 0 and the first 3 seconds (Shorts)
Source: 10 breakout space Shorts (Nov-Dec 2026) taken apart frame by frame; our own analytics.
- STUDIED: something moves at frame 0 (no fade, logo or still) - 9 of 10 breakouts.
- STUDIED: frame-0 text = the surprise itself (a claim or "what if"), <= 10 words, top third, 2 lines. A date/place line
  goes second, never alone.
- STUDIED: sound at full level within 0.3 s; a visible change (cut, zoom, number swap) at ~2 s.
- STUDIED: an on-screen counter makes a slow event move within 3 s.
- STUDIED: something familiar (Earth, a person, the Sun) sets the scale; a dark opener needs ONE big glowing subject.
- TESTED (own analytics): ground-POV spectacle ("what you'd see standing there") holds 45-48% of viewers;
  concept/sound/"nothing happens" openers 17-29%.
- TESTED: a re-cut with the payoff + text at frame 0 got ~6x the views of the first cut.

## 2. Small human figures in landscapes
- TESTED (2D test on a Mars frame): a 29 px figure reads only against the brightest haze band; in front of rocks
  it vanishes even at 58 px. Background beats size.
- TESTED (owner feedback "monsters"): ball head on a thin neck + stick limbs + square shoulders = alien/robot.
  Use: head ~1/7.5 of height (0.23 m of 1.75 m), neck hidden, sloped shoulders, tapered limbs, hands and feet.
- TESTED: gaps of light (arms 10-15 deg off the body, legs apart) make the silhouette read as a person.
- STUDIED: from the front a walking person looks like a standing one; the stride reads from the side.
- On airless/thin-air worlds show an astronaut (round helmet, bulkier suit, backpack): more readable and true.
- scripts/figure2d.py: 2D silhouette generator (person standing / stride / astronaut) and placement test on a plate.
- Camera maths: with a 24 mm lens on a 36 mm sensor at 1920 px frame height, a 1.75 m figure 1.5% of frame
  height (29 px) stands ~77 m away.

## 3. Landscape renders (Blender 5.x Cycles, weak CPU)
STUDIED (8 tutorials), not yet A/B tested on our scenes:
- Adaptive sampling: noise threshold ~0.03, min samples 16-20, max ~256 as a ceiling (a fixed low cap makes the
  threshold do nothing). Reported ~60% faster at equal look.
- OIDN denoise with albedo + normal passes; animated seed for animations.
- Light paths split by type: diffuse 2, glossy 1, transmission 0 (2 for ice), volume 0, no caustics.
- Fast GI approximation for distant terrain; light tree off with one sun.
- Simplify + camera/distance culling for scattered rocks.
- Write a mist/depth pass so haze can be tuned in compositing without re-rendering.
- Rock shading: Pointiness -> ColorRamp for dark crevices and light ridges; Gabor texture for wind ripples.
- Shadow terminator geometry offset ~0.1 against faceting at very low sun.
- 5.x API: scene.compositing_node_group (not scene.node_tree); Sky texture MULTIPLE_SCATTERING; Boolean FLOAT solver.

## 4. Narration with a local TTS (Kokoro-82M)
- TESTED: flowing 9-13-word sentences sound better and are heard better than telegraphic lines.
- TESTED: emphasis = a short break BEFORE the key word; "!" does nothing.
- TESTED: splitting every sentence into its own chunk narrows the melody (13 -> 11 semitones).
- STUDIED (model code + measured style vectors): style dims 0-127 = timbre, 128-255 = prosody predictor.
  Blending voices averages the prosody flat (our 3-voice blend was flatter than each voice alone).
  Experiments: keep the blend's timbre but take the prosody half from one voice; push the prosody half away from the
  mean voice (gain 1.2-2.0); pin one style row so short chunks keep the long-line melody.
  Accept only if melody range >= 14.5 st, accents >= 3/s and a speech recogniser still hears every word.
- Benchmark (pro long-form narrator, measured): 2.7 words/s, 2.6 pauses per 10 words, p90 pause 2.4 s,
  melody range 15.7 st, 3.5 accents/s.

## 5. Long video packaging (first long video of a Shorts channel)
STUDIED (YouTube Help / Creator Insider / third-party data, 2025-2026):
- Shorts viewers are NOT pushed to long videos automatically: build the bridge yourself (Related video on the best
  Shorts, pinned comment, community post). Related video, pinned comments, chapters, Test & Compare and clickable
  description links can require advanced features (ID or video verification).
- Pay off the click within 5-10 s; title card <= 2 s; no logo intro; re-hook mid-video; outro < 25 s.
- Test & Compare: up to 3 thumbnails, judged by watch-time share; desktop; up to 2 weeks; not for Premieres.
- Order a multi-segment video by rising stakes; never open with the weakest picture right after a big promise.

## 6. Facts
- Every number on screen is computed (Python) or cited; competitor numbers are often wrong or over-precise.
  Example checks: "88 million years" for the Sun's vertical bob is too precise (use "roughly 60-90 million");
  "1 million satellites brighter than any star" fails (depends on design; winter midnight shows none).
- Label: "Simulation, not real footage" / "CGI / artist's impression"; disclose synthetic narration.

## Not in this skill
Owner/channel private details, credentials, copyrighted transcripts or frames from others' videos.
