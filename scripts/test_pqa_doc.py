"""Run against an extracted/checked-out snapshot of the 22-file public tree."""
import importlib.util
from pathlib import Path
import shutil
import tempfile
import sys
spec = importlib.util.spec_from_file_location("pqa_doc", Path(__file__).with_name("pqa_doc.py"))
pqa = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pqa)
source = Path(sys.argv[1]).resolve()
pqa.check(source)
print("PASS positivo")
tests = [
 ("ID duplicado", "docs/pt-02.2/Casos_PT-02.2.tsv", "A02\tCT01", "A01\tCT01"),
 ("Estado CS1", "docs/pt-02.2/Casos_PT-02.2.tsv", "Ratificado; pendiente CS1","PASS CS1"),
 ("Evidencia", "docs/pt-02.2/Evidencia_PT-03.tsv", "Pendiente PT-03; sin ejecutar","Ejecutada"),
 ("Enlace", "STATE.md", "(AGENTS.md)","(NOEXISTE.md)"),
 ("Cobertura", "docs/pt-02.2/Cobertura_F.tsv", "A01 A02 A03","A01 A02"),
 ("Archivo prohibido", None, None, None),
]
for label, name, old, new in tests:
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)/"repo"
        shutil.copytree(source,dest,ignore=shutil.ignore_patterns(".git","__pycache__"))
        if name:
            path=dest/name
            content=path.read_text()
            if old not in content:
                raise RuntimeError(f"Fixture ausente: {label}")
            path.write_text(content.replace(old,new,1))
        else:
            (dest/"fixture.dll").write_text("synthetic")
        try:
            pqa.check(dest)
        except ValueError as e:
            print(f"PASS negativo {label}: {e}")
        else:
            raise RuntimeError(f"Mutación no detectada: {label}")
