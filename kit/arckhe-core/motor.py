#!/usr/bin/env python3
"""ARCKHÉ AI Core - motor central de EXEMPLO (didatico).

Mostra, em um arquivo so e sem dependencias, o laco do motor central da proposta:
receber trabalho -> consultar workflow -> criar estado -> executar a proxima etapa ->
validar -> salvar checkpoint -> concluir ou continuar.

Nao chama IA. Etapas "agente"/"verificador" param o trabalho com um CONTINUAR.md
dizendo qual skill usar e qual arquivo entregar; quem executa (Claude Code, Codex...)
faz a etapa e roda o motor de novo. Em producao, a proposta e usar o motor do
inemaccbot (https://github.com/linnoff88-dev/arckhe-ccbot) em vez deste.

Uso:
  python3 motor.py novo <workflow> ["objetivo"]   cria trabalhos/job-NNNNNN e poe na fila
  python3 motor.py rodar <job-id>                 executa ate concluir ou precisar esperar
  python3 motor.py fila                           roda todos os trabalhos pendentes (papel do vigia)
  python3 motor.py aprovar <job-id>               aprovacao humana (workflows AL4)
  python3 motor.py status [job-id]                mostra o estado
  python3 motor.py relatorio                      resumo de status e falhas (papel do observador)
"""
import json
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

RAIZ = Path(os.environ.get("INEMA_CORE_DIR", Path(__file__).resolve().parent))
PENDENTES = {"na_fila", "aguardando", "executando"}


def agora():
    return datetime.now().isoformat(timespec="seconds")


def ler(p, padrao=None):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return padrao


def gravar(p, dados):
    p = Path(p)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(p)  # troca atomica: estado nunca fica pela metade


def log(job_dir, msg):
    with open(Path(job_dir) / "execucao.log", "a", encoding="utf-8") as f:
        f.write(f"{agora()} {msg}\n")


def nome_etapa(e):
    return e.get("nome") or e.get("skill")


def novo(workflow, objetivo=""):
    wf = ler(RAIZ / "workflows" / f"{workflow}.json")
    if wf is None:
        sys.exit(f"workflow nao encontrado: workflows/{workflow}.json")
    (RAIZ / "trabalhos").mkdir(exist_ok=True)
    (RAIZ / "fila").mkdir(exist_ok=True)
    n = len(list((RAIZ / "trabalhos").glob("job-*"))) + 1
    job = f"job-{n:06d}"
    d = RAIZ / "trabalhos" / job
    (d / "arquivos").mkdir(parents=True)
    (d / "evidencias").mkdir()
    (d / "objetivo.md").write_text(f"# Objetivo\n\n{objetivo or wf.get('descricao', '')}\n", encoding="utf-8")
    gravar(d / "plano.json", wf)  # o plano congela o workflow na hora da criacao
    etapas = wf["etapas"]
    gravar(d / "estado.json", {
        "id": job, "workflow": wf["nome"], "status": "na_fila",
        "etapa_idx": 0, "etapa": nome_etapa(etapas[0]),
        "tentativa": 0, "proxima_etapa": nome_etapa(etapas[1]) if len(etapas) > 1 else None,
        "autonomia": wf.get("autonomia", "AL4"), "criado": agora(), "motivo": "",
    })
    (RAIZ / "fila" / job).write_text(agora() + "\n", encoding="utf-8")
    log(d, f"criado a partir de {workflow}")
    print(job)
    return job


def continuar(d, est, etapa, texto):
    (d / "CONTINUAR.md").write_text(
        f"# CONTINUAR - {est['id']}\n\n"
        f"- Workflow: {est['workflow']} ({est['autonomia']})\n"
        f"- Etapa parada: {nome_etapa(etapa)} (tipo {etapa['tipo']})\n"
        f"- Status: {est['status']}\n\n## O que falta\n\n{texto}\n\n"
        "## Regras\n\n- Leia AGENTS.md e agentes/executor.md.\n- Nao refaca etapas concluidas.\n"
        "- Nao altere o objetivo nem os criterios de aprovacao.\n"
        f"- Depois, rode: python3 motor.py rodar {est['id']}\n",
        encoding="utf-8")


