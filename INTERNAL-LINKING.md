# yt4mp3.com — Internal Linking Structure

Ye site ke internal links ka ek hi rulebook hai. Har naya page ya change isi ko follow kare.
Model: **hub and spoke** (SearchFit internal-linking checklist par based).

## 1. Site ka dhancha (3 levels)

```
Level 0  Home (har language ka apna)         /   /es/   /de/ ... (15)
           │
Level 1  ├── YouTube to MP3                   /youtube-to-mp3        /{lang}/youtube-to-mp3
         ├── YouTube to MP4                   /youtube-to-mp4        /{lang}/youtube-to-mp4
         ├── YouTube Shorts Downloader        /youtube-shorts-downloader   /{lang}/...
         ├── Blog hub (sirf English)          /blog
         └── Trust pages (sirf English)       /about-us /contact-us /privacy-policy
                                              /terms-of-service /dmca-policy /editorial-policy
Level 2  └── 10 guides (sirf English)         /blog/{slug}
```

Koi bhi page homepage se 2 click se zyada door nahi hona chahiye.

## 2. Topic clusters (guides)

| Cluster | Main tool page | Guides |
|---|---|---|
| Audio (MP3) | /youtube-to-mp3 | youtube-to-mp3-converter-free-guide, mp3-bitrate-explained-128-192-256-320-kbps, youtube-to-mp3-on-iphone-and-android-guide, find-creative-commons-and-royalty-free-music-on-youtube |
| Video (MP4) | /youtube-to-mp4 | youtube-to-mp4-converter-free-guide, video-resolution-guide-360p-to-4k-file-size-and-quality, mp4-vs-webm-mkv-m4a-mp3-format-guide, archive-your-own-youtube-uploads-and-lectures-offline |
| Shorts | /youtube-shorts-downloader | save-youtube-shorts-offline-formats-and-best-practices, video-resolution-guide…, youtube-to-mp3-on-iphone-and-android-guide, youtube-copyright-fair-use-creative-commons-guide |
| Rights & archiving | / (home) | youtube-copyright-fair-use-creative-commons-guide, find-creative-commons…, archive-your-own… |

Exact mapping code mein: `app/link_map.py`.

## 3. Rules

**R1 Header (har page):** logo → us language ka home; MP3, MP4, Shorts → usi language ke tool pages; Blog → /blog; language switcher → yahi page doosri languages mein. (hreflang ke saath match.)

**R2 Footer (har page, sab templates mein ek jaisa):**
- Tools: MP3, MP4, Shorts — har tool ka **sirf ek link**, seedha naam. Ek hi page ke liye alag alag keyword anchors ("YouTube Music to MP3", "4K UHD Video") **mana**.
- Blog: ek link.
- Trust: About, Contact, Privacy, Terms, Copyright & DMCA, Editorial Policy — har ek **ek baar**, us language mein label.

**R3 Tool pages (content):**
- "More tools" hub mein baqi tools + home; **current page khud nahi**.
- English tool pages par "Related guides": cluster ke 4 guides (app/link_map.py). Article ke andar ka purana "Explore YT4MP3 Conversion Ecosystem" block hataya gaya (duplicate tha).
- Doosri languages: sirf apni language ke pages ko link (blog/trust pages English-only hain, wo header/footer se milte hain).

**R4 Guides (blog articles):**
- Har guide ke aakhir mein "Related guides": 3 guides (app/link_map.py).
- Har guide apne cluster ke tool page ko content mein link kare.
- Har guide ko kam az kam 1 tool page aur 2 guides se link mile.

**R5 Self-links nahi:** content mein page khud ko link na kare (mode tabs/nav ke ilawa).

**R6 Anchor text:** descriptive (page ka naam ya topic). "Click here", "Read more", khaali anchor mana. Ek anchor text sirf ek page ke liye.

**R7 URLs:** sirf canonical URLs (sitemap wale). Koi link redirect, 404 ya `?` parameters par nahi. Internal links par `nofollow` nahi.

**R8 Limits:** ek page par 100 se kam links. Ek hi page ko ek page se bar bar link na karo (zaroorat ho to max 2–3 jagah).

## 4. Check kaise karein

`python scripts/check_internal_links.py` — har build ke baad chalayein. Ye R2, R3, R4, R5, R6, R7, R8 check karta hai aur galti par fail hota hai.
