"""PQA público de los contratos ratificados. No certifica C01 privado ni CS1."""
from pathlib import Path
import csv
import re
import sys
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
F = set("F001 F002 F003 F004 F005 F019 F020 F021 F026 F027 F083 F086 F096 F097 F098 F099".split())

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def rows(root, name, ids):
    with (root / "docs/pt-02.2" / name).open(encoding="utf-8-sig", newline="") as f:
        records = list(csv.DictReader(f, delimiter="\t"))
    require(len(records) == len(ids) and {r["ID"] for r in records} == ids, f"{name}: IDs faltantes, nuevos o duplicados")
    return records

def check(root):
    seq = lambda prefix, count: {f"{prefix}{i:02}" for i in range(1,count+1)}
    ct = rows(root, "Indice_contratos.tsv", seq("CT",5))
    cases = rows(root, "Casos_PT-02.2.tsv", seq("A",46))
    evid = rows(root, "Evidencia_PT-03.tsv", seq("E",11))
    dec = rows(root, "Decisiones_PT-02.2.tsv", seq("P",4))
    coverage = rows(root, "Cobertura_F.tsv", F)
    criteria = re.findall(r"^### (F\d{3})\b", (root/"docs/pt-02.1/aceptacion.md").read_text(encoding="utf-8"), re.M)
    require(len(criteria)==len(F) and set(criteria)==F, "Criterios F: faltantes o duplicados")
    contracts = {r["ID"]:r for r in ct}
    case_by_contract = defaultdict(set)
    by_f = defaultdict(set)
    for row in cases:
        name = row["ID"]
        contract = row["Contrato"]
        refs = set(row["Criterios"].split())
        require(contract in contracts and refs and refs <= F, f"{name}: contrato o F inválido")
        require(row["Estado"] == "Ratificado; pendiente CS1", f"{name}: estado no autorizado para este corte")
        require(all(row[k].strip() for k in ("Entorno","Precondición","Evento","Resultado observable","Control adverso")), f"{name}: campo vacío")
        case_by_contract[contract].add(name)
        for f in refs:
            by_f[f].add(name)
    require(set(by_f)==F, "Cobertura incompleta")
    core = []
    for name, row in contracts.items():
        require(row["Estado"]=="Ratificado documentalmente", f"{name}: estado alterado")
        require(set(row["Casos nuevos"].split())==case_by_contract[name], f"{name}: casos incongruentes")
        fs = row["Núcleo"].split()
        require(all(by_f[f] & case_by_contract[name] for f in fs), f"{name}: núcleo sin cobertura")
        core.extend(fs)
    require(len(core)==len(F) and set(core)==F, "Núcleo F incompleto o duplicado")
    for row in coverage:
        f=row["ID"]
        require(set(row["Casos vinculados"].split())==by_f[f] and int(row["Cantidad"])==len(by_f[f]), f"{f}: tabla de cobertura incongruente")
        require(row["Estado"]=="Pendiente CS1", f"{f}: estado de prueba alterado")
    for row in evid:
        require(set(row["Contrato"].split()) and set(row["Contrato"].split()) <= set(contracts), f"{row['ID']}: CT inválido")
        require(row["Estado"]=="Pendiente PT-03; sin ejecutar", f"{row['ID']}: estado alterado")
    require(set().union(*(set(r["Contrato"].split()) for r in evid))==set(contracts), "Evidencia sin cobertura de CT")
    require(all(r["Estado"]=="Ratificada" and r["Acta"]=="PT-02.2-RAT" for r in dec), "P01–P04: estado alterado")
    for path in root.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for target in re.findall(r"\]\(([^\s)]+)\)", path.read_text(encoding="utf-8")):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:",target) or target.startswith("#"):
                continue
            relative = target.split("#",1)[0]
            if relative:
                require((path.parent/relative).exists(), f"{path.relative_to(root)}: enlace roto {target}")
    for path in root.rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        rel=path.relative_to(root)
        require(path.suffix.lower() not in {".dll",".exe",".pdb",".crp",".zip",".7z",".pfx",".key"} and not (set(rel.parts)&{"private","local"}) and not path.name.startswith(".env"), f"Archivo privado/binario no permitido: {rel}")

if __name__=="__main__":
    try:
        check(ROOT)
    except (ValueError, KeyError, OSError) as e:
        print(f"FAIL PQA-doc: {e}", file=sys.stderr)
        sys.exit(1)
    print("PASS PQA-doc: 5 CT, 46 A, 16 F, 4 P, 11 E; enlaces y política de archivos. Sin pruebas CS1 ni C01 privado.")
