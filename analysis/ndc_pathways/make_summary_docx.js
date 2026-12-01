// Class handout: FABLE-Pakistan AFOLU NDC pathways. Reads summary_data.json
// (written by make_summary_data.py) and writes NDC_Pathways_Class_Summary.docx.
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType,
  ShadingType, AlignmentType, HeadingLevel, LevelFormat, BorderStyle, PageOrientation,
  Footer, PageNumber,
} = require("docx");

const D = JSON.parse(fs.readFileSync(path.join(__dirname, "summary_data.json"), "utf8"));
const FONT = "Arial";
const W = 15398 - 2 * 1000; // A4 landscape width minus margins (DXA)

const p = (text, o = {}) => new Paragraph({
  spacing: { after: o.after ?? 100 },
  children: (Array.isArray(text) ? text : [text]).map((t) =>
    typeof t === "string" ? new TextRun({ text: t, size: o.size ?? 21, bold: o.bold, italics: o.italics }) : t),
});
const b = (text) => new TextRun({ text, bold: true, size: 21 });
const h1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(t)] });
const h2 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(t)] });
const bullet = (parts) => new Paragraph({
  numbering: { reference: "bul", level: 0 }, spacing: { after: 60 },
  children: (Array.isArray(parts) ? parts : [parts]).map((t) => typeof t === "string" ? new TextRun({ text: t, size: 21 }) : t),
});

const border = { style: BorderStyle.SINGLE, size: 4, color: "B7C4C0" };
const borders = { top: border, bottom: border, left: border, right: border };
function table(header, rows, widths, opts = {}) {
  const total = widths.reduce((a, c) => a + c, 0);
  const scale = W / total;
  const w = widths.map((x) => Math.round(x * scale));
  w[w.length - 1] += W - w.reduce((a, c) => a + c, 0);
  const cell = (txt, i, head, fill) => new TableCell({
    width: { size: w[i], type: WidthType.DXA }, borders,
    margins: { top: 50, bottom: 50, left: 80, right: 80 },
    shading: head ? { fill: "1F4E5A", type: ShadingType.CLEAR, color: "auto" }
      : fill ? { fill, type: ShadingType.CLEAR, color: "auto" } : undefined,
    children: [new Paragraph({ children: [new TextRun({
      text: String(txt ?? ""), size: opts.size ?? 18, bold: head || (opts.boldFirst && i === 0),
      color: head ? "FFFFFF" : undefined, font: FONT })] })],
  });
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: w,
    rows: [
      new TableRow({ tableHeader: true, children: header.map((t, i) => cell(t, i, true)) }),
      ...rows.map((r) => new TableRow({ cantSplit: true, children: r.cells.map((t, i) => cell(t, i, false, r.fill)) })),
    ],
  });
}
const BAND_FILL = { "Conditional (≥50%)": "C9E7D2", "Unconditional NDC 3.0 (≥17%)": "DCEFE2",
  "Unconditional 2021 (≥15%)": "EEF6E6", "Below NDC share": "FFF3D6", "Above BAU": "F8D7D3" };

const kids = [];
kids.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun("FABLE-Pakistan: AFOLU NDC Pathways — Class Summary")] }));
kids.push(p(D.subtitle, { italics: true, after: 200 }));

// ---- key
kids.push(h1("Key: Pakistan's NDC targets and how pathways are checked"));
kids.push(table(["NDC", "Headline target", "Reference", "Target year", "Unconditional", "Conditional"], D.ndc_targets.map((r) => ({ cells: r })), [16, 30, 14, 10, 12, 12], { size: 19, boldFirst: true }));
kids.push(p("", { after: 80 }));
kids.push(table(["NDC check (band)", "Meaning: cut in AFOLU emissions vs Current Trends (the BAU proxy)"],
  D.bands.map((r) => ({ cells: r, fill: BAND_FILL[r[0]] })), [22, 78], { size: 19, boldFirst: true }));
kids.push(p("", { after: 60 }));
for (const n of D.notes) kids.push(bullet(n));

// ---- current trends
kids.push(h1("1. Current Trends (the baseline)"));
for (const n of D.ct_points) kids.push(bullet(n));
kids.push(h2("What drives the emissions (formula trace)"));
for (const n of D.formula_points) kids.push(bullet(n));

// ---- results
kids.push(h1("2. Results: every pathway on the same baseline"));
kids.push(p(D.results_intro));
kids.push(table(["Pathway", "2030 Mt", "Δ2030", "Δ2035", "Δ2050", "NDC check 2030", "NDC check 2035", "Undernourished 2050", "Trade-offs vs CT"],
  D.results.map((r) => ({ cells: r, fill: BAND_FILL[r[6]] })), [20, 8, 8, 8, 8, 17, 17, 10, 20], { size: 17, boldFirst: true }));

// ---- ideal
kids.push(h1("3. NDC_Ideal: three illustrative pathways with no trade-offs"));
kids.push(p(D.ideal_intro));
kids.push(table(["NDC measure", "Lever", "Current Trends", ...D.ideal_names], D.ideal_levers.map((r) => ({ cells: r })), [22, 16, 14, 16, 16, 16], { size: 18, boldFirst: true }));
kids.push(p("", { after: 60 }));
for (const n of D.ideal_points) kids.push(bullet(n));

// ---- lessons
kids.push(h1("4. What the class missed, and what the model cannot do"));
kids.push(h2("Levers"));
for (const n of D.lessons) kids.push(bullet(n));
kids.push(h2("Model caveats"));
for (const n of D.caveats) kids.push(bullet(n));

// ---- feedback
kids.push(h1("5. Feedback by pathway"));
kids.push(table(["Pathway", "What worked", "Ignored / revisit", "Question"], D.feedback.map((r) => ({ cells: r })), [10, 30, 36, 24], { size: 16, boldFirst: true }));

// ---- questions
kids.push(h1("6. For discussion"));
D.questions.forEach((q, i) => kids.push(new Paragraph({ numbering: { reference: "num", level: 0 }, spacing: { after: 80 }, children: [new TextRun({ text: q, size: 21 })] })));

const doc = new Document({
  creator: "FABLE-Pakistan", title: "AFOLU NDC Pathways — Class Summary",
  styles: {
    default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", run: { font: FONT, size: 36, bold: true, color: "1F4E5A" }, paragraph: { spacing: { before: 0, after: 80 }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 27, bold: true, color: "1F4E5A" }, paragraph: { spacing: { before: 260, after: 110 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 23, bold: true, color: "2E6B78" }, paragraph: { spacing: { before: 160, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [
    { reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 400, hanging: 260 } } } }] },
    { reference: "num", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 400, hanging: 300 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 850, bottom: 850, left: 1000, right: 1000 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [
      new TextRun({ text: "FABLE-Pakistan NDC pathways · page ", size: 16, color: "6B7B78" }),
      new TextRun({ children: [PageNumber.CURRENT], size: 16, color: "6B7B78" })] })] }) },
    children: kids,
  }],
});
Packer.toBuffer(doc).then((buf) => {
  const out = path.join(__dirname, "NDC_Pathways_Class_Summary.docx");
  fs.writeFileSync(out, buf);
  console.log("wrote", out);
});
