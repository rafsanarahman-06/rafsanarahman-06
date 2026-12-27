# Profile artwork

The profile is displayed from `README.md`. Artwork lives in `assets/`.

To regenerate the banner, portrait card, badges and technology orbit locally, install Pillow and run `python assets/render_design.py` from the repository root. The portrait source is `assets/avatar.png`.

The `stats` GitHub Actions workflow refreshes the statistics and portrait-card counts daily. The `snake` workflow refreshes the contribution animation daily. Both can also be run manually from the Actions tab.
