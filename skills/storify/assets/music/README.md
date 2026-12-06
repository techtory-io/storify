# Music

Bundled tracks for the videos (see `references/video-playbook.md`):

- `happy-beats-business-moves-vol-10-by-ende-dot-app.mp3` (1:00, about 110 BPM)
- `happy-beats-business-moves-vol-11-by-ende-dot-app.mp3` (1:28, about 115 BPM)

Cue presets are in `cues/`:

- `<track>.music-cues.md`: tempo, beat grid, and strong cues for the first 25 seconds, for planning.
- `<track>.music-cues.json`: the full-track beat grid (`beats`) and strong cues (`strongCues`).

For any other track, get a beat grid with `npx hyperframes beats <file>`.

## License

The tracks are "Happy Beats / Business Moves" (Vol. 10 and 11) by Sascha Ende ([ende.app](https://ende.app/en)), licensed under [CC BY 4.0](https://ende.app/en/standard-license). They are not covered by this repository's MIT license.

A video that uses one must carry the credit wherever it is published:

> Music: Sascha Ende, ende.app (CC BY 4.0)

For the Google Play intro video, put the credit in the YouTube description. For YouTube, TikTok, Instagram, and LinkedIn videos, put it in the post caption or description (`post.md`). The App Store header and search results placements have no place for a credit, so those videos are silent by default.

The tracks and cue presets were taken from the [brag](https://github.com/latent-spaces/brag) skill (MIT), whose plan → brief → Hyperframes method Storify's video workflow follows.
