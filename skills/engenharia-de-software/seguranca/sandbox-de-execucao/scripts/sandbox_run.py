#!/usr/bin/env python3
"""sandbox_run.py — runner de execução isolada da skill Sandbox de Execução
(SKILL-HERMES-SEG-001).

Executa código Python não confiável (escrito por agente ou de origem externa)
dentro de um container Docker efêmero e endurecido:

  --network none          sem rede: nenhuma chamada sai do container
  (sem -e)                nenhuma variável de ambiente do host é passada
  --read-only             filesystem somente leitura (scratch: tmpfs /tmp)
  --memory/--memory-swap  teto de RAM (padrão 128 MB, swap bloqueado)
  --pids-limit            teto de processos (padrão 64) — trava fork bomb
  --cap-drop ALL          nenhuma capability Linux
  --security-opt no-new-privileges
  --user nobody           processo sem privilégio dentro do container
  timeout com kill + rm   processo que estoura o tempo NÃO deixa container vivo

Falha fechada: se o Docker não estiver disponível, o runner recusa a execução
com erro explícito. NUNCA cai para subprocess no host.

Uso:
  python3 sandbox_run.py --code "print('oi')"
  python3 sandbox_run.py --file script.py [--image python:3.12-slim]
                           [--timeout 10] [--memory-mb 128] [--pids 64]

Saída: um JSON na stdout com exit_code, classification, stdout, stderr,
duration_s, timed_out e container_removed.
Exit codes do próprio runner: 0 = o resultado está no JSON (o código executado
pode ter falhado — veja classification); 2 = uso inválido; 3 = Docker
indisponível (execução recusada).
"""

import argparse
import json
import shutil
import subprocess
import sys
import time
import uuid

DEFAULT_IMAGE = "python:3.12-slim"
DEFAULT_TIMEOUT = 10
DEFAULT_MEMORY_MB = 128
DEFAULT_PIDS = 64

# Variáveis que NÓS definimos dentro do container (não vêm do host).
CONTAINER_ENV = {
    "PYTHONDONTWRITEBYTECODE": "1",
    "PYTHONUNBUFFERED": "1",
    "HOME": "/tmp",
}


def classify(exit_code, timed_out):
    """Classifica o resultado da execução."""
    if timed_out:
        return "timeout"
    if exit_code == 0:
        return "ok"
    if exit_code == 137:  # 128 + SIGKILL — assinatura clássica de OOM kill
        return "oom_killed"
    if exit_code in (126, 127):
        return "runtime_error"
    return "error"


def docker_available():
    """True somente se o binário docker existe E o daemon responde."""
    if shutil.which("docker") is None:
        return False
    try:
        proc = subprocess.run(
            ["docker", "info", "--format", "{{.ServerVersion}}"],
            capture_output=True, text=True, timeout=15,
        )
        return proc.returncode == 0
    except Exception:
        return False


def _docker(args, timeout=30):
    return subprocess.run(["docker"] + args, capture_output=True, text=True,
                          timeout=timeout)


def run_code(code, image=DEFAULT_IMAGE, timeout=DEFAULT_TIMEOUT,
             memory_mb=DEFAULT_MEMORY_MB, pids_limit=DEFAULT_PIDS):
    """Executa `code` (string Python) na sandbox. Retorna dict estruturado.

    Levanta RuntimeError se o Docker estiver indisponível — falha fechada,
    sem fallback para o host.
    """
    if not docker_available():
        raise RuntimeError(
            "Docker indisponível: execução recusada (falha fechada). "
            "Nenhum fallback para subprocess no host é permitido."
        )

    name = "hermes-sandbox-" + uuid.uuid4().hex[:12]
    run_args = [
        "run", "-i",
        "--name", name,
        "--network", "none",
        "--read-only",
        "--tmpfs", "/tmp:size=16m,mode=1777",
        "--memory", "%dm" % memory_mb,
        "--memory-swap", "%dm" % memory_mb,
        "--pids-limit", str(pids_limit),
        "--cpus", "1",
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges",
        "--user", "65534:65534",
    ]
    for key, value in CONTAINER_ENV.items():
        run_args += ["-e", "%s=%s" % (key, value)]
    run_args += [image, "python3", "-u", "-"]

    timed_out = False
    exit_code = None
    stdout, stderr = "", ""
    start = time.monotonic()
    proc = subprocess.Popen(
        ["docker"] + run_args,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        text=True,
    )
    try:
        stdout, stderr = proc.communicate(input=code, timeout=timeout + 5)
        exit_code = proc.returncode
    except subprocess.TimeoutExpired:
        timed_out = True
        # Mata o container pelo nome — matar só o processo `docker run` do
        # cliente pode deixar o container rodando no daemon.
        try:
            _docker(["kill", name], timeout=10)
        except Exception:
            pass
        try:
            stdout, stderr = proc.communicate(timeout=10)
        except Exception:
            proc.kill()
            stdout, stderr = proc.communicate()
        exit_code = 124
    finally:
        # O container é sempre removido, em qualquer desfecho.
        removed = False
        try:
            rm = _docker(["rm", "-f", name], timeout=15)
            removed = rm.returncode == 0
        except Exception:
            removed = False
        duration = time.monotonic() - start

    return {
        "exit_code": exit_code,
        "classification": classify(exit_code, timed_out),
        "stdout": stdout or "",
        "stderr": stderr or "",
        "duration_s": round(duration, 3),
        "timed_out": timed_out,
        "container_removed": removed,
        "image": image,
        "limits": {
            "timeout_s": timeout,
            "memory_mb": memory_mb,
            "pids_limit": pids_limit,
            "network": "none",
            "filesystem": "read-only",
        },
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Executa código Python não confiável numa sandbox Docker "
                    "efêmera e endurecida (SKILL-HERMES-SEG-001).")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--code", help="código Python como string")
    group.add_argument("--file", help="arquivo .py a executar")
    parser.add_argument("--image", default=DEFAULT_IMAGE,
                        help="imagem Docker (padrão: %s)" % DEFAULT_IMAGE)
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                        help="timeout em segundos (padrão: %d)" % DEFAULT_TIMEOUT)
    parser.add_argument("--memory-mb", type=int, default=DEFAULT_MEMORY_MB,
                        help="teto de RAM em MB (padrão: %d)" % DEFAULT_MEMORY_MB)
    parser.add_argument("--pids", type=int, default=DEFAULT_PIDS,
                        help="teto de processos (padrão: %d)" % DEFAULT_PIDS)
    args = parser.parse_args(argv)

    if args.file:
        with open(args.file, "r", encoding="utf-8") as fh:
            code = fh.read()
    else:
        code = args.code

    try:
        result = run_code(code, image=args.image, timeout=args.timeout,
                          memory_mb=args.memory_mb, pids_limit=args.pids)
    except RuntimeError as exc:
        print(json.dumps({"error": str(exc),
                          "classification": "docker_unavailable"},
                         ensure_ascii=False, indent=2))
        return 3

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
