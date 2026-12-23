# Cards and stories

How to fill a card with a story and give it a cover. For the finished box this is the builder's job, because the SD card sits inside.

## Folders on the SD card

The SD card is formatted FAT32 and holds one folder per card:

```
/cards/<UID>/01 First chapter.mp3
/cards/<UID>/02 Second chapter.mp3
/cards/<UID>/name.txt                (optional, e.g. "Bedtime stories, part 1")
```

- `<UID>` is the card's number in capital hex digits, for example `04A1B2C3`. Place a new card on the box and it creates the folder. The serial console prints the UID too.
- Tracks play in alphabetical order, so number the files with leading zeros.
- `name.txt` only helps you find the right folder later. The box prints it to the console.
- All MP3s of a card should have the same sample rate, otherwise there is a short break between tracks.

## Adding a story

1. Place the new card on the box for a moment. The box creates its folder.
2. Switch the box off. Pull off the top bumper, remove the four lid screws and lift the lid. The cables are long enough to lay it next to the box.
3. Take the microSD card out and put it into a card reader on the PC.
4. Copy the MP3s into the new folder. Without `name.txt`, the empty folder is the new one.
5. Remove embedded cover pictures from the copies, see below.
6. Put the microSD card back until it clicks, close the lid and test the card.

It saves work to prepare all cards before the box is closed for the first time.

## Removing cover pictures from the MP3s

Audio books often carry the same 0.5 to 1 MB picture in every chapter. The box reads the whole tag before it can play a file, which put 1.5 seconds of silence between chapters. Remove the pictures from the copies on the SD card, here mounted as `E:`:

```
uv run tools/strip_covers.py E:/cards --dry-run
uv run tools/strip_covers.py E:/cards
```

The tool changes the files in place. Titles, track numbers and the sound stay as they are. Do not run it on your only copy.

## Covers

`tools/covers/covers.py` builds printable covers for films. It takes a picture and the title logo from [TMDB](https://www.themoviedb.org/) and writes to `covers/`, which Git ignores. You need a free TMDB API key.

1. List your films in `tools/covers/titles.json`. The list in the repository is an example with German titles.
2. Set the environment variable `TMDB_TOKEN` to your key and run `uv run tools/covers/covers.py`.
3. Look at `covers/preview.jpg`. To pick another picture or logo, run the tool with `--options --only "Title"`, look at the sheets in `covers/options/` and enter the number as `backdrop` or `logo` in `titles.json`.
4. Print `covers/cards-a4.pdf` on adhesive vinyl. Measure one cover before you cut them all: 85.6 × 54 mm between the crop marks.
5. Cut along the crop marks, round the corners with a corner punch and stick the cover on the card. Each cover has 1 mm of bleed. Lamination is not needed.

The tool searches in German and prefers German logos. Change `de-DE` and the `lang` order in `covers.py` for another language.

The artwork belongs to its rights holders. Use it for private printing only and do not publish the generated covers. This product uses the TMDB API but is not endorsed or certified by TMDB.

## Storing the cards

A printed box with a magnetic lid holds 30 cards, see [Card box](enclosure.md#card-box).
