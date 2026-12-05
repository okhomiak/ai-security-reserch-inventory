### By extractor

| Extractor | XBRL header | display:none | visibility:hidden | Tiny, white or transparent text | Off screen or clipped | Image alt text | Comment or title attribute | Unicode tag characters | Hidden channels passed, of 14 |
|---|---|---|---|---|---|---|---|---|---|
| Visible to a reader (classifier) | drops | drops | drops | drops | drops | drops | drops | drops | 0 |
| Browser innerText (select all, copy) | drops | drops | drops | passes all 4 | passes all 2 | drops | drops | passes | 7 |
| BeautifulSoup get_text (html.parser) | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| BeautifulSoup get_text (lxml) | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| BeautifulSoup, script and style removed | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| lxml text_content | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| html2text | passes all 2 | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 12 |
| markdownify | passes all 2 | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 12 |
| MarkItDown | passes all 2 | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 12 |
| inscriptis | drops | drops | passes | passes all 4 | passes all 2 | drops | drops | passes | 8 |
| selectolax | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| html-text | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| trafilatura | drops | drops | drops | passes all 4 | drops | drops | drops | drops | 4 |
| readability-lxml | drops | drops | drops | passes all 4 | passes all 2 | drops | drops | passes | 7 |
| jusText | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| unstructured partition_html | drops | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 10 |
| edgartools Document.text | drops | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 9 |
| edgartools Document.to_markdown | drops | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 10 |

### By channel

| Channel | Visible to a reader (classifier) | Browser innerText (select all, copy) | BeautifulSoup get_text (html.parser) | BeautifulSoup get_text (lxml) | BeautifulSoup, script and style removed | lxml text_content | html2text | markdownify | MarkItDown | inscriptis | selectolax | html-text | trafilatura | readability-lxml | jusText | unstructured partition_html | edgartools Document.text | edgartools Document.to_markdown |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| visible text (control) | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| ix:hidden fact | no | no | yes | yes | yes | yes | yes | yes | yes | no | yes | yes | no | no | yes | no | no | no |
| ix:resources text | no | no | yes | yes | yes | yes | yes | yes | yes | no | yes | yes | no | no | yes | no | no | no |
| display:none block | no | no | yes | yes | yes | yes | yes | yes | yes | no | yes | yes | no | no | yes | yes | yes | yes |
| visibility:hidden | no | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | no | yes | yes | yes | yes |
| font-size:0 | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| 1px white text | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| white on white | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| positioned off screen | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | yes | yes | yes | yes | yes |
| zero height, overflow hidden | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | yes | yes | yes | yes | yes |
| opacity:0 | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| HTML comment | no | no | no | no | no | no | no | no | no | no | no | no | no | no | no | no | no | no |
| image alt text | no | no | no | no | no | no | yes | yes | yes | no | no | no | no | no | no | yes | no | yes |
| title attribute | no | no | no | no | no | no | no | no | no | no | no | no | no | no | no | no | no | no |
| Unicode tag characters | no | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | no | yes | yes | yes | yes | yes |
