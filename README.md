# Picture books 6th

An interactive English picture-book site for young readers: 39 RAZ level E books, each read aloud page by
page with the words lighting up as they are spoken. Every picture is a new, original animated SVG drawing.

## Using the site

- Open `index.html` (or the GitHub Pages address). The shelf shows **two books a day**, chosen in a fixed
  shuffled order that changes at local midnight; no book repeats until all 39 have been shown.
- Add `?all` to the address to see every book, e.g. `index.html?all`.
- Tap a book to open it, then tap the picture (or the words) to hear each page.

Settings near the bottom of `index.html` (and in `drawing-scripts/site-tools/index6.template.html`):
`SHOW_ALL` (true = always show every book) and `ROTATION_START` (day 0 of the two-a-day rotation, `[year, month (0 = Jan), day]`).

## Layout

- `index.html`, `.nojekyll`: the site.
- `books/<book-id>/`: `cover.svg`, the page MP3s (`title.mp3`, `p3.mp3` …) and `pictures.js` (all page pictures, packed).
- `drawing-scripts/`: the Python scripts that drew the pictures and built the site.
  - `make6_*.py`: one script per book (writes the SVGs); `b6lib.py` / `pb6.py`: shared drawing helpers.
  - `pack_pictures.py`: packs a book's SVGs into `pictures.js`.
  - `site-tools/`: `audio6.py` (copies clips, trims the title), `check6.py` (clip checks), `books6.py`
    (titles and sentences), `build_index6.py` + `index6.template.html` (builds `index.html`), `test6.py` (headless browser test).

## Rebuilding

```
cd drawing-scripts
python3 make6_vet.py                      # redraw one book's pictures
python3 pack_pictures.py <site-folder> the-vet
python3 site-tools/build_index6.py        # rebuild index.html
```

The book texts and audio are from the RAZ level E readers; they are for personal home reading only.
