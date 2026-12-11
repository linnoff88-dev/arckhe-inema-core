#!/usr/bin/env python3
"""Testes do motor de exemplo. Rodam numa copia temporaria do kit, sem IA e sem rede.

  python3 testes/test_motor.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
falhas = 0


def caso(nome, cond):
    global falhas
    print(("ok   " if cond else "FALHA") + " " + nome)
    falhas += 0 if cond else 1


def novo_kit():
    d = Path(tempfile.mkdtemp(prefix="arckhe-core-"))
    shutil.copytree(KIT, d / "k", ignore=shutil.ignore_patterns("trabalhos", "fila", "logs", "__pycache__"))
    return d / "k"


def m(raiz, *args):
    r = subprocess.run([sys.executable, str(raiz / "motor.py"), *args], capture_output=True, text=True,
                       env={**os.environ, "INEMA_CORE_DIR": str(raiz)})
    return r.stdout.strip()


def est(raiz, job):
    return json.loads((raiz / "trabalhos" / job / "estado.json").read_text())


# 1. fluxo completo: motor -> para no agente -> verificador -> motor -> AL4 espera humano
r = novo_kit()
job = m(r, "novo", "exemplo", "teste")
caso("novo cria job-000001 na fila", job == "job-000001" and (r / "fila" / job).exists())
m(r, "rodar", job)
e = est(r, job)
caso("para na etapa do agente com CONTINUAR.md", e["status"] == "aguardando" and e["etapa"] == "criar-resumo"
     and (r / "trabalhos" / job / "CONTINUAR.md").exists())
caso("motor coletar rodou antes", (r / "trabalhos" / job / "arquivos" / "dados.txt").exists())
(r / "trabalhos" / job / "arquivos" / "criar-resumo.md").write_text("Resumo curto.\n")
m(r, "fila")  # o vigia retoma
caso("retoma e para no verificador", est(r, job)["etapa"] == "revisar-conteudo")
(r / "trabalhos" / job / "arquivos" / "revisar-conteudo.md").write_text("tudo certo\nAPROVADO\n")
m(r, "rodar", job)
e = est(r, job)
caso("AL4: termina em validando, aguardando humano", e["status"] == "validando")
caso("publicar rodou", (r / "trabalhos" / job / "arquivos" / "publicado.md").exists())
m(r, "aprovar", job)
caso("aprovar conclui e tira da fila", est(r, job)["status"] == "concluido" and not (r / "fila" / job).exists())
res = json.loads((r / "trabalhos" / job / "resultado.json").read_text())
caso("4 checkpoints, um por etapa", [x["etapa"] for x in res["etapas"]] ==
     ["coletar", "criar-resumo", "revisar-conteudo", "publicar"])
m(r, "rodar", job)
res2 = json.loads((r / "trabalhos" / job / "resultado.json").read_text())
caso("rodar de novo nao refaz etapas", len(res2["etapas"]) == 4)

# 2. verificador reprova -> bloqueia e registra falha
job2 = m(r, "novo", "exemplo")
m(r, "rodar", job2)
(r / "trabalhos" / job2 / "arquivos" / "criar-resumo.md").write_text("x\n")
(r / "trabalhos" / job2 / "arquivos" / "revisar-conteudo.md").write_text("REPROVADO: numero inventado\n")
m(r, "rodar", job2)
caso("reprovacao bloqueia a entrega", est(r, job2)["status"] == "reprovado"
     and not (r / "trabalhos" / job2 / "arquivos" / "publicado.md").exists())
caso("reprovacao vai para logs/falhas.log", "numero inventado" in (r / "logs" / "falhas.log").read_text())

# 3. motor que falha: tenta de novo ate o limite e falha com motivo
(r / "motores" / "coletar.sh").write_text("echo quebrou >&2; exit 1\n")
job3 = m(r, "novo", "exemplo")
m(r, "rodar", job3)
e = est(r, job3)
caso("motor quebrado: falhou apos max_tentativas", e["status"] == "falhou" and "quebrou" in e["motivo"])
log = (r / "trabalhos" / job3 / "execucao.log").read_text()
caso("tentou 3 vezes (1 + 2 retentativas)", log.count("motor coletar -> codigo 1") == 3)

# 4. etapa de espera + AL5 conclui sem humano
r = novo_kit()
(r / "workflows" / "espera.json").write_text(json.dumps({
    "nome": "espera", "autonomia": "AL5", "max_tentativas": 1, "tempo_maximo_min": 60,
    "etapas": [{"tipo": "motor", "nome": "coletar"}, {"tipo": "espera", "nome": "aguardar_servico"}]}))
job4 = m(r, "novo", "espera")
m(r, "rodar", job4)
caso("espera: aguardando sem IA aberta", est(r, job4)["status"] == "aguardando")
(r / "trabalhos" / job4 / "arquivos" / "aguardar_servico.pronto").write_text("")
m(r, "fila")
caso("AL5 conclui sozinho quando o servico fica pronto", est(r, job4)["status"] == "concluido")
caso("relatorio do observador conta os status", "concluido: 1" in m(r, "relatorio"))

print(f"\n{'TUDO OK' if not falhas else str(falhas) + ' FALHA(S)'}")
sys.exit(1 if falhas else 0)
