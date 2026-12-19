[![Python](https://img.shields.io/pypi/pyversions/memeswap)](https://img.shields.io/pypi/pyversions/memeswap)
[![Pypi](https://img.shields.io/pypi/v/memeswap)](https://pypi.org/project/memeswap/)
[![Docs](https://img.shields.io/badge/Sphinx-Docs-Green)](https://erdogant.github.io/memeswap/)
[![LOC](https://sloc.xyz/github/erdogant/memeswap/?category=code)](https://github.com/erdogant/memeswap/)
[![Downloads](https://static.pepy.tech/personalized-badge/memeswap?period=month&units=international_system&left_color=grey&right_color=brightgreen&left_text=PyPI%20downloads/month)](https://pepy.tech/project/memeswap)
[![Downloads](https://static.pepy.tech/personalized-badge/memeswap?period=total&units=international_system&left_color=grey&right_color=brightgreen&left_text=Downloads)](https://pepy.tech/project/memeswap)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/erdogant/memeswap/blob/master/LICENSE)
[![Forks](https://img.shields.io/github/forks/erdogant/memeswap.svg)](https://github.com/erdogant/memeswap/network)
[![Issues](https://img.shields.io/github/issues/erdogant/memeswap.svg)](https://github.com/erdogant/memeswap/issues)
[![Project Status](http://www.repostatus.org/badges/latest/active.svg)](http://www.repostatus.org/#active)
[![DOI](https://zenodo.org/badge/231843440.svg)](https://zenodo.org/badge/latestdoi/231843440)
[![Medium](https://img.shields.io/badge/Medium-Blog-black)](https://erdogant.github.io/memeswap/pages/html/Documentation.html#medium-blog)
[![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://erdogant.github.io/memeswap/pages/html/Documentation.html#colab-notebook)
[![Donate](https://img.shields.io/badge/Support%20this%20project-grey.svg?logo=github%20sponsors)](https://erdogant.github.io/memeswap/pages/html/Documentation.html#)

<div>
<a href="https://erdogant.github.io/memeswap/">
  <img src="https://raw.githubusercontent.com/erdogant/memeswap/master/docs/figs/logo.png"
       width="250"
       align="left" />
</a>
`memeswap` is a Python package for replacing greenscreen backgrounds in meme-style videos using a still image and FFmpeg.
It preserves the original audio track, composites a full-frame blurred fill layer from the image, then overlays the original image centered on top for a clean final render.
</div>

---

## What memeswap does

- Swaps green background areas in a video (`chromakey`) with a supplied image.
- Preserves source audio when present.
- Produces H.264/AAC MP4 output with `+faststart`.
- Includes packaged demo assets for a quick test run.
- Exposes both a Python API and a CLI.

---

## Installation

### Install from PyPI

```bash
pip install memeswap
```

### Install from GitHub source

```bash
pip install git+https://github.com/erdogant/memeswap
```

### System requirement

`memeswap` calls `ffmpeg` via subprocess, so FFmpeg must be installed and available on your `PATH`.

Check:

```bash
ffmpeg -version
```

---

## Quick start (Python API)

```python
from memeswap import memeswap

model = memeswap()
example = model.import_example()  # packaged demo image + video paths

result = model.swap(
    video=example["video"],
    image=example["image"],
    output="./demo_swap.mp4",   # optional; defaults to OS temp folder
)

print(result["rendered"], result["output"], result["size"])
```

### API methods

- `memeswap().import_example()`
  - Returns a dictionary with packaged demo paths:
    - `image`
    - `video`

- `memeswap().swap(video, image, output=None)`
  - Renders the composited video.
  - Returns:
    - `rendered` (bool)
    - `size` (bytes)
    - `output` (path)
    - `returncode` (ffmpeg exit code)
    - `stderr` (ffmpeg stderr)
    - `cmd` (executed command list)

If `output` is omitted, the file is written to your temp directory as:
`<video_stem>_<image_stem>_swap.mp4`.

---

## Command-line interface

After installation, the `memeswap` command is available.

### Render a swap

```bash
memeswap render --video ./video_meme.mp4 --image ./background.jpg --output ./output.mp4
```

### Print packaged example paths

```bash
memeswap import-example
```

---

## Rendering details

Current built-in render pipeline:

1. Build a blurred, cropped image layer to fill the frame.
2. Add the full image centered on top (no stretching).
3. Key out green from the input video and overlay foreground onto background.
4. Encode as H.264 video + AAC audio.

This gives a meme-ready replacement background while keeping speaker/subject motion from the source clip.

---

## Resources

- **Documentation:** https://erdogant.github.io/memeswap
- **Source code:** https://github.com/erdogant/memeswap
- **Issues / feature requests:** https://github.com/erdogant/memeswap/issues

---

## Contributors

Thanks to all contributors:

<p align="left">
  <a href="https://github.com/erdogant/memeswap/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=erdogant/memeswap" />
  </a>
</p>

## Maintainer

- E.Taskesen — [erdogant](https://github.com/erdogant)
- Contributions are welcome.
- If this project helps you, consider supporting with a
  [coffee](https://erdogant.github.io/donate/?currency=USD&amount=5).

[![Buy me a coffee](https://img.buymeacoffee.com/button-api/?text=Buy+me+a+coffee&emoji=&slug=erdogant&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff)](https://www.buymeacoffee.com/erdogant)
