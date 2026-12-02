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
error_locations=[]
for ws in wb.worksheets:
    formulas=0
    errors=Counter()
    nonempty=0
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None: nonempty+=1
            if c.data_type=="f": formulas+=1
            if c.data_type=="e":
                errors[str(c.value)]+=1
                error_locations.append((ws.title,c.coordinate,str(c.value)))
    report.append({"sheet":ws.title,"nonempty_cells":nonempty,"formulas":formulas,"literal_errors":dict(errors)})
wb.close()
import csv
with Path('workbook-error-locations.csv').open('w',newline='',encoding='utf-8') as f:
    writer=csv.writer(f)
    writer.writerow(['worksheet','cell','stored_error'])
    writer.writerows(error_locations)
print(f'Worksheet count: {len(report)}; formula count: {sum(r["formulas"] for r in report)}; literal errors: {len(error_locations)}')
# Report only coordinates, types and formula function names, never business data.
from collections import defaultdict
import re
focus={"Master Menu","Main Pack Out","Dashboard WIP"}
group=defaultdict(Counter)
for sheet,coordinate,error in error_locations:
    group[sheet][(re.match(r"[A-Z]+",coordinate).group(),error)]+=1
print("ERROR COLUMN CONCENTRATION")
for sheet in sorted(focus):
    print(sheet,group[sheet].most_common(20))
# Inspect formula patterns without logging literal contents or references to people.
wb2=openpyxl.load_workbook(path,read_only=True,data_only=False,keep_links=False)
for sheet in sorted(focus):
    ws=wb2[sheet]
    functions=Counter()
    dependencies=Counter()
    for row in ws.iter_rows():
        for cell in row:
            if cell.data_type=="f" and isinstance(cell.value,str):
                functions.update(re.findall(r"\b([A-Z][A-Z0-9_.]*)\s*\(",cell.value.upper()))
                for target in focus:
                    if target!=sheet and ("'"+target+"'!") in cell.value:
                        dependencies[target]+=1
    print("FORMULA PATTERNS",sheet,functions.most_common(15),"FOCUS REFERENCES",dict(dependencies))
wb2.close()
print(json.dumps(report,indent=2))
Path("workbook-qa-report.json").write_text(json.dumps(report,indent=2))
assert sum(r["nonempty_cells"] for r in report)>0
assert not any(r["literal_errors"] for r in report), "Workbook contains literal error cells"
print("Workbook package and structural scan passed; formulas were not recalculated.")
