# Next Ramy Fit

Arabic and English workout tracker with guided exercise media, timers and progress tracking.

## Run locally

No build or dependency installation is required. From the project folder:

```sh
python3 -m http.server 8000 --directory dist
```

- Arabic: http://localhost:8000/
- English: http://localhost:8000/en.html

## Contents

- `dist/`: complete website, exercise GIFs/videos/images, and fonts.
- `scripts/`: content and media preparation scripts retained from the original project.
- `MEDIA-SOURCES.md`: media source information.
- `.openai/hosting.json`: original ChatGPT Sites hosting configuration.

Workout history is stored in each browser's local storage and is not included in this repository. Third-party media and fonts retain their respective rights; see source information before redistributing them.
