# Water and ice

Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 11 of 27 confirmed as written, 10 corrected - the corrected wording is used here - 6 left marked unverifiable). "(to test)" = not yet tried in our own pipeline; rules that worked in our renders move to SKILL.md section 3d as TESTED.

STUDIED + checked against primary sources (2026-12-09):
- Ocean modifier grid = resolution^2 per side (16 -> 256^2 = 65 k quads, 23 -> 529^2, 32 -> 1024^2); sim RAM 170 B/cell with chop+normals+foam (11/48/178 MB). Use 16-23, repeat 1 on 8 GB [Blender source ocean.cc, MOD_ocean.cc]
- wave_scale = the largest crest-or-trough displacement at time 0, in m (auto-normalised); wind_velocity only shapes the spectrum. Fully developed Hs = 0.21*U^2/g: 0.19/1.05/3.1 m at 3/7/12 m/s [ocean.cc; Pierson-Moskowitz]
- time is in seconds: driver 'frame/24'. Phillips energy peak lambda = 7.7*U^2/g (7/38/113 m), crest speed sqrt(g*lambda/2pi) = 3.3/7.8/13.3 m/s; spatial_size (an INT) >= 4 peak wavelengths [ocean.cc]
- Use PHILLIPS: it is the only spectrum that obeys wave_scale_min. In Blender, PM/JONSWAP at wave_alignment 0 are ~7x ROUGHER than Phillips, and alignment there also stretches the wavelength (k^-10a) (to test) [ocean_spectrum.cc]
- PHILLIPS wave_alignment a = |cos|^(10a) spreading (0.2 = cos^2 wind sea, >= 0.5 swell); damping acts only when a > 0; wave_direction in radians [ocean.cc]
- choppiness 1.0 = linear-theory orbits; crests loop only where Jminus < 0 (~1.7-2.5 for Phillips at real steepness) [Tessendorf 2001]
- Live foam = floor(255*(foam_coverage - 0.005*Jminus))/255 on face corners: nearly flat at real heights, so treat it as a 1-step threshold and Map Range it in the shader (to test). Foam trails need a bake [ocean.cc, MOD_ocean.cc]
- Whitecap cover W = 3.84e-6*U10^3.41: 0.09% at 5 m/s, 0.3% at 7, 1.8% at 12, 10% at 20; none below ~3.5 m/s [Monahan & O'Muircheartaigh 1980; Beaufort]
- 24 mm portrait pixel = 0.78 mrad at the centre; sea footprint = x^2*0.00078/h m. Eye 1.7 m: wave geometry pays only to ~155 m at 7 m/s; beyond that use one flat plane carrying the slopes as roughness [own calc]
- Cox-Munk mean square slope = 0.003 + 0.00512*U (U at 12.5 m): 0.018/0.039/0.064 at 3/7/12 m/s [Cox & Munk 1954]
- Far flat sea roughness = MSS^0.25 = 0.37/0.44/0.50 (Glossy 'BECKMANN'), x1.14 for Principled GGX = 0.42/0.50/0.57. Roughness 0-0.1 = windless pond only [Cycles closure.h alpha = r^2]
- Glitter: wedge centred on the mirror point; FWHM ~ 270-290 deg * sqrt(MSS/2) * sin(h) = 3.4/6.8/14 deg at h 5/10/20 deg (7 m/s); ~55% of that at the horizon [Cox-Munk radiance, numeric]
- Mirror-point glitter / white matte = F/(4*MSS*sin^2 h) = 7x at 20 deg, 75x at 10, 500x at 5: the core always clips; feed 16-bit/EXR into the finish [Cox & Munk 1954]
- Water Fresnel n = 1.34: 2.1% at 0 deg, 6.1% at 60, 13.5% at 70, 35% at 80, 58.5% at 85; use per-facet Fresnel (Principled) [Fresnel equations]
- Volume Absorption: sigma = (1 - Color)*Density. Pure water Density 0.287, Color (0, 0.816, 0.966): 3 m passes (0.42, 0.85, 0.97). Transmission only for shallow water seen from above [Cycles closure.h; Pope & Fry 1997]
- Clear ice: white base, Transmission 1, IOR 1.31 + Volume Absorption Density 0.193, Color (0, 0.746, 0.979). Blue needs >= ~3 m of photon path (also in bubbly crevasses); thin floes stay white [Warren & Brandt 2008; Bohren 1983]
- Sea-ice sizes: nilas < 10 cm, grey 10-15, grey-white 15-30, first-year 0.3-2 m, pancakes 0.3-3 m wide, <= 10 cm thick, raised rims. Freeboard 9-12% of thickness (less under snow) [WMO Sea-Ice Nomenclature]
- Ice Base Color = visible albedo (grease ~0.11, nilas ~0.18, young grey ~0.30, snow 0.93-0.97 neutral), not broadband (0.07-0.87); never 1.0; open water uses a dark body colour, not 0.07 [Brandt et al. 2005]
- Enceladus: geometric albedo 1.375 (strong zero-phase surge), Bond ~0.81, matte neutral white; ice blocks 10-100 m; g 0.113 m/s2 [Verbiscer 2007; NASA PIA06252]
- Enceladus eye level: horizon 0.93 km from 1.7 m (sphere cap R 252 km, not a plane); Saturn 29.3 x 26.4 deg; ring line 70 deg; Sun 3.3 arcmin; Dec 2026 Sun ~9 deg up at the south pole, shadows 6.4x [own calc]
- Airless worlds: full Saturn-shine ~42 lux = 1/35 of the Sun; a shadowed wall facing sunlit snow = 0.5 x albedo (~43%) of the snow, neutral, not blue; diffuse bounces >= 3 [own calc]

## Also found by the sceptic (not in the first note)
- The foam layer is an 8-bit byte colour (ColorGeometry4b) on the corner domain, likely sRGB-decoded by Cycles, and the J term changes it by less than one 8-bit step at realistic wave steepness. Live foam is therefore a 1-step threshold: the foam_coverage recipe and test T5 need rewriting (threshold trick, or your own crest mask).
- OceanModifier has no vertex-group input, so a GENERATE hero patch cannot fade its waves (and choppy horizontal displacement) to zero where it meets the flat far plane. The seam can open or step. Use a skirt, or an OceanTexture inside a Displace modifier with a vertex-group falloff (to test).
- Enceladus opposition surge (geometric albedo 1.375 = 2.5x a Lambert sphere) has no recipe. Cycles BSDFs have no backscatter lobe, so fake it with a view-to-sun angle term in the shader or compositor, or the zero-phase brightening the note promises will not appear.
- Blender 5.x has ShaderNodeVolumeCoefficients with a FOURNIER_FORAND (underwater) phase function. The shallow-water recipe uses absorption only, which gives dark, clear water; real turquoise shallows come from scattering (b_b) plus absorption.
- The Cox-Munk glint formula and a numpy glitter preview omit Smith masking/shadowing. Near the horizon at low Sun the 1/sin(view elevation) term blows up, so pass/fail targets taken from the numpy model (E1, T1 horizon row) will be too bright and too wide there compared with Cycles.

## Exercises (pass or fail from one picture)
- E1 Low Sun over a 7 m/s sea, from the beach: Glitter is a wedge 140-170 px wide at the mirror point and narrower at the horizon; fewer than 3% of pixels at 255; sea at the horizon >= 15% darker than the sky above it; no wave shape can be counted twice; a mirror-wet sand strip; whitecaps under 0.5% of the sea area.
- E2 Point-like blazing source over a 12 m/s sea, from a 25 m cliff: Glitter ~390 px wide at the mirror point and reaching the bottom of the frame; dark body colour (not sky colour) in the lower third outside the glitter; whitecaps 1-3%; crest spacing near the cliff reads as ~130 m against a 1.75 m figure on the cliff edge.
- E3 Pancake and pack ice at low Sun: No floe stands more than 11% of its thickness out of the water; floe diameters span >= 10x; flat floes are sky-grey (sRGB 110-190, never 255) and bluer than the Sun-facing rubble; water or nilas between them below sRGB 30; ice cover measured from the mask within 10% of the stated value.
- E4 Enceladus ice plain at eye level: Black sky; the horizon cuts an astronaut placed 900 m away at the feet; shadows 6.4x object height with pixel-sharp edges; shadowed walls 35-55% as bright as the sunlit snow and flat-ground shadows < 5%; sunlit snow R, G, B equal within 3%; Saturn ~29 deg wide and cropped by the frame, rings a hair line.

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: OceanModifier.spectrum has exactly these four identifiers
- TRUE: geometry_mode is GENERATE or DISPLACE (SIM_ONLY is compiled out)
- TRUE (checked by hand): Every OceanModifier property name the note uses exists
- TRUE: resolution defaults to 7, hard max 1024 (grid = resolution^2 per side)
- TRUE: spatial_size is an integer (metres): float values are truncated
- TRUE: wave_direction is an angle property (radians from Python)
- TRUE: time can take a driver/keyframes; wind_velocity cannot be animated
- TRUE: sharpen_peak_jonswap and wave_alignment are limited to 0-1
- TRUE: The Glossy BSDF node is ShaderNodeBsdfAnisotropic and offers BECKMANN; no separate ShaderNodeBsdfGlossy type
- TRUE: Principled distribution is GGX/MULTI_GGX only; subsurface_method has RANDOM_WALK
- TRUE: Glass BSDF offers BECKMANN
- TRUE: Volume Absorption exists, and Volume Coefficients exists with an underwater Fournier-Forand phase function
- TRUE: Material.displacement_method (on Material, not material.cycles) has BUMP, DISPLACEMENT, BOTH
- TRUE: The Glossy Direct, Z and Mist pass toggles live on ViewLayer
- FALSE in 5.3: Voronoi DISTANCE_TO_EDGE, the AO node options and SunLight.angle exist; OceanTexture still exists (for Displace with a vertex-group fade) -> there is no Ocean texture type any more (texture types: Blend, Clouds, Distorted Noise, Image, Magic, Marble, Musgrave, Noise, Stucci, Voronoi, Wood); use the Ocean modifier itself.
