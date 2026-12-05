# Claude Animated Shorts

The free Claude skill from the video **"How to Make Viral Animated Shorts Using Claude (Full Workflow)"**.

It makes 55-70 s vertical animated story shorts: 2D characters in a colourful 3D world, with ink outlines, a painted town, lens blur, gliding cameras, a march score and sound effects. Everything is rendered with three.js inside Remotion on your own PC, with no AI video generator.

Proven on **The Bridge That Fell for a Song**, a 67 s short about the 1831 Broughton bridge.

## What's inside
| Path | What it is |
|---|---|
| `SKILL.md` | The skill: the full pipeline, every rule, every fix, and the final look values |
| `templates/bridge/` | The full source of the bridge short: world, characters, ink, lens blur, grade, story/camera |
| `templates/audio/` | The synthesized sound: SFX, march music, the mix with ducking and loudness |
| `templates/scripts/` | Stills, side-by-side sheets, shot merge and frame-by-frame QA helpers |
| `references/STYLE_BIBLE.md` | The script and visual formula measured from 20 reference shorts |
| `references/reports/` | Seven measured reports: motion, depth, textures, characters, lighting, outlines, grade |
| `references/frames/` | 38 full-size reference frames (540x960) to compare your frames against |
| `references/sheets/` | 20 contact sheets, one per reference short, 60 frames each (1,200 frames) |

## Install
1. Copy this folder to `~/.claude/skills/cartoon-3d-short/` (clone it there, or download the ZIP).
2. You need [Remotion](https://www.remotion.dev/) with `@remotion/three`, plus Node, Python 3 and ffmpeg.
3. In Claude Code, say: *"Use the cartoon short skill and make a short about …"*.

Claude then follows `SKILL.md`: topic and facts, then script, then voice, then the shot plan in `story.ts`, then stills, then renders. Agents check your frames against the reports and the frames, and you get the final 2K render and sound mix.

## Türkçe kurulum (hazır set)
Bu sürüm Türkçeye uyarlandı: Türkçe senaryo formülü, kelime kelime Türkçe altyazı (`templates/captions/`), Türkçe kelime zamanlaması (`templates/scripts/words_tr.py`, faster-whisper).
1. Bu klasörü `~/.claude/skills/cartoon-3d-short/` içine kopyala.
2. `project/` içeriğini bir klasöre kopyala, `npm install` çalıştır.
3. `templates/bridge/*` → `src/videos/bridge/`, `templates/captions/*` → `src/captions/`, `templates/scripts/*` → `scripts/`, `templates/audio/*` → `audio/`.
4. `assets/kenney/*` → `public/bridge/kenney/` (Kenney Nature Kit + Fantasy Town Kit 2.0, CC0, lisanslar klasörde). Ek kitler kendi alt klasöründe (her kitin kendi `Textures/colormap.png` dosyası var): `car-kit/` (Car Kit: 50 araç, koni, tekerlek, kaza parçası), `train-kit/` (Train Kit: 103 model, lokomotif, tren, tramvay, vagon, ray parçaları), `blaster-kit/` (Blaster Kit 2.1: 40 model, oyuncak köpük tabanca, mermi, şarjör, dürbün, kasa, hedef).
5. `pip install faster-whisper`.

## Notes
- Set `REMOTION_TMP` to a folder on a big drive. Every Remotion bundle copies `public/` (~1.3 GB) into the temp folder.
- Story, characters and voice should always be your own. Use the references for the look, not the content.

## License
The code and docs are MIT (see `LICENSE`). The reference frames are included for style study only.
