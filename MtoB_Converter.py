import csv
import html
import re
import xml.etree.ElementTree as ET


def clean_html(raw):
    if not raw:
        return ""
    text = re.sub(r"<[^>]+>", "", raw)
    return html.unescape(text).strip()

def convert_xml_to_csv(input_path, output_path):
    tree = ET.parse(input_path)
    root = tree.getroot()

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for q in root.findall("question"):
            qtype = q.get("type")
            if qtype not in ("multichoice", "truefalse"):
                continue
            qtext_el = q.find("questiontext/text")
            qtext = clean_html(qtext_el.text if qtext_el is not None else "")
            if not qtext:
                continue

            answers = q.findall("answers/answer") or q.findall("answer")
            if qtype == "truefalse":
                writer.writerow(["NewQuestion", "TF"])
                writer.writerow(["QuestionText", qtext])
                for ans in answers:
                    val = clean_html(ans.find("text").text).upper()
                    score = "100" if float(ans.get("fraction", "0")) > 0 else "0"
                    writer.writerow([val, score])
            elif qtype == "multichoice":
                single = q.find("single")
                is_single = single is not None and single.text.strip().lower() == "true"
                writer.writerow(["NewQuestion", "MC" if is_single else "MS"])
                writer.writerow(["QuestionText", qtext])
                for ans in answers:
                    atext = clean_html(ans.find("text").text)
                    frac = float(ans.get("fraction", "0"))
                    if is_single:
                        score = "100" if frac > 0 else "0"
                    else:
                        score = "1" if frac > 0 else "0"
                    writer.writerow(["Option", score, atext])
            writer.writerow([])


if __name__ == "__main__":
    name = "UnitTesting"
    convert_xml_to_csv(name + ".xml", name + "import.csv")