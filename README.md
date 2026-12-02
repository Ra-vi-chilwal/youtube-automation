# youtube-automation

Roz subah ek **Hindi video (MP4)**: Mon/Wed/Fri/Sun **history**, Tue/Thu/Sat **kahani** (Akbar-Birbal aur Vikram-Betaal, baari-baari; poori kahani, 10–11 min; purani paintings ke saath), uska thumbnail aur upload text (title, description, tags), sab Claude ke cloud mein automatic banta hai. Aapka kaam sirf YouTube Studio mein upload karke schedule karna hai.

## Kaise chalta hai
| Step | Kya hota hai |
|---|---|
| Topic | Pehle `queue/` dekha jaata hai. Waha kuch na ho, toh YouTube par abhi jo history topics views le rahe hain, unme se ek naya topic chuna jaata hai (`log/done.txt` mein jo pehle ban chuke hain, woh repeat nahi hote) |
| Research + script | Reliable sources se facts, ~10 min ki Hindi script, legends alag se mark |
| Voice | Free Kokoro Hindi voice (`hf_alpha`) |
| Video | [Complete History Studio](https://github.com/MoneyMasteryHub/free-claude-video-skills) skill par hamare Hindi patches (Devanagari text, Hindi voice). Har baar original page se fresh download hoti hai |
| Pictures | Sirf free/public-domain: Wikimedia Commons, The Met, Cleveland Museum, Art Institute of Chicago |
| Delivery | `video.mp4` + `thumbnail.jpg` + `upload.txt` Claude chat mein |

Poore instructions: [`DAILY_RUN.md`](DAILY_RUN.md)

## Folders
- `queue/<date>_<slug>/`: pehle se likhi script, jo uss din banegi.
- `episodes/`: har din ka script, sources, edit file aur upload text (video nahi).
- `examples/kohinoor/`: reference Hindi film.
- `log/done.txt`: ab tak bane topics.
- `patches/hindi.patch`: skill mein Hindi support.
- `tools/pics.py`: free pictures dhoondhne aur download karne ka tool.

## Apna topic daalna ho to
`queue/YYYY-MM-DD_slug/topic.txt` mein topic likh do. Script khud likhwani ho toh woh bhi `script.txt` mein daal do.

## Zaroori
- Upload aur schedule aap khud karte ho. Upload karte waqt "Altered or synthetic content" = **Yes** chunna, kyunki voice AI ki hai.
- Pictures ke credits description mein hi rehne chahiye.
