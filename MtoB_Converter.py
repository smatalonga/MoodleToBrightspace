import csv
import html
import re
import xml.etree.ElementTree as ET

name = "UnitTesting"

def clean_html(raw):
    if not raw:
        return ""
    text = re.sub(r"<[^>]+>", "", raw)
    return html.unescape(text).strip()




tree = ET.parse(name+".xml")
root = tree.getroot()

outputName = name+"import.csv"

with open(outputName, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    for q in root.findall("question"):
        qtype = q.get("type")
        if qtype not in ("multichoice", "truefalse"):
            continue
        qtext_el = q.find("questiontext/text")
        qtext = clean_html(qtext_el.text if qtext_el is not None else "")
        if not qtext:
            continue

        if qtype == "truefalse":
            writer.writerow(["NewQuestion", "TF"])
            writer.writerow(["QuestionText", qtext])
            for ans in q.findall("answers/answer"):
                val = clean_html(ans.find("text").text).upper()
                score = "100" if float(ans.get("fraction", "0")) > 0 else "0"
                writer.writerow([val, score])
        elif qtype == "multichoice":
            single = q.find("single")
            is_single = single is not None and single.text.strip().lower() == "true"
            writer.writerow(["NewQuestion", "MC" if is_single else "MS"])
            writer.writerow(["QuestionText", qtext])
            for ans in q.findall("answers/answer"):
                atext = clean_html(ans.find("text").text)
                frac = float(ans.get("fraction", "0"))
                if is_single:
                    score = "100" if frac > 0 else "0"
                else:
                    score = "1" if frac > 0 else "0"
                writer.writerow(["Option", score, atext])
        writer.writerow([])