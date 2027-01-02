# Roman's film list

A phone web page with Roman LeSage's video scripts, shot lists, captions and a teleprompter.
Live at https://marcojump2media.github.io/roman-socialmedia-app/ (GitHub Pages, from `main`).
The people asking for changes are usually not programmers. Do the work for them and explain it in plain words.

## Changing videos

1. Start from the latest `main`. More than one person edits this.
2. Edit `src/videos.json`. Never edit `index.html` by hand: it is generated.
3. Run `python3 build.py`. It checks the videos and rebuilds `index.html`. Fix anything it reports.
4. Commit `src/videos.json` and `index.html` together.
5. Open a pull request and tell the person what will change. Merge it only when they say to publish. The page updates a minute or two after the merge.

If `index.html` has a merge conflict, resolve `src/videos.json`, then run `build.py` again.

Each video has:
- `id`: lowercase letters, numbers and hyphens. **Never change or reuse an existing id.** Ticks and notes on people's phones are stored under it.
- `type`: `sleep` (shift sleep), `lift` (strength), `sci` (hormones and studies) or `me` (just Roman).
- `hook`: the opening line. Don't repeat it in `script`.
- `script`: a list of short spoken paragraphs. Aim for about a minute in total. A notebook video that answers a real question can run longer.
- `shots`: the shot list, 4 to 6 things he can film alone with a phone. For anything with steps, a schedule or study numbers, use his notebook format: his face for the opening line, then a handwritten notebook page filmed from above while he points at it with a pen, then his face again. It suits him and needs no on-screen text. Rewording a shot clears its tick.
- `caption`: the Instagram caption.
- `why`: one line to Roman on why this video.
- `src` (optional): `["name", "https://link"]` for the source of a claim.

Videos show in file order, and the first unfilmed one is "Film this next".
Change `src/page.html` (look and behavior) only when asked. Test it at 390px wide afterwards.
Edits made inside the page stay on that phone and cover the published version there. "Use the original script" clears them.
Delete in a tile's three-dot menu only hides the video on that device; it can be restored from the Deleted tab. To remove a video for everyone, take it out of `src/videos.json` when the person asks.

## Results

The Results page saves views, watch time, link taps, messages and clients on the person's own device. They paste them to Claude with "Copy results for Claude".
Use pasted results to choose the next videos. Clients count most, then messages about training, then views. Say so when there are too few videos to tell. Never save those numbers in this repo, a commit message or a pull request.

## This repo and page are public

Anyone can read them, including the commit history. Never add business plans, follower or client numbers, prices under discussion, client names or details, health information about real people, private contact details, or passwords and keys. If asked to, say why not.

## Roman's voice

Knowledgeable, clearly masculine, dry humor, passionate, with some soul. He respects the women he coaches and never says men "go through menopause too".

- Full, connected spoken sentences, not a string of short punchy ones. He says things like "So, let me explain", "Now,", "But here's the part" and "I guess you could say". He laughs at himself, and he tells you what a study didn't show.
- Plain words, the way he'd say it out loud to one person. Cut slogans, rhymes, neat paired lines ("X is sweet. Y is sweeter.") and jokes that need a second to work out.
- He is a strength coach, not a sleep coach. Most videos, and every sleep or shift one, end by inviting people to train with him, usually "Comment STRONG and I'll message you." A few end with "send this to" instead. One ask per video.
- Health and study claims need a real source that you have opened. Add it as `src`. Say when a study is small or supervised.
- Never invent client results, credentials or personal stories. Ask, or leave them out.
