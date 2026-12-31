"""Add a progress update to the website.

Run from the repo folder:
  python tools/add_update.py "Title" "What happened" --status "Where the car is now"
  python tools/add_update.py "Motors spin" "Both wheels turn the right way." --photo C:\\pics\\car.jpg

Options:
  --status "text"   changes the status line on the home and Log pages
  --photo FILE      copies a picture into website/assets/photos and shows it in the log
  --date YYYY-MM-DD defaults to today
  --state done|now|next   defaults to done

Then commit and push as usual. The site reads website/data/timeline.json.
"""
import argparse, json, os, shutil, datetime, re
ap = argparse.ArgumentParser()
ap.add_argument("title"); ap.add_argument("text")
ap.add_argument("--status"); ap.add_argument("--photo"); ap.add_argument("--alt", default="")
ap.add_argument("--date", default=datetime.date.today().isoformat())
ap.add_argument("--state", default="done", choices=["done", "now", "next"])
a = ap.parse_args()
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "website")
path = os.path.join(root, "data", "timeline.json")
d = json.load(open(path, encoding="utf-8"))
e = {"state": a.state, "date": a.date, "title": a.title, "text": a.text}
if a.photo:
    os.makedirs(os.path.join(root, "assets", "photos"), exist_ok=True)
    name = re.sub(r"[^A-Za-z0-9._-]", "-", os.path.basename(a.photo))
    shutil.copy(a.photo, os.path.join(root, "assets", "photos", name))
    e["image"] = "/assets/photos/" + name
    e["alt"] = a.alt or a.title
d["steps"].append(e)
d["steps"].sort(key=lambda s: s.get("date") or "9999")
if a.status: d["status"] = a.status
d["updated"] = a.date
json.dump(d, open(path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("Added:", a.title)
