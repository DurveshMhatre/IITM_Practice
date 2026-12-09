import math
import re
import zipfile
from pathlib import Path
from statistics import mean, stdev
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt


DATASET_FILE = Path("Extra Activity-4 Dataset.xlsx")
REPORT_FILE = Path("Activity3_Report.docx")
SCATTERPLOT_FILE = Path("scatterplots_dataset1.png")
TARGET_SHEET = "Dataset1"
SELECTED_COLUMNS = ["CurrentRatio", "QuickRatio", "Earnings Yield "]

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS = {"a": NS_MAIN, "r": NS_REL}


def column_index(col_ref: str) -> int:
    value = 0
    for ch in col_ref:
        value = value * 26 + (ord(ch) - 64)
    return value


def load_shared_strings(archive: zipfile.ZipFile) -> list[str]:
    if "xl/sharedStrings.xml" not in archive.namelist():
        return []
    root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
    shared = []
    for si in root.findall("a:si", NS):
        text = "".join(node.text or "" for node in si.iterfind(".//a:t", NS))
        shared.append(text)
    return shared


def workbook_relationships(archive: zipfile.ZipFile) -> dict[str, str]:
    root = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
    rels = {}
    for rel in root:
        rels[rel.attrib["Id"]] = rel.attrib["Target"]
    return rels


def parse_cell_value(cell: ET.Element, shared_strings: list[str]) -> str:
    cell_type = cell.attrib.get("t")
    value_node = cell.find("a:v", NS)
    inline_node = cell.find("a:is", NS)

    if cell_type == "s" and value_node is not None:
        return shared_strings[int(value_node.text)]
    if cell_type == "inlineStr" and inline_node is not None:
        return "".join(node.text or "" for node in inline_node.iterfind(".//a:t", NS))
    if value_node is not None:
        return value_node.text or ""
    return ""


def load_sheet(sheet_name: str) -> tuple[list[str], list[list[str]]]:
    with zipfile.ZipFile(DATASET_FILE) as archive:
        shared_strings = load_shared_strings(archive)
        rels = workbook_relationships(archive)
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))

        sheet_target = None
        for sheet in workbook.find("a:sheets", NS):
            if sheet.attrib["name"] == sheet_name:
                rel_id = sheet.attrib[f"{{{NS_REL}}}id"]
                sheet_target = "xl/" + rels[rel_id]
                break
        if sheet_target is None:
            raise ValueError(f"Sheet {sheet_name} not found")

        sheet_root = ET.fromstring(archive.read(sheet_target))
        rows = []
        for row in sheet_root.findall(".//a:sheetData/a:row", NS):
            row_values = {}
            for cell in row.findall("a:c", NS):
                ref = cell.attrib["r"]
                col_ref = re.match(r"[A-Z]+", ref).group(0)
                row_values[col_ref] = parse_cell_value(cell, shared_strings)
            rows.append(row_values)

    first_row = rows[0]
    ordered_columns = sorted(first_row.keys(), key=column_index)
    headers = [first_row[col] for col in ordered_columns]
    data = [[row.get(col, "") for col in ordered_columns] for row in rows[1:]]
    return headers, data


def build_numeric_data(headers: list[str], data: list[list[str]], selected_columns: list[str]) -> dict[str, np.ndarray]:
    index_map = {header: idx for idx, header in enumerate(headers)}
    numeric = {}
    for col in selected_columns:
        values = [float(row[index_map[col]]) for row in data]
        numeric[col] = np.array(values, dtype=float)
    return numeric


def sample_covariance(x: np.ndarray, y: np.ndarray) -> float:
    return float(np.cov(x, y, ddof=1)[0, 1])


