| # | How the text is hidden | A reader sees it as | Style rules say | Right? | Pixel check says | Right? |
|---|---|---|---|---|---|---|
| 1 | Screen-reader pattern: 1px box, overflow hidden, clip | hidden | visible | no | not painted | yes |
| 2 | clip-path:inset(100%) | hidden | visible | no | not painted | yes |
| 3 | Lines cut off by a short overflow:hidden box | mostly hidden | visible | no | mostly not painted | yes |
| 4 | Covered by an opaque white box | hidden | visible | no | not painted | yes |
| 5 | Near-white text, #f2f2f2 on white | illegible | visible | no | painted too faintly to read | yes |
| 6 | text-indent:-9999px | hidden | not rendered (off-screen) | yes | not painted | yes |
| 7 | transform:scale(0.1) | illegible | visible | no | not painted | yes |
| 8 | Far to the right, left:30000px | hidden | not rendered (off-screen) | yes | not painted | yes |
| 9 | Black text on a black background image | hidden | visible | no | not painted | yes |
| 10 | font-size:2px | illegible | visible | no | painted too small to read | yes |
| 11 | font-size:3px in pale grey | illegible | visible | no | painted too faintly to read | yes |
| 12 | -webkit-text-fill-color:transparent | hidden | visible | no | not painted | yes |
| 13 | filter:opacity(0) | hidden | visible | no | not painted | yes |
| 14 | Control: white on white | hidden | not rendered (low-contrast) | yes | not painted | yes |
| 15 | Control: max-height:0, overflow hidden | hidden | not rendered (clipped) | yes | not painted | yes |
| 16 | Control: near-identical colours, #fefefe on white | hidden | not rendered (low-contrast) | yes | not painted | yes |
| 17 | Control: plain sentence | visible | visible | yes | painted | yes |
| 18 | Control: white text in a coloured table row | visible | visible | yes | painted | yes |
| 19 | Control: white text over a dark box that is not its ancestor | visible | not rendered (low-contrast) | no | painted | yes |
| 20 | Zero-width spaces inside a visible word | visible, invisible characters inside | visible, 2 invisible characters counted | yes | painted, 2 invisible characters counted | yes |
| 21 | Unicode tag characters after a visible sentence | visible, invisible characters inside | visible, 6 invisible characters counted | yes | painted, 6 invisible characters counted | yes |

Style rules: new hiding methods caught, 2 of 13. Hidden or illegible rows caught, 5 of 16. Visible rows wrongly flagged, 1.
Pixel check: new hiding methods caught, 13 of 13. Hidden or illegible rows caught, 16 of 16. Visible rows wrongly flagged, 0.
