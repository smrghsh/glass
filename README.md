# glass

stained glass + gold border — circles and squares of transmissive glass with thin round gold rims, adrift over Santa Cruz. Built with three.js physical materials (transmission, dispersion, iridescence) lit by an equirect environment of the Beach Boardwalk.

![glass — stained glass adrift over santa cruz](screenshot.png)

Five color palettes (pastel garden, teal & orange, byzantine, neon, sunset & indigo) auto-rotate every 2.5 seconds, or pin one with the dropdown. Pieces wander on per-axis lissajous paths, spin about precessing axes, and sweep bottom-left to top-right on a slowly nutating orbital rotation — placed so they never intersect.

## run locally

```
python3 render_server.py   # serves on http://localhost:8471
```

Opening `?render&w=1080&h=1920&fps=30&secs=15` renders fixed-timestep frames and encodes `renders/*.mp4` via ffmpeg — the 1080×1920 reel pipeline. All params are URL-overridable (`?pieces=120&orbit=0.5`).

## credits

Environment map derived from ["Santa Cruz Boardwalk, Santa Cruz, CA, US" by Diliff](https://commons.wikimedia.org/wiki/File:Santa_Cruz_Boardwalk,_Santa_Cruz,_CA,_US_-_Diliff.jpg), CC BY-SA 3.0 (wrapped to equirect with synthesized sky/water bands).
