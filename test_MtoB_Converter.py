import csv
import tempfile
import unittest
from pathlib import Path

from MtoB_Converter import convert_xml_to_csv


class ConvertXmlToCsvTests(unittest.TestCase):
    def convert_fixture(self, xml_content):
        with tempfile.TemporaryDirectory() as temp_dir:
            input_path = Path(temp_dir) / "input.xml"
            output_path = Path(temp_dir) / "output.csv"
            input_path.write_text(xml_content, encoding="utf-8")

            convert_xml_to_csv(input_path, output_path)

            with output_path.open(newline="", encoding="utf-8") as output_file:
                return list(csv.reader(output_file))

    def test_converts_nested_answer_structure(self):
        rows = self.convert_fixture(
            """<quiz>
              <question type="multichoice">
                <questiontext><text>What is the capital of the UK?</text></questiontext>
                <single>true</single>
                <answers>
                  <answer fraction="100"><text>London</text></answer>
                  <answer fraction="0"><text>Paris</text></answer>
                </answers>
              </question>
            </quiz>"""
        )

        self.assertEqual(
            rows,
            [
                ["NewQuestion", "MC"],
                ["QuestionText", "What is the capital of the UK?"],
                ["Option", "100", "London"],
                ["Option", "0", "Paris"],
                [],
            ],
        )

    def test_converts_direct_answer_structure(self):
        rows = self.convert_fixture(
            """<quiz>
              <question type="multichoice">
                <questiontext><text>Which planet is known as the Red Planet?</text></questiontext>
                <answer fraction="100"><text>Mars</text></answer>
                <answer fraction="0"><text>Venus</text></answer>
              </question>
            </quiz>"""
        )

        self.assertEqual(
            rows,
            [
                ["NewQuestion", "MS"],
                ["QuestionText", "Which planet is known as the Red Planet?"],
                ["Option", "1", "Mars"],
                ["Option", "0", "Venus"],
                [],
            ],
        )


if __name__ == "__main__":
    unittest.main()
