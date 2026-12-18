"""รวม template.html + data/m1_items.json เป็น index.html ไฟล์เดียว (ใช้ได้ทั้ง GitHub Pages และเปิดจากเครื่อง)"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
items = json.load(open(os.path.join(ROOT, "data", "m1_items.json"), encoding="utf-8"))
data = json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")
cut = tpl.index("<header")
head, body = tpl[:cut], tpl[cut:]
body = body.replace("<!--DATA-->", '<script id="bank-data" type="application/json">' + data + "</script>")
full = ('<!DOCTYPE html>\n<html lang="th">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        + head + "</head>\n<body>\n" + body + "\n</body>\n</html>\n")
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(full)
print("index.html", len(items), "ข้อ")
