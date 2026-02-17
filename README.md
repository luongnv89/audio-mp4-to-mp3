<p align="center"><img src="logo.png" alt="mp4-to-mp3 Logo" width="400"></p>

# MP4 to MP3 Converter

A simple Python script to convert MP4 files (both video and audio-only) to MP3 audio files.

## Description

This script utilizes the `moviepy` library to extract the audio from an MP4 file and save it as an MP3 file. It can be used to convert a single file or to batch convert all MP4 files in a directory.

The script has been designed to handle both MP4 files containing a video stream and audio-only MP4 files.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/luongnv89/audio-mp4-to-mp3.git
    cd audio-mp4-to-mp3/ 
   ```

2.  **Create a virtual environment:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Convert a single file

To convert a single MP4 file to an MP3 file, provide the input file path as an argument. The output file will be created in the same directory with the same name, but with the `.mp3` extension.

```bash
python main.py /path/to/your/video.mp4
```

You can also specify an output file path:

```bash
python main.py /path/to/your/video.mp4 /path/to/your/audio.mp3
```

### Batch convert a folder

To convert all MP4 files in a specific folder, use the `--batch` flag.

```bash
python main.py --batch /path/to/your/videos/
```

## Requirements

The required Python packages are listed in the `requirements.txt` file. They can be installed using `pip`.

```
pip install -r requirements.txt
```
