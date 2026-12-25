#!/usr/bin/env python3
"""data/round*.json から アプリ用の questions.json を作る。
使い方: python3 app/build_data.py [--rounds 64] [--submit-url https://script.google.com/macros/s/…/exec] [--out 名前.json]
出力: app_private/questions.json （問題データ。公開リポジトリには入れない）
--submit-url を付けると、記録の提出先がデータに入り、学習者は提出先を入力しなくてよくなる。
"""
import json, glob, os, datetime, argparse
ap = argparse.ArgumentParser(); ap.add_argument("--rounds", nargs="*", type=int); ap.add_argument("--submit-url"); ap.add_argument("--out", default="questions.json"); args = ap.parse_args()
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
keep = ["id","round","exam_year","section","number","topic","case_group","case_text","stem",
        "choices","answer","excluded_from_scoring","explanation","key_points","related","figure"]
qs = []
for f in sorted(glob.glob(os.path.join(root, "data", "round*.json"))):
    for q in json.load(open(f, encoding="utf-8")):
        if not args.rounds or q.get("round") in args.rounds:
            qs.append({k: q.get(k) for k in keep})
out = {"format": "anes-qbank", "version": 1,
       "built": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "questions": qs}
if args.submit_url: out["submit_url"] = args.submit_url
os.makedirs(os.path.join(root, "app_private"), exist_ok=True)
p = os.path.join(root, "app_private", os.path.basename(args.out))
with open(p, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
print(len(qs), "問 →", p, os.path.getsize(p)//1024, "KB")
