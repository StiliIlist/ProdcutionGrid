from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import openpyxl
import json
path=Path("Prodcution Grid.xlsx")
assert path.is_file() and path.stat().st_size>0
with ZipFile(path) as z:
    assert z.testzip() is None, "Corrupt ZIP member"
    assert "xl/workbook.xml" in z.namelist()
wb=openpyxl.load_workbook(path, read_only=True, data_only=False, keep_links=False)
assert wb.sheetnames
report=[]
for ws in wb.worksheets:
    formulas=0
    errors=Counter()
    nonempty=0
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None: nonempty+=1
            if c.data_type=="f": formulas+=1
            if c.data_type=="e": errors[str(c.value)]+=1
    report.append({"sheet":ws.title,"nonempty_cells":nonempty,"formulas":formulas,"literal_errors":dict(errors)})
wb.close()
print(json.dumps(report,indent=2))
Path("workbook-qa-report.json").write_text(json.dumps(report,indent=2))
assert sum(r["nonempty_cells"] for r in report)>0
assert not any(r["literal_errors"] for r in report), "Workbook contains literal error cells"
print("Workbook package and structural scan passed; formulas were not recalculated.")