def rodar(job):
    d = RAIZ / "trabalhos" / job
    est = ler(d / "estado.json")
    if est is None:
        sys.exit(f"trabalho nao encontrado: {job}")
    if est["status"] in ("concluido", "falhou", "reprovado"):
        print(f"{job}: {est['status']} (nada a fazer)")
        return est["status"]
    wf = ler(d / "plano.json")
    etapas = wf["etapas"]
    limite = wf.get("max_tentativas", 2)
    prazo = wf.get("tempo_maximo_min", 180) * 60
    inicio = datetime.fromisoformat(est["criado"]).timestamp()

    while est["etapa_idx"] < len(etapas):
        if time.time() - inicio > prazo:
            est.update(status="falhou", motivo=f"passou de {wf.get('tempo_maximo_min', 180)} min")
            break
        e = etapas[est["etapa_idx"]]
        nome = nome_etapa(e)
        est.update(status="executando", etapa=nome)
        gravar(d / "estado.json", est)
        tipo = e["tipo"]

        if tipo == "motor":
            script = RAIZ / "motores" / f"{nome}.sh"
            if not script.exists():
                est.update(status="falhou", motivo=f"motor ausente: motores/{nome}.sh")
                break
            r = subprocess.run(["bash", str(script)], cwd=d, capture_output=True, text=True,
                               env={**os.environ, "JOB_DIR": str(d)}, timeout=e.get("timeout_s", 600))
            log(d, f"motor {nome} -> codigo {r.returncode}")
            if r.returncode != 0:
                est["tentativa"] += 1
                if est["tentativa"] > limite:
                    est.update(status="falhou", motivo=f"{nome}: {r.stderr.strip()[-200:]}")
                    break
                continue  # tenta de novo dentro do limite
        elif tipo in ("agente", "verificador"):
            saida = d / "arquivos" / f"{nome}.md"
            if not saida.exists():
                est.update(status="aguardando", motivo=f"{tipo} com a skill {nome}")
                continuar(d, est, e,
                          f"Use a skill `skills/{nome}` e grave o resultado em `arquivos/{nome}.md`."
                          + ("\nO verificador termina o arquivo com uma linha APROVADO ou REPROVADO: <motivo>."
                             if tipo == "verificador" else ""))
                gravar(d / "estado.json", est)
                log(d, f"aguardando {tipo} {nome}")
                return est["status"]
            if tipo == "verificador":
                ultima = saida.read_text(encoding="utf-8").strip().splitlines()[-1:] or [""]
                if not ultima[0].startswith("APROVADO"):
                    est.update(status="reprovado", motivo=ultima[0] or "verificador sem veredito")
                    break
        elif tipo == "espera":
            pronto = d / "arquivos" / f"{nome}.pronto"
            if not pronto.exists():
                est.update(status="aguardando", motivo=f"espera {nome}")
                continuar(d, est, e, f"Aguardar o servico externo. Quando terminar, deve existir `arquivos/{nome}.pronto`."
                                     " O vigia (motor.py fila) confere sozinho; nao fique esperando com a IA aberta.")
                gravar(d / "estado.json", est)
                return est["status"]
        else:
            est.update(status="falhou", motivo=f"tipo de etapa desconhecido: {tipo}")
            break

        # checkpoint: etapa validada, avanca
        res = ler(d / "resultado.json", {"etapas": []})
        res["etapas"].append({"etapa": nome, "tipo": tipo, "em": agora(), "tentativas": est["tentativa"] + 1})
        gravar(d / "resultado.json", res)
        est["etapa_idx"] += 1
        est["tentativa"] = 0
        nxt = est["etapa_idx"] + 1
        est["proxima_etapa"] = nome_etapa(etapas[nxt]) if nxt < len(etapas) else None
        est["motivo"] = ""
        gravar(d / "estado.json", est)
        log(d, f"checkpoint {nome}")

    if est["etapa_idx"] >= len(etapas) and est["status"] == "executando":
        if est["autonomia"] == "AL5" or est.get("aprovado"):
            est.update(status="concluido", etapa=None)
        else:
            est.update(status="validando", motivo="AL4: aguarda verificacao humana (motor.py aprovar)")
    gravar(d / "estado.json", est)
    if est["status"] in ("concluido", "falhou", "reprovado"):
        (RAIZ / "fila" / job).unlink(missing_ok=True)
        (d / "CONTINUAR.md").unlink(missing_ok=True)
        if est["status"] != "concluido":
            with open(RAIZ / "logs" / "falhas.log", "a", encoding="utf-8") as f:
                f.write(f"{agora()} {job} {est['workflow']} {est['status']}: {est['motivo']}\n")
    log(d, f"status {est['status']} {est['motivo']}")
    print(f"{job}: {est['status']} {est['motivo']}".rstrip())
    return est["status"]


def aprovar(job):
    d = RAIZ / "trabalhos" / job
    est = ler(d / "estado.json")
    if est["status"] != "validando":
        sys.exit(f"{job} nao esta aguardando aprovacao (status {est['status']})")
    est.update(status="concluido", aprovado=agora(), motivo="", etapa=None)
    gravar(d / "estado.json", est)
    (RAIZ / "fila" / job).unlink(missing_ok=True)
    log(d, "aprovado por humano")
    print(f"{job}: concluido")


def fila():
    for p in sorted((RAIZ / "fila").glob("job-*")):
        est = ler(RAIZ / "trabalhos" / p.name / "estado.json", {})
        if est.get("status") in PENDENTES:
            rodar(p.name)


def status(job=None):
    jobs = [job] if job else sorted(x.name for x in (RAIZ / "trabalhos").glob("job-*"))
    for j in jobs:
        e = ler(RAIZ / "trabalhos" / j / "estado.json", {})
        print(f"{j}  {e.get('workflow')}  {e.get('status')}  etapa={e.get('etapa')}  {e.get('motivo', '')}")


def relatorio():
    cont = {}
    for p in (RAIZ / "trabalhos").glob("job-*/estado.json"):
        s = ler(p)["status"]
        cont[s] = cont.get(s, 0) + 1
    falhas = (RAIZ / "logs" / "falhas.log")
    linhas = falhas.read_text(encoding="utf-8").splitlines() if falhas.exists() else []
    out = RAIZ / "logs" / f"observador-{datetime.now():%Y-%m-%d}.md"
    out.write_text("# Observador\n\n" + "\n".join(f"- {k}: {v}" for k, v in sorted(cont.items()))
                   + "\n\n## Ultimas falhas\n\n" + ("\n".join(f"- {x}" for x in linhas[-20:]) or "- nenhuma") + "\n",
                   encoding="utf-8")
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    (RAIZ / "logs").mkdir(exist_ok=True)
    a = sys.argv[1:]
    cmds = {"novo": lambda: novo(a[1], a[2] if len(a) > 2 else ""), "rodar": lambda: rodar(a[1]),
            "fila": fila, "aprovar": lambda: aprovar(a[1]), "status": lambda: status(a[1] if len(a) > 1 else None),
            "relatorio": relatorio}
    if not a or a[0] not in cmds:
        print(__doc__)
        sys.exit(2)
    cmds[a[0]]()
