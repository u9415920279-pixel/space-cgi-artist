# Values and colour: picture structure

Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 4 of 22 confirmed as written, 5 corrected - the corrected wording is used here - 13 left marked unverifiable). "(to test)" = not yet tried in our own pipeline; rules that worked in our renders move to SKILL.md section 3d as TESTED.

STUDIED + checked against primary sources (2026-12-09):
- Shorts safe box 1080x1920: keep the subject inside x 48-888, y 288-1248; margins top 288, bottom 672, left 48, right 192 px. This is the ads overlay, so it is a conservative bound for organic Shorts [Google Ads video specs, overlay measured].
- 16:9 ad-safe area at 1920x1080: x 38-1757, y 39-692, minus top-left 496x183 and top-right (x 1444-1757) x 133 blocks; scale x1.333 for 2560x1440. Organic long video: keep text out of the bottom ~12 % (to test) [Google Ads overlay].
- Horizon from the camera, never by eye: y_h = H/2 + f_px tan(pitch_up), f_px = lens / sensor_width x max(W,H) with sensor_fit AUTO. 24 mm at 1920 px: f_px 1280; horizon at 0.62 H = 10.2 deg up, at 0.85 H = 27.7 deg. Lens shift moves the horizon without tilting verticals; the shift unit and sign need a test render (to test) [Blender manual, cameras].
- Haze in linear light: t = exp(-beta d), pixel = L0 t + L_air (1 - t). beta = 3.912/V for a 2 % visual range, or 3.0/MOR for a weather-report visibility. V = 40 km: dark rock at 0.2/1/3/10 km keeps 98/91/75/38 % of its contrast. Mars beta = tau / 11.1 km (tau 0.3/0.6/1.0 -> V 145/72/43 km). No haze on airless worlds. Mask the sky out of the blend [Koschmieder; WMO CIMO Guide].
- Mist pass for haze: ViewLayer.use_pass_mist; world.mist_settings start 0, depth = farthest terrain, falloff LINEAR (the default is QUADRATIC). Then d = mist x depth [Blender 5.3 API/manual].
- DOF cannot create an edge hierarchy in wide landscapes. With a 2 px CoC at 1920 px: 24 mm f/8 focused at 30 m blurs infinity by 0.13 px; 24 mm f/2.8 at 5 m by 2.2 px; 85 mm f/2.8 at 30 m by 4.6 px. Soft edges in depth come from haze and the finish; use DOF only for a foreground under 3 m or a long lens [thin lens; Blender DOF defaults f/2.8, 10 m, off].
- Planes of value hold under sky-dominated light (overcast, twilight): mean L* sky > flat ground (normal_z > 0.9) > slopes (0.3-0.9) > uprights (< 0.3). Under direct sun below 45 deg, sun-facing uprights can be lighter than ground; judge by cos(normal, sun). Check with use_pass_normal, which is in world space [Carlson, theory of angles; Blender manual, passes].
- Night look: keep the strong edges and drop texture, with blur sigma = sigma0 (g_strong - g)/g_strong. Shift dark (scotopic) areas toward xy (0.25, 0.25); ten realist night paintings average (0.29, 0.28) +-0.03, which is h_ab ~300 deg, C* 9-13 at L* 20-38. Mesopic weight s = smoothstep of log10 Y over [-2, 0.6] (0.01-4 cd/m2), Y = 0.4468 (1-s) V + s Y. Moonlight is physically redder than sunlight; the blue is perception [Jensen et al. 2000, Night Rendering].
- Saturation budget as a WARN: <= 2 % of pixels above C* 40 and <= 0.5 % above C* 60, with the highest chroma on the subject. 19 of 24 measured masterworks/film frames meet it; saturated sunsets and one-hue grades are deliberate exceptions (to test) [own measure, recounted].
- Hue unity: the top-2 30-deg hue bins hold >= 55 % of chroma weight always, and >= 85 % for one-hue mood shots. Build the palette as a gamut mask: 3 subjective primaries at the mask's corners, each premixed in 3-5 values, and paint only inside the mask (to test) [Gurney, gamut masking].
- Frame-critic thresholds taken from reference medians reject masterworks (contrast concentration fails 9 of 24). Validate on references first, then set FAIL at about the reference p10 and WARN at p25 (to test).

## Also found by the sceptic (not in the first note)
- 8-bit delivery banding: dark smooth skies (L* < 30, e.g. the Mars dusk) band after YouTube's re-encode. Dither or add grain before 8-bit quantisation, and feed the critic 16-bit frames.
- Colour-blind safety: the red-giant disc against an orange sky is separated by hue only, which vanishes for red-green colour-blind viewers (~8 % of men). Check R1/R2/R6 on L* alone and on a deuteranope simulation.
- Recipe B hazes the sky as well (mist = 1 there), and anti-aliased silhouettes carry mixed mist values. Mask the world background and blend only in linear light. The mist pass is also clipped at start + depth, so Dmax must exceed the farthest terrain.
- Airlight is not one constant colour: forward scattering (Henyey-Greenstein g ~ 0.7 / Mie) makes haze toward the sun brighter and warmer. Sample horizon_rgb by azimuth sector, not as the frame mean.
- The critic's thresholds equal reference medians/p75, so they fail many masterworks (R4 9/24, R13 11/24, R1 6/24, R12 5/24). Run T1 first, then set FAIL at about the reference p10 and WARN at p25.

## Exercises (pass or fail from one picture)
- E1 Notan first: Final frame's Otsu-3 map matches the chosen thumbnail with IoU >= 0.7 and the subject sits in the minority value group
- E2 Re-light the red giant: In greyscale at 25 % size the disc reads as its own shape lighter than the sky (dL* >= 10); critic reports C*>40 <= 2 %
- E3 Four planes: 3-level posterisation shows 4 distinct bands; each plane >= 8 L* lighter and <= 0.8x the local contrast of the nearer one
- E4 Re-frame Betelgeuse for 9:16: Critic returns PASS for R4, R5, R17, R18

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: Camera.sensor_fit exists with enum AUTO and default AUTO
- TRUE: Camera has lens, sensor_width, shift_y and dof
- TRUE: Default sensor_width is 36 mm and default lens is 50 mm, so a script must set lens = 24 explicitly
- TRUE: Camera.dof is a CameraDOFSettings struct
- TRUE: CameraDOFSettings has use_dof, focus_distance and aperture_fstop
- TRUE: DOF defaults: off, f/2.8, focus 10 m
- TRUE: World.mist_settings is a WorldMistSettings struct
- TRUE: WorldMistSettings has start, depth, falloff (and height, which should stay 0 for Recipe B)
- TRUE: Mist falloff offers LINEAR, but the default is QUADRATIC, so it must be set explicitly
- TRUE: Mist defaults are start 5 m and depth 25 m, so Recipe B must set start = 0 and depth = Dmax
- TRUE: ViewLayer has use_pass_mist, use_pass_z and use_pass_normal (R8 needs the normal pass)
- TRUE: The Volume Scatter phase enum has five options, including HENYEY_GREENSTEIN and MIE
- TRUE: The Volume Scatter phase default is HENYEY_GREENSTEIN
- TRUE: Scene.camera is an Object pointer
- TRUE: Object.rotation_euler is a 3-component Euler, so X = 90 deg + pitch_up for a level camera
