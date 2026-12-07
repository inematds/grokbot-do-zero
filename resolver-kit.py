#!/usr/bin/env python3
"""resolver-kit.py (v7.3): o bloco copiável e a saída capturada nascem do que foi testado.
No v7.3 o kit mora num REPO PRÓPRIO (pedido do Nei, 14/11/2026), com uma tag por aula; o curso guarda só a captura:
  captura/blocos/<nome>.sh   o bloco que o aluno cola (rodado pelo captura/capturar.sh)
  captura/saidas/<nome>.txt  a saída real

Marcadores nas aulas (conteudo/pt/aulas/*.json):
  "conteudo": "@@bloco:a6a-receita@@"           → texto de captura/blocos/a6a-receita.sh
  "conteudo": "@@arquivo:aula6:receitas.py@@"   → o arquivo do kit na tag aula6 (git show aula6:receitas.py)
  "html": "@@saida:a6a-receita@@<p>…</p>"        → <pre> com captura/saidas/a6a-receita.txt, já escapado
O kit local vem de curso.json → "kit": {"local": "~/projetos/<kit>"}.

  python3 resolver-kit.py <curso>             # troca os marcadores no lugar (guarde uma cópia com marcadores antes)
  python3 resolver-kit.py <curso> --conferir  # bloco "Terminal …" × captura/blocos, "Arquivo · X (tag aulaN)" × kit
"""
import html, json, os, re, subprocess, sys
from pathlib import Path


def kit_de(curso):
    c = json.loads((curso / "conteudo/pt/curso.json").read_text(encoding="utf-8"))
    return Path(os.path.expanduser(c["kit"]["local"]))


def do_kit(kit, tag, caminho):
    r = subprocess.run(["git", "-C", str(kit), "show", f"{tag}:{caminho}"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"não achei {caminho} na tag {tag} do kit: {r.stderr.strip()}")
    return r.stdout.rstrip("\n")


def saida(cap, nome):
    p = cap / "saidas" / (nome + ".txt")
    if not p.exists():
        raise SystemExit(f"falta captura/saidas/{nome}.txt")
    return "<pre>" + html.escape(p.read_text(encoding="utf-8").strip("\n"), quote=False) + "</pre>"


def troca(v, cap, kit):
    if isinstance(v, str):
        v = re.sub(r"@@bloco:([\w-]+)@@", lambda m: (cap / "blocos" / (m.group(1) + ".sh")).read_text(encoding="utf-8").rstrip("\n"), v)
        v = re.sub(r"@@arquivo:(aula\d+):([\w./-]+)@@", lambda m: do_kit(kit, m.group(1), m.group(2)), v)
        return re.sub(r"@@saida:([\w-]+)@@", lambda m: saida(cap, m.group(1)), v)
    if isinstance(v, list):
        return [troca(x, cap, kit) for x in v]
    if isinstance(v, dict):
        return {a: troca(x, cap, kit) for a, x in v.items()}
    return v


def conferir(aulas, cap, kit):
    blocos = {p.read_text(encoding="utf-8").rstrip("\n") for p in (cap / "blocos").glob("*.sh")}
    ruins = total = 0
    for aula in sorted(aulas.glob("*.json")):
        for s in json.loads(aula.read_text(encoding="utf-8"))["secoes"]:
            for b in s.get("blocos", []):
                rot, c = b["rot"], b["conteudo"].rstrip("\n")
                m = re.match(r"(Arquivo|Trecho) · ([\w./-]+) \(tag (aula\d+)\)", rot)
                if rot.startswith("Terminal"):
                    ok = c in blocos
                elif m:
                    arq = do_kit(kit, m.group(3), m.group(2))
                    ok = arq == c if m.group(1) == "Arquivo" else c in arq
                else:
                    continue
                total += 1
                if not ok:
                    ruins += 1
                    print(f"DIVERGE  {aula.name} · {rot}")
    print(f"BLOCOS: {total - ruins}/{total} iguais ao kit testado")
    return 1 if ruins else 0


def main():
    if len(sys.argv) < 2:
        print(__doc__.strip()); return 2
    curso = Path(sys.argv[1]).resolve(); cap = curso / "captura"; aulas = curso / "conteudo/pt/aulas"; kit = kit_de(curso)
    if "--conferir" in sys.argv:
        return conferir(aulas, cap, kit)
    prontos = []
    for p in sorted(aulas.glob("*.json")):
        texto = p.read_text(encoding="utf-8")
        n = texto.count("@@") // 2
        if n:
            prontos.append((p, n, json.dumps(troca(json.loads(texto), cap, kit), ensure_ascii=False, indent=2) + "\n"))
    for p, n, novo in prontos:
        p.write_text(novo, encoding="utf-8")
        print(f"{p.name}: {n} marcador(es)")
    return conferir(aulas, cap, kit)


if __name__ == "__main__":
    sys.exit(main())
