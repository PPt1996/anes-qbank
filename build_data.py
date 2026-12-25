#!/usr/bin/env python3
"""data/round*.json から アプリ用の questions.json を作る。
使い方: python3 app/build_data.py   （プロジェクトのフォルダで実行）
出力: app_private/questions.json （問題データ。公開リポジトリには入れない）
"""
import json, glob, os, datetime
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
keep = ["id","round","exam_year","section","number","topic","case_group","case_text","stem",
        "choices","answer","excluded_from_scoring","explanation","key_points","related","figure"]
qs = []
for f in sorted(glob.glob(os.path.join(root, "data", "round*.json"))):
    for q in json.load(open(f, encoding="utf-8")):
        qs.append({k: q.get(k) for k in keep})
out = {"format": "anes-qbank", "version": 1,
       "built": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "questions": qs}
os.makedirs(os.path.join(root, "app_private"), exist_ok=True)
p = os.path.join(root, "app_private", "questions.json")
with open(p, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
print(len(qs), "問 →", p, os.path.getsize(p)//1024, "KB")