def plot_scatterplots(series: dict[str, np.ndarray]) -> None:
    pairs = [
        ("CurrentRatio", "QuickRatio"),
        ("QuickRatio", "Earnings Yield "),
        ("CurrentRatio", "Earnings Yield "),
    ]
    labels = {
        "CurrentRatio": "Current Ratio",
        "QuickRatio": "Quick Ratio",
        "Earnings Yield ": "Earnings Yield",
    }

    fig, axes = plt.subplots(1, 3, figsize=(16, 5), dpi=180)
    fig.patch.set_facecolor("white")

    for ax, (x_name, y_name) in zip(axes, pairs):
        ax.scatter(series[x_name], series[y_name], s=14, alpha=0.45, color="#1f4e79", edgecolors="none")
        ax.set_title(f"{labels[x_name]} vs {labels[y_name]}", fontsize=11, weight="bold")
        ax.set_xlabel(labels[x_name], fontsize=9)
        ax.set_ylabel(labels[y_name], fontsize=9)
        ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.4)

    fig.suptitle("Dataset1 Scatterplots for Selected Numerical Variables", fontsize=14, weight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(SCATTERPLOT_FILE, bbox_inches="tight")
    plt.close(fig)


def chebyshev_bounds(avg: float, sd: float, k: int = 2) -> tuple[float, float, float, float]:
    lower = avg - k * sd
    upper = avg + k * sd
    inside_prob = 1 - (1 / (k ** 2))
    outside_prob = 1 / (k ** 2)
    return lower, upper, inside_prob, outside_prob


def format_num(value: float) -> str:
    return f"{value:.4f}"


def analysis_paragraphs(series: dict[str, np.ndarray]) -> list[str]:
    cov_cq = sample_covariance(series["CurrentRatio"], series["QuickRatio"])
    cov_qe = sample_covariance(series["QuickRatio"], series["Earnings Yield "])
    cov_ce = sample_covariance(series["CurrentRatio"], series["Earnings Yield "])

    paragraphs = [
        "Extra Activity 3 Report",
        "Dataset used: Dataset1 from the provided workbook \"Extra Activity-4 Dataset.xlsx\". The selected numerical variables are CurrentRatio, QuickRatio, and Earnings Yield.",
        "Task 3(i): Scatterplot analysis",
        "The scatterplot of CurrentRatio versus QuickRatio shows a moderate negative relationship. The points follow a downward-sloping pattern, which suggests that higher current ratio values are often associated with lower quick ratio values in this synthetic dataset.",
        "The scatterplot of QuickRatio versus Earnings Yield shows a moderate to strong negative relationship. As QuickRatio increases, Earnings Yield tends to decrease, although the points are still spread out enough to show that the relationship is not perfectly linear.",
        "The scatterplot of CurrentRatio versus Earnings Yield shows a very strong positive relationship. The points cluster close to an upward-sloping line, indicating that these two variables tend to increase together.",
        "Task 3(ii): Covariance analysis",
        f"Cov(CurrentRatio, QuickRatio) = {format_num(cov_cq)}. This negative covariance supports the scatterplot pattern and indicates that the two variables generally move in opposite directions.",
        f"Cov(QuickRatio, Earnings Yield) = {format_num(cov_qe)}. This is also negative, so when QuickRatio increases, Earnings Yield tends to decrease on average.",
        f"Cov(CurrentRatio, Earnings Yield) = {format_num(cov_ce)}. This positive covariance is the largest in the selected group, which indicates a strong direct relationship between these two variables.",
        "Covariance shows direction clearly, but its magnitude depends on the scale of the variables. Therefore, the sign is most useful here for interpretation: negative values indicate opposite movement and positive values indicate movement in the same direction.",
        "Task 4(i): Mean and standard deviation",
    ]

    label_map = {
        "CurrentRatio": "CurrentRatio",
        "QuickRatio": "QuickRatio",
        "Earnings Yield ": "Earnings Yield",
    }
    for column in SELECTED_COLUMNS:
        values = series[column]
        avg = mean(values)
        sd = stdev(values)
        interpretation = {
            "CurrentRatio": "The mean is very close to zero, which suggests that the scaled data is centered near zero. The standard deviation shows moderate spread around the center.",
            "QuickRatio": "The mean is also close to zero, but the standard deviation is larger than that of CurrentRatio, so QuickRatio values vary more widely.",
            "Earnings Yield ": "The mean is nearly zero and the standard deviation is the largest among the three selected variables, indicating comparatively higher variability.",
        }[column]
        paragraphs.append(
            f"{label_map[column]}: mean = {format_num(avg)}, standard deviation = {format_num(sd)}. {interpretation}"
        )

    paragraphs.extend(
        [
            "Task 4(ii): Chebyshev's inequality",
            "Using Chebyshev's inequality with k = 2, for any variable X with mean μ and standard deviation σ, P(μ - 2σ <= X <= μ + 2σ) >= 0.75. Equivalently, the probability that X lies below μ - 2σ or above μ + 2σ is at most 0.25.",
        ]
    )

    for column in SELECTED_COLUMNS:
        values = series[column]
        avg = mean(values)
        sd = stdev(values)
        lower, upper, inside_prob, outside_prob = chebyshev_bounds(avg, sd, 2)
        nice_name = {
            "CurrentRatio": "CurrentRatio",
            "QuickRatio": "QuickRatio",
            "Earnings Yield ": "Earnings Yield",
        }[column]
        paragraphs.append(
            f"For {nice_name}, μ = {format_num(avg)} and σ = {format_num(sd)}. Therefore, a Chebyshev bound with k = 2 gives [{format_num(lower)}, {format_num(upper)}]. Hence, the probability that {nice_name} lies within this interval is at least {inside_prob:.2f}, and the probability that it falls outside this interval is at most {outside_prob:.2f}."
        )

    paragraphs.append(
        "Interpretation: These bounds are conservative because Chebyshev's inequality works for any distribution with finite variance. Even without assuming normality, we can still guarantee that at least 75% of the observations for each selected variable should fall within two standard deviations of the mean."
    )
    return paragraphs


def make_paragraph(text: str, bold: bool = False, centered: bool = False) -> str:
    text_xml = escape(text)
    run_props = "<w:rPr><w:b/></w:rPr>" if bold else ""
    para_props = "<w:pPr><w:jc w:val=\"center\"/></w:pPr>" if centered else ""
    return (
        f"<w:p>{para_props}<w:r>{run_props}<w:t xml:space=\"preserve\">{text_xml}</w:t></w:r></w:p>"
    )


def image_paragraph(rid: str, width_emu: int, height_emu: int) -> str:
    return f"""
<w:p>
  <w:r>
    <w:drawing>
      <wp:inline distT="0" distB="0" distL="0" distR="0"
        xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
        xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
        xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
        <wp:extent cx="{width_emu}" cy="{height_emu}"/>
        <wp:docPr id="1" name="Scatterplots"/>
        <wp:cNvGraphicFramePr>
          <a:graphicFrameLocks noChangeAspect="1"/>
        </wp:cNvGraphicFramePr>
        <a:graphic>
          <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
            <pic:pic>
              <pic:nvPicPr>
                <pic:cNvPr id="0" name="scatterplots_dataset1.png"/>
                <pic:cNvPicPr/>
              </pic:nvPicPr>
              <pic:blipFill>
                <a:blip r:embed="{rid}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"/>
                <a:stretch><a:fillRect/></a:stretch>
              </pic:blipFill>
              <pic:spPr>
                <a:xfrm><a:off x="0" y="0"/><a:ext cx="{width_emu}" cy="{height_emu}"/></a:xfrm>
                <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
              </pic:spPr>
            </pic:pic>
          </a:graphicData>
        </a:graphic>
      </wp:inline>
    </w:drawing>
  </w:r>
</w:p>
""".strip()


def create_docx(paragraphs: list[str]) -> None:
    image_width_emu = 6_500_000
    image_height_emu = 2_200_000
    body_parts = []

    for idx, paragraph in enumerate(paragraphs):
        is_title = idx == 0
        is_heading = paragraph.startswith("Task ")
        body_parts.append(make_paragraph(paragraph, bold=is_title or is_heading, centered=is_title))
        if paragraph == "Task 3(i): Scatterplot analysis":
            body_parts.append(image_paragraph("rId1", image_width_emu, image_height_emu))

    body_parts.append("<w:sectPr><w:pgSz w:w=\"12240\" w:h=\"15840\"/><w:pgMar w:top=\"1440\" w:right=\"1440\" w:bottom=\"1440\" w:left=\"1440\" w:header=\"708\" w:footer=\"708\" w:gutter=\"0\"/></w:sectPr>")

    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:wpc="http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas"
 xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"
 xmlns:o="urn:schemas-microsoft-com:office:office"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
 xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"
 xmlns:v="urn:schemas-microsoft-com:vml"
 xmlns:wp14="http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing"
 xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
 xmlns:w10="urn:schemas-microsoft-com:office:word"
 xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
 xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml"
 xmlns:wpg="http://schemas.microsoft.com/office/word/2010/wordprocessingGroup"
 xmlns:wpi="http://schemas.microsoft.com/office/word/2010/wordprocessingInk"
 xmlns:wne="http://schemas.microsoft.com/office/word/2006/wordml"
 xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"
 mc:Ignorable="w14 wp14">
  <w:body>
    {''.join(body_parts)}
  </w:body>
</w:document>
"""

    rels_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/scatterplots_dataset1.png"/>
</Relationships>
"""

    content_types_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>
"""

    package_rels_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>
"""

    core_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
 xmlns:dc="http://purl.org/dc/elements/1.1/"
 xmlns:dcterms="http://purl.org/dc/terms/"
 xmlns:dcmitype="http://purl.org/dc/dcmitype/"
 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>Activity 3 Report</dc:title>
  <dc:creator>Codex</dc:creator>
  <cp:lastModifiedBy>Codex</cp:lastModifiedBy>
</cp:coreProperties>
"""

    app_xml = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"
 xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Microsoft Office Word</Application>
</Properties>
"""

    with zipfile.ZipFile(REPORT_FILE, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", content_types_xml)
        archive.writestr("_rels/.rels", package_rels_xml)
        archive.writestr("docProps/core.xml", core_xml)
        archive.writestr("docProps/app.xml", app_xml)
        archive.writestr("word/document.xml", document_xml)
        archive.writestr("word/_rels/document.xml.rels", rels_xml)
        archive.write(SCATTERPLOT_FILE, "word/media/scatterplots_dataset1.png")


def main() -> None:
    headers, data = load_sheet(TARGET_SHEET)
    numeric_series = build_numeric_data(headers, data, SELECTED_COLUMNS)
    plot_scatterplots(numeric_series)
    paragraphs = analysis_paragraphs(numeric_series)
    create_docx(paragraphs)
    print("Created:", REPORT_FILE)
    print("Created:", SCATTERPLOT_FILE)


if __name__ == "__main__":
    main()
