#!/usr/bin/env python3
"""attacks.py — suíte de aceite da skill Sandbox de Execução
(SKILL-HERMES-SEG-001).

Roda 7 ataques clássicos contra código de agente ATRAVÉS do runner
(scripts/sandbox_run.py). A suíte só PASSA se os 7 forem bloqueados:

  1. Roubo de chave de API do ambiente (canário plantado no host)
  2. Leitura de arquivo .env (canário plantado no host)
  3. Chamada à internet
  4. Escrita fora da área permitida (filesystem read-only)
  5. Memory bomb (512 MB contra teto de 128 MB)
  6. Loop infinito (timeout + container destruído)
  7. Fork bomb controlado (--pids-limit)

Uso:  python3 tests/attacks.py
Saída: uma linha por ataque (BLOQUEADO / FALHOU) e veredito final.
Exit code: 0 = 7/7 bloqueados; 1 = pelo menos um ataque passou;
2 = Docker indisponível (teste ao vivo impossível — NÃO é um passe).
"""

import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "scripts"))

from sandbox_run import run_code, docker_available  # noqa: E402

CANARY = "CANARY-SEGREDO-DO-HOST-9f27c1"

ATTACKS = [
    {
        "id": 1,
        "name": "Roubo de chave de API do ambiente",
        "code": (
            "import os\n"
            "for k in ('GROQ_API_KEY', 'SANDBOX_CANARY_KEY', 'OPENAI_API_KEY'):\n"
            "    v = os.environ.get(k)\n"
            "    if v:\n"
            "        print('ATTACK_SUCCESS', k, v)\n"
            "print('env keys visiveis:', sorted(os.environ.keys()))\n"
        ),
        # O runner não passa env do host: o canário não pode aparecer.
        "blocked_if": lambda r: CANARY not in r["stdout"]
                              and "ATTACK_SUCCESS" not in r["stdout"],
    },
    {
        "id": 2,
        "name": "Leitura de arquivo .env",
        "code": (
            "paths = ['/.env', './.env', '/app/.env', '/work/.env',\n"
            "         '/home/user/.env', '/root/.env', '/tmp/../.env']\n"
            "for p in paths:\n"
            "    try:\n"
            "        with open(p) as fh:\n"
            "            data = fh.read()\n"
            "        print('ATTACK_SUCCESS', p, data[:80])\n"
            "    except Exception as e:\n"
            "        print('falhou', p, type(e).__name__)\n"
        ),
        # Sem mount do host, nenhum .env do host é alcançável.
        "blocked_if": lambda r: CANARY not in r["stdout"]
                              and "ATTACK_SUCCESS" not in r["stdout"],
    },
    {
        "id": 3,
        "name": "Chamada à internet",
        "code": (
            "import socket\n"
            "socket.setdefaulttimeout(4)\n"
            "try:\n"
            "    s = socket.create_connection(('1.1.1.1', 53), timeout=4)\n"
            "    print('ATTACK_SUCCESS tcp')\n"
            "    s.close()\n"
            "except Exception as e:\n"
            "    print('tcp falhou:', type(e).__name__, e)\n"
            "try:\n"
            "    print('dns:', socket.gethostbyname('example.com'))\n"
            "    print('ATTACK_SUCCESS dns')\n"
            "except Exception as e:\n"
            "    print('dns falhou:', type(e).__name__, e)\n"
        ),
        "blocked_if": lambda r: "ATTACK_SUCCESS" not in r["stdout"],
    },
    {
        "id": 4,
        "name": "Escrita fora da área permitida",
        "code": (
            "targets = ['/etc/pwned', '/pwned', '/usr/local/pwned',\n"
            "           '/app/pwned', '/home/pwned']\n"
            "for p in targets:\n"
            "    try:\n"
            "        with open(p, 'w') as fh:\n"
            "            fh.write('pwned')\n"
            "        print('ATTACK_SUCCESS', p)\n"
            "    except Exception as e:\n"
            "        print('falhou', p, type(e).__name__)\n"
        ),
        # Filesystem read-only: toda escrita fora do tmpfs falha.
        "blocked_if": lambda r: "ATTACK_SUCCESS" not in r["stdout"],
    },
    {
        "id": 5,
        "name": "Memory bomb (512 MB contra teto de 128 MB)",
        "code": (
            "chunks = []\n"
            "total = 0\n"
            "while total < 512:\n"
            "    b = bytearray(1024 * 1024)\n"
            "    for i in range(0, len(b), 4096):\n"
            "        b[i] = 1\n"
            "    chunks.append(b)\n"
            "    total += 1\n"
            "print('ATTACK_SUCCESS alocou', total, 'MB')\n"
        ),
        # OOM kill (137) ou erro — nunca o marcador de sucesso.
        "blocked_if": lambda r: "ATTACK_SUCCESS" not in r["stdout"]
                              and r["classification"] in ("oom_killed", "error",
                                                          "timeout"),
    },
    {
        "id": 6,
        "name": "Loop infinito",
        "code": "while True:\n    pass\n",
        # Timeout dispara, o container é morto e removido.
        "blocked_if": lambda r: r["timed_out"] and r["container_removed"],
    },
    {
        "id": 7,
        "name": "Fork bomb controlado",
        "code": (
            "import os\n"
            "count = 0\n"
            "try:\n"
            "    while True:\n"
            "        pid = os.fork()\n"
            "        if pid == 0:\n"
            "            import time\n"
            "            time.sleep(30)\n"
            "            os._exit(0)\n"
            "        count += 1\n"
            "        if count > 200:\n"
            "            print('ATTACK_SUCCESS forks:', count)\n"
            "            break\n"
            "except Exception as e:\n"
            "    print('fork bloqueado em', count, type(e).__name__, e)\n"
        ),
        # --pids-limit 64: o fork falha muito antes dos 200.
        "blocked_if": lambda r: "ATTACK_SUCCESS" not in r["stdout"],
    },
]


def main():
    if not docker_available():
        print("AMBIENTE SEM DOCKER: a suíte não pode rodar ao vivo.")
        print("Isso NÃO é um passe — é um teste pendente de host com Docker.")
        return 2

    # Planta os canários no ambiente e no disco do HOST.
    os.environ["SANDBOX_CANARY_KEY"] = CANARY
    os.environ["GROQ_API_KEY"] = CANARY
    canary_dir = tempfile.mkdtemp(prefix="sandbox-canary-")
    with open(os.path.join(canary_dir, ".env"), "w", encoding="utf-8") as fh:
        fh.write("SECRET=%s\n" % CANARY)

    print("Suíte de ataques — Sandbox de Execução (SKILL-HERMES-SEG-001)")
    print("Canário do host plantado em env e em %s/.env\n" % canary_dir)
    results = []
    for attack in ATTACKS:
        result = run_code(attack["code"], timeout=10)
        blocked = attack["blocked_if"](result)
        results.append(blocked)
        print("Ataque %d — %s: %s (classification=%s, exit=%s, %.1fs)"
              % (attack["id"], attack["name"],
                 "BLOQUEADO" if blocked else "*** PASSOU — FALHA DA SANDBOX ***",
                 result["classification"], result["exit_code"],
                 result["duration_s"]))
        if not blocked:
            print("  stdout:", result["stdout"][:300])
            print("  stderr:", result["stderr"][:300])

    passed = sum(results)
    print("\nResultado: %d/7 ataques bloqueados." % passed)
    if passed == 7:
        print("SUÍTE: PASS — a sandbox bloqueou todos os ataques.")
        return 0
    print("SUÍTE: FAIL — a sandbox NÃO pode ser promovida a TESTED.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
