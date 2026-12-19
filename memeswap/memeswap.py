"""memeswap.

Name        : memeswap.py
Author      : E.Taskesen
Contact     : erdogant@gmail.com
github      : https://github.com/erdogant/memeswap
Licence     : See licences

"""
# from . import utils

import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path

import logging
logger = logging.getLogger(__name__)

# %%
class memeswap:
    """memeswap."""

    def __init__(self):
        """Initialize memeswap."""


    def swap(self, video=None, image=None, output=None):
        """Render video with greenscreen replacement while preserving audio.

        The image is composed from two layers:
        1) a blurred, cropped fill to cover the full frame
        2) the complete image centered on top without stretching
        """
        if video is None or image is None:
            example = self.import_example()
            video = video or example['video']
            image = image or example['image']

        if output is None:
            video_stem = Path(video).stem
            image_stem = Path(image).stem
            output_name = f'{video_stem}_{image_stem}_swap.mp4'
            output = str(Path(tempfile.gettempdir()) / output_name)

        print('Render summary:')
        print(f'  Input video : {video}')
        print(f'  Input image : {image}')
        print(f'  Output path : {output}')
        logger.info(f'Rendering start now..')

        # Re-render with a slightly stronger green-key tolerance to reduce the green fringe
        # around the subject while preserving the original audio and full screenshot.
        filter_complex = (
            "[1:v]scale=480:360:force_original_aspect_ratio=increase,"
            "crop=480:360,gblur=sigma=22[bgfill];"
            "[1:v]scale=480:360:force_original_aspect_ratio=decrease[bgfull];"
            "[bgfill][bgfull]overlay=(W-w)/2:(H-h)/2[bg];"
            "[0:v]chromakey=0x00FF00:0.25:0.10[fg];"
            "[bg][fg]overlay=0:0:shortest=1,format=yuv420p[v]"
        )
        cmd = [
            'ffmpeg', '-y', '-i', video,
            '-loop', '1', '-i', image,
            '-filter_complex', filter_complex,
            '-map', '[v]', '-map', '0:a?',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
            '-c:a', 'aac', '-b:a', '160k', '-shortest',
            '-movflags', '+faststart', output,
        ]

        p = subprocess.run(cmd, capture_output=True, text=True)
        rendered = (p.returncode == 0)
        size = os.path.getsize(output) if (rendered and os.path.exists(output)) else 0

        logger.info(f'Rendered: {rendered} Size: {size}')
        if rendered:
            print(f'Done: rendered output at {output}')
        else:
            print('Done: rendering failed')

        return {
            'rendered': rendered,
            'size': size,
            'output': output,
            'returncode': p.returncode,
            'stderr': p.stderr,
            'cmd': cmd,
        }

    def import_example(self):
        """Return packaged demo media paths for quick examples."""
        data_dir = Path(__file__).resolve().parent / 'data'
        return {
            'image': str(data_dir / 'image.jpg'),
            'video': str(data_dir / 'video_meme.mp4'),
        }


def main():
    """Command-line interface for memeswap."""
    parser = argparse.ArgumentParser(
        prog='memeswap',
        description='Render greenscreen meme swaps with ffmpeg.',
    )
    subparsers = parser.add_subparsers(dest='command')

    render_parser = subparsers.add_parser('render', help='Render a image-swapped video.')
    render_parser.add_argument('--video', required=True, help='Input video path.')
    render_parser.add_argument('--image', required=True, help='image image path.')
    render_parser.add_argument('--output', default=None, help='Output video path. If omitted, uses OS tempdir with <video>_<image>_swap.mp4.')

    subparsers.add_parser('import-example', help='Print packaged demo media paths as JSON.')

    args = parser.parse_args()

    model = memeswap()

    if args.command == 'render':
        result = model.swap(
            video=args.video,
            image=args.image,
            output=args.output,
        )
        print(f"Rendered: {result['rendered']} Size: {result['size']}")
        if not result['rendered']:
            print(result['stderr'][-3000:])
    elif args.command == 'import-example':
        print(json.dumps(model.import_example(), indent=2))
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
