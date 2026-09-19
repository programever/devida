"""YouTube channels whose new videos are ALWAYS on the page (Iker, 2026-12-09).

Iker likes the IBM Technology channel but has no time to watch it. So every new
video of the last two days ("today and yesterday") becomes a normal DeViDa story:
one simple English title and one description, read out by the voice like any
other story.

These videos do NOT go through DeViDa's picking rules. Iker on 2026-12-09:
"please dont apply devida rule to this channel, as long as they have new video
we will display it in devida". So no "only new things" filter, no limit of two
stories per source, and they do not count toward STORY_COUNT. A video is never
shown twice: out/seen.json remembers it like every other story.

The description is written from the video's subtitles (what people say in it).
When a video has no subtitles, it is written from the video's own description.
"""
from __future__ import annotations

import logging
import re
from datetime import datetime, timedelta, timezone

import feedparser

from .crawl import Item, _clean, _entry_time, _uid

log = logging.getLogger(__name__)

# name shown on the page, YouTube channel id
CHANNELS = (
    ("IBM Technology", "UCKWaEZ-_VweaEx1j62do_vQ"),
)
FEED_URL = "https://www.youtube.com/feeds/videos.xml?channel_id={}"

# "today and yesterday". The run is at 03:00 Vietnam time and the channel posts
# in the evening, so 48 hours always holds the last two days of videos.
WINDOW_HOURS = 48
# A long talk gives 2000 words or more. This is enough for a good description.
MAX_TRANSCRIPT_CHARS = 12000
# Until Claude says what a video is about, it waits in the AI group.
DEFAULT_TOPIC = "ai"

_VIDEO_ID = re.compile(r"(?:v=|/shorts/|youtu\.be/)([\w-]{11})")


def video_id(entry) -> str:
    vid = entry.get("yt_videoid", "")
    if vid:
        return vid
    match = _VIDEO_ID.search(entry.get("link", ""))
    return match.group(1) if match else ""


def new_videos(feed, channel: str, seen: dict[str, str], now: datetime) -> list[Item]:
    """The videos of one parsed channel feed from the last WINDOW_HOURS, not shown before."""
    cutoff = now - timedelta(hours=WINDOW_HOURS)
    items: list[Item] = []
    for entry in feed.entries:
        published = _entry_time(entry)
        link = entry.get("link", "")
        if not published or published < cutoff or not link:
            continue
        uid = _uid(link, entry.get("title", ""))
        if uid in seen:
            continue
        items.append(Item(
            uid=uid,
            topic=DEFAULT_TOPIC,
            title=_clean(entry.get("title", "")),
            link=link,
            source=f"{channel} (YouTube)",
            summary=_clean(entry.get("summary", "")),
            published=published,
            video_id=video_id(entry),
        ))
    return items


def transcript(vid: str, max_chars: int = MAX_TRANSCRIPT_CHARS) -> str:
    """The English subtitles of a video as plain text, or "" when there are none."""
    if not vid:
        return ""
    try:
        from youtube_transcript_api import YouTubeTranscriptApi

        parts = YouTubeTranscriptApi().fetch(vid, languages=["en", "en-US", "en-GB"])
        text = _clean(" ".join(part.text for part in parts))
    except Exception as err:
        log.warning("no subtitles for video %s (%s)", vid, type(err).__name__)
        return ""
    return text[:max_chars]


def fetch_videos(seen: dict[str, str], timeout: float = 25.0) -> list[Item]:
    """Every new video of every channel, with its subtitles. A broken channel is skipped."""
    now = datetime.now(timezone.utc)
    items: list[Item] = []
    for channel, channel_id in CHANNELS:
        try:
            feed = feedparser.parse(FEED_URL.format(channel_id), request_headers={"User-Agent": "Mozilla/5.0"})
        except Exception as err:
            log.warning("youtube: %s could not be read (%s)", channel, err)
            continue
        if not feed.entries:
            log.warning("youtube: %s gave no videos", channel)
            continue
        found = new_videos(feed, channel, seen, now)
        for item in found:
            words = transcript(item.video_id)
            item.article = words
            log.info("youtube: %s | %s | %s", channel, item.title[:60],
                     f"{len(words.split())} words of subtitles" if words else "no subtitles")
        items.extend(found)
    log.info("youtube: %d new videos", len(items))
    return items
