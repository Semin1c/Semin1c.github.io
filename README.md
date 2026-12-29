# Simon Chen · Analytics portfolio

Explore [Data & Business](https://semin1c.github.io/?mode=analyst) or [Sports](https://semin1c.github.io/?mode=sports). Each view includes Home, About, Experience, Projects and Contact.

## Preview the checked-in site

From a clean checkout, run `python3 -m http.server 8000 --bind 127.0.0.1` and open [the local preview](http://127.0.0.1:8000/?mode=analyst). Use the same address with `?mode=sports` to test the second view. Stop the server with Ctrl+C.

## Source and build

- Edit shared facts and project entries in `content.py`. Layout, styles and navigation live in `build_site.py`.
- The published site uses five generated HTML files and the accompanying `assets/` directory. The older `build_index.py` describes a previous design and can overwrite the homepage.
- Run `python3 build_site.py` from the repository root to regenerate the checked-in HTML. The generator uses the committed images in `assets/`. The charts do not require the original datasets.
- For a separate preview use `python3 build_site.py /path/to/empty-preview` with a fresh directory outside assets. Serve that directory locally and compare the two views.
- Run `python3 tests/check_build.py` to check for stale generated pages, asset loss and navigation regressions. Node.js is used for the navigation test.

See [Contributing](CONTRIBUTING.md) for review and release checks.
