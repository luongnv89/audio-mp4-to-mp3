#!/usr/bin/env python3
"""
MP4 to MP3 Converter Script

This script converts MP4 video files to MP3 audio files using moviepy.
Requires: pip install moviepy

Usage:
    python mp4_to_mp3.py input.mp4 [output.mp3]
    python mp4_to_mp3.py --batch /path/to/folder
"""

import os
import sys
import argparse
from pathlib import Path
from moviepy.editor import AudioFileClip


def convert_mp4_to_mp3(input_path, output_path=None):
    """
    Convert a single MP4 file to MP3.
    
    Args:
        input_path (str): Path to input MP4 file
        output_path (str, optional): Path for output MP3 file
    
    Returns:
        bool: True if conversion successful, False otherwise
    """
    try:
        # Validate input file
        if not os.path.exists(input_path):
            print(f"Error: Input file '{input_path}' does not exist.")
            return False
        
        if not input_path.lower().endswith('.mp4'):
            print(f"Error: Input file must be an MP4 file.")
            return False
        
        # Generate output path if not provided
        if output_path is None:
            output_path = os.path.splitext(input_path)[0] + '.mp3'
        
        print(f"Converting: {input_path} -> {output_path}")
        
        # Load video file and extract audio
        with AudioFileClip(input_path) as audio:
            # Write audio to MP3 file
            audio.write_audiofile(
                output_path,
                codec='mp3',
                bitrate='192k',  # Good quality bitrate
                verbose=False,   # Reduce console output
                logger=None      # Disable progress bar for cleaner output
            )
        
        print(f"Successfully converted: {output_path}")
        return True
        
    except Exception as e:
        print(f"Error converting {input_path}: {str(e)}")
        return False


def batch_convert(folder_path):
    """
    Convert all MP4 files in a folder to MP3.
    
    Args:
        folder_path (str): Path to folder containing MP4 files
    """
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a valid directory.")
        return
    
    mp4_files = list(Path(folder_path).glob('*.mp4'))
    
    if not mp4_files:
        print(f"No MP4 files found in '{folder_path}'")
        return
    
    print(f"Found {len(mp4_files)} MP4 file(s) to convert.")
    
    success_count = 0
    for mp4_file in mp4_files:
        if convert_mp4_to_mp3(str(mp4_file)):
            success_count += 1
    
    print(f"\nConversion complete: {success_count}/{len(mp4_files)} files converted successfully.")


def main():
    parser = argparse.ArgumentParser(
        description="Convert MP4 files to MP3 audio files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python mp4_to_mp3.py video.mp4
    python mp4_to_mp3.py video.mp4 audio.mp3
    python mp4_to_mp3.py --batch /path/to/videos/
        """
    )
    
    parser.add_argument(
        'input',
        nargs='?',
        help='Input MP4 file path'
    )
    
    parser.add_argument(
        'output',
        nargs='?',
        help='Output MP3 file path (optional)'
    )
    
    parser.add_argument(
        '--batch',
        metavar='FOLDER',
        help='Convert all MP4 files in the specified folder'
    )
    
    args = parser.parse_args()
    
    # Check if moviepy is installed
    try:
        import moviepy
    except ImportError:
        print("Error: moviepy is not installed.")
        print("Install it using: pip install moviepy")
        sys.exit(1)
    
    if args.batch:
        batch_convert(args.batch)
    elif args.input:
        convert_mp4_to_mp3(args.input, args.output)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
