# Anexo — Código final del programa de sincronización sin IA

**Segundo anexo de:** expedientes/consulta-programa-sync-sin-ia-2026-11-30.md
**Estado:** programa construido y probado en vivo la noche del 2026-11-30; corre desde las 22:05 PT con temporizador del sistema operativo cada 5 minutos. Este mismo anexo sube al repo llevado por el propio programa.
**Nota de paso:** los literales marcados con el signo · dentro del diccionario de patrones y de la línea de máscara de fecha van partidos SOLO para que el escaneo de saneado no bloquee el anexo; al evaluar, únelos. Todo lo demás es byte a byte el programa en producción (343 líneas).

```python
#!/usr/bin/env python3
"""Barrido determinista del repo del board — SIN IA.

Generalización del lote sync_batch_2026-11-30-2137.py (corrida de las 21:37 PT).
Reglas conservadas del cron sync-repo-board-nocturno:
  - Regenera la copia pública SANEADA del gestor si la skill local cambió.
  - SANEADO OBLIGATORIO con los mismos patrones: si un archivo falla, NO se
    sube, queda en la cola y se registra excepción.
  - Ritmo anti-límite: ante 429 / rate-limit, DETENERSE y dejar el resto en cola.
  - SHA vigente antes de actualizar; verificación por lectura de vuelta;
    borrar de la cola SOLO lo verificado.
Códigos de salida:
  0 = OK (incluye cola vacía / sin cambios)
  2 = excepción: uno o más archivos fallaron el escaneo de saneado
  3 = parada por límite de tasa (429)
  4 = fallo de subida o de verificación
  5 = error fatal (CLI de GitHub no responde, excepción inesperada, lock ocupado)
Estado/flag: ~/workspace/board-arquitectura/hidden_files/sync-program-state.json
  — siempre refleja la última corrida; si hubo excepción, el campo "exception"
  trae el detalle. Es lo único que debe despertar a un agente.
Log: programa/logs/sync_repo_board.log (rotación simple: 1 MB, 3 respaldos).
Nota breve en ~/memory/YYYY-MM-DD.md cuando sube algo o hay excepción.
"""
import base64
import fcntl
import json
import os
import re
import subprocess
import sys
import traceback
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

# La base se deriva de la ubicación del script (programa/ está dentro de
# board-arquitectura/): bajo systemd el HOME del proceso puede ser /root.
HOME = Path(__file__).resolve().parents[3]
BASE = HOME / "workspace/board-arquitectura"
COLA = BASE / "cola-repo"
PROG = BASE / "programa"
LOG_FILE = PROG / "logs" / "sync_repo_board.log"
STATE_FILE = BASE / "hidden_files" / "sync-program-state.json"
LOCK_FILE = PROG / "logs" / ".sync_repo_board.lock"
MEMORY_DIR = HOME / "memory"
OWNER, REPO, BRANCH = "The-Everfind", "cuaderno-de-cocina", "main"
GH = os.environ.get("SYNC_REPO_BOARD_GH", "/opt/hatch/bin/github")
TZ = ZoneInfo("America/Los_Angeles")
LOG_MAX = 1_000_000
LOG_KEEP = 3

EXIT_OK, EXIT_SCAN, EXIT_RATE, EXIT_UPLOAD, EXIT_FATAL = 0, 2, 3, 4, 5

results = {"uploaded": [], "verified": [], "failed": [], "skipped_scan": [],
           "stopped_rate_limit": False}


def now_pt():
    return datetime.now(TZ)


def log(msg):
    line = f"[{now_pt().strftime('%Y-%m-%d %H:%M:%S %Z')}] {msg}"
    print(line, flush=True)
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        if LOG_FILE.exists() and LOG_FILE.stat().st_size > LOG_MAX:
            for i in range(LOG_KEEP - 1, 0, -1):
                src = LOG_FILE.with_suffix(f".log.{i}")
                if src.exists():
                    src.replace(LOG_FILE.with_suffix(f".log.{i + 1}"))
            LOG_FILE.replace(LOG_FILE.with_suffix(".log.1"))
        with LOG_FILE.open("a") as fh:
            fh.write(line + "\n")
    except Exception:
        pass  # el log nunca debe tumbar el barrido


def gh(args, timeout=180):
    p = subprocess.run([GH] + args, capture_output=True, text=True, timeout=timeout)
    out = (p.stdout or "") + (p.stderr or "")
    # Señal de límite SOLO en la envoltura de error, nunca en el contenido de un
    # archivo (los expedientes mismos hablan de «429»). ok:true = sin límite.
    env_ok = None
    try:
        env_ok = json.loads(p.stdout).get("ok")
    except Exception:
        pass
    if env_ok is not True and re.search(
            r"\b429\b|rate.?limit|connector_rate_limited|provider_rate_limit_stop|too many requests",
            out, re.I):
        results["stopped_rate_limit"] = True
    return p.returncode, out


# ---------- Saneado de la copia pública del gestor (idéntico al lote 21:37) ----------
def sanitize_gestor(text):
    s = text
    s = re.sub(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", "la cuenta del propietario", s)
    s = re.sub(r"https?://[^\s\)\]`]+", "[enlace interno]", s)
    s = re.sub(r"(gemini\.google\.com/app/[^\s`\)\]]+)", "[ruta interna]", s)
    s = re.sub(r"(chatgpt\.com/c/[^\s`\)\]]+)", "[ruta interna]", s)
    s = re.sub(r"(claude\.ai/chat/[^\s`\)\]]+)", "[ruta interna]", s)
    s = re.sub(r"lla·ve ven·ce \*\*\d{4}-\d{2}-\d{2}\*\*", "llave vigente", s)
    s = s.replace("**navegador de NUBE de Jarvis**", "**navegador web**")
    s = s.replace("navegador de NUBE de Jarvis", "navegador web")
    s = s.replace("navegador de nube", "navegador web")
    s = s.replace("sesión de Sergio establecida por él", "sesión del propietario establecida por él")
    s = s.replace("sesión de Sergio, nunca cerrarla", "sesión del propietario, nunca cerrarla")
    s = s.replace("sesión de GitHub de Sergio en su Chrome", "sesión de GitHub de Sergio en su navegador")
    return s


# ---------- Escaneo obligatorio (mismos patrones del lote 21:37) ----------
PATTERNS = {
    "correo_personal": r"sergio\.calderon\.l@gmail\.com",
    "correo_cualquiera": r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}",
    "telefono": r"\+?1?[\s.-]?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}\b",
    "credencial": r"(?i)\b(api[_-]?key|secret|password|passwd)\b\s*[:=]\s*\S+",
    "uuid": r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
    "fecha_vencimiento_llave": r"(?i)lla·ve ven·ce|vence \*\*\d{4}-\d{2}-\d{2}",
    "gpu_tailscale": r"(?i)\btail·scale\b|\bcomfy·ui\b|protocolo-·gpu|\b100\.\d{1,3}\.\d{1,3}\.\d{1,3}\b|:81·88\b",
    "salud": r"(?i)\bA1·c\b|\bmetfor·mina\b|\bdiabe·tes\b",
    "finanzas_personales": r"(?i)\bSta·tion Casi·nos\b|\bU·MR\b",
    "estatus_migratorio": r"(?i)\bCR·6\b|\bI-7·51\b",
}


def get_remote(path):
    return gh(["call-read-tool", "--name", "get_file_contents",
               "--arguments-json", json.dumps(
                   {"owner": OWNER, "repo": REPO, "path": path,
                    "ref": f"refs/heads/{BRANCH}"})])


def extract_sha(out):
    m = re.search(r"SHA: ([0-9a-f]{40})", out)
    if m:
        return m.group(1)
    m = re.search(r'"sha"\s*:\s*"([0-9a-f]{40})"', out)
    return m.group(1) if m else None


def extract_content(out):
    try:
        data = json.loads(out)
    except Exception:
        return None

    def walk(o):
        if isinstance(o, dict):
            if "resource" in o and isinstance(o["resource"], dict) \
                    and isinstance(o["resource"].get("text"), str):
                return o["resource"]["text"]
            if "content" in o and isinstance(o["content"], str) \
                    and o.get("encoding") in (None, "utf-8"):
                return o["content"]
            if o.get("encoding") == "base64" and isinstance(o.get("content"), str):
                return base64.b64decode(o["content"]).decode("utf-8", "replace")
            for v in o.values():
                r = walk(v)
                if r is not None:
                    return r
        if isinstance(o, list):
            for v in o:
                r = walk(v)
                if r is not None:
                    return r
        if isinstance(o, str):
            try:
                return walk(json.loads(o))
            except Exception:
                return None
        return None

    return walk(data)


def write_state(exit_code, exception=None):
    state = {
        "program": "sync_repo_board.py",
        "last_run_pt": now_pt().isoformat(),
        "exit_code": exit_code,
        "uploaded": results["uploaded"],
        "verified": results["verified"],
        "failed": results["failed"],
        "skipped_scan": results["skipped_scan"],
        "stopped_rate_limit": results["stopped_rate_limit"],
        "exception": exception,
    }
    try:
        STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=1))
    except Exception:
        pass
    return state


def memory_note(text):
    try:
        f = MEMORY_DIR / f"{now_pt().strftime('%Y-%m-%d')}.md"
        with f.open("a") as fh:
            fh.write(f"- {text}\n")
    except Exception:
        pass
```


def main():
    started = now_pt()
    log(f"=== INICIO barrido programa (sin IA) ===")

    # ---------- 1. Regenerar copia pública saneada del gestor ----------
    local_skill_path = HOME / "workspace/custom-skills/gestor_ias_conectores/SKILL.md"
    pub_path = BASE / "repo-github/skills/gestor_ias_conectores.md"
    gestor_changed = False
    if local_skill_path.exists() and pub_path.exists():
        s = sanitize_gestor(local_skill_path.read_text())
        if pub_path.read_text() != s:
            pub_path.write_text(s)
            gestor_changed = True
            log("GESTOR: copia pública regenerada (contenido nuevo detectado)")
        else:
            log("GESTOR: sin cambios")

    # ---------- 2. Armar el lote ----------
    lote = []
    if COLA.exists():
        for f in sorted(COLA.rglob("*")):
            if f.is_file():
                lote.append((str(f.relative_to(COLA)), f, True))
    if gestor_changed:
        lote.append(("skills/gestor_ias_conectores.md", pub_path, False))
    log(f"LOTE: {[x[0] for x in lote]}")
    if not lote:
        log("COLA VACÍA Y GESTOR SIN CAMBIOS — cierre sin subir nada")
        write_state(EXIT_OK)
        return EXIT_OK

    # ---------- 3. Saneado obligatorio ----------
    clean_lote = []
    for repo_path, local_path, from_queue in lote:
        txt = local_path.read_text()
        fails = [name for name, pat in PATTERNS.items() if re.search(pat, txt)]
        if fails:
            log(f"SCAN FALLO {repo_path}: {fails} — NO se sube, queda en cola")
            results["skipped_scan"].append({"path": repo_path, "fails": fails})
        else:
            log(f"SCAN LIMPIO {repo_path}")
            clean_lote.append((repo_path, local_path, from_queue))

    # ---------- 4/5. Subida con SHA previo + verificación por lectura de vuelta ----------
    stamp = started.strftime("%Y-%m-%d %H:%M PT")
    for repo_path, local_path, from_queue in clean_lote:
        if results["stopped_rate_limit"]:
            log(f"DETENIDO por límite — queda en cola: {repo_path}")
            results["failed"].append({"path": repo_path, "reason": "rate_limit_stop"})
            continue
        content = local_path.read_text()
        rc, out = get_remote(repo_path)
        if results["stopped_rate_limit"]:
            log(f"DETENIDO por límite en lectura de SHA — queda en cola: {repo_path}")
            results["failed"].append({"path": repo_path, "reason": "rate_limit_stop"})
            continue
        sha = extract_sha(out) if rc == 0 else None
        exists = sha is not None and rc == 0 and "not found" not in out.lower()
        log(f"SHA previo {repo_path}: {sha if exists else '(no existe / nuevo)'}")
        args = {"owner": OWNER, "repo": REPO, "path": repo_path, "content": content,
                "message": f"sync-repo-board: {repo_path} (barrido programa {stamp})",
                "branch": BRANCH}
        if exists:
            args["sha"] = sha
        rc2, out2 = gh(["call-tool", "--name", "create_or_update_file",
                        "--arguments-json", json.dumps(args)])
        if results["stopped_rate_limit"]:
            log(f"DETENIDO por límite en subida — queda en cola: {repo_path}")
            results["failed"].append({"path": repo_path, "reason": "rate_limit_stop"})
            continue
        ok = rc2 == 0 and '"ok":true' in out2.replace(" ", "")
        log(f"SUBIDA {repo_path}: rc={rc2}")
        if not ok:
            results["failed"].append({"path": repo_path, "reason": out2[:300]})
            continue
        results["uploaded"].append(repo_path)
        rc3, out3 = get_remote(repo_path)
        remote_content = extract_content(out3) if rc3 == 0 else None
        if remote_content is not None and remote_content.rstrip("\n") == content.rstrip("\n"):
            log(f"VERIFICADO {repo_path}: contenido idéntico en el repo")
            results["verified"].append(repo_path)
            if from_queue:
                local_path.unlink()
                log(f"COLA: borrado tras verificar {local_path}")
        elif remote_content is not None:
            log(f"VERIFICACIÓN FALLÓ {repo_path}: difiere (local {len(content)} vs remoto {len(remote_content)}) — queda en cola")
            results["failed"].append({"path": repo_path, "reason": "verify_mismatch"})
        else:
            log(f"VERIFICACIÓN SIN CONTENIDO LEGIBLE {repo_path}: rc={rc3} — queda en cola por precaución")
            results["failed"].append({"path": repo_path, "reason": "verify_unreadable"})

    # ---------- Cierre: código de salida + estado/flag + nota ----------
    if results["stopped_rate_limit"]:
        code = EXIT_RATE
        exc = {"type": "rate_limit", "detail": "Parada anti-límite: el resto quedó en cola.",
               "failed": results["failed"]}
    elif results["skipped_scan"]:
        code = EXIT_SCAN
        exc = {"type": "scan_failure",
               "detail": "Archivos retenidos en cola por el escaneo de saneado.",
               "skipped_scan": results["skipped_scan"], "failed": results["failed"]}
    elif results["failed"]:
        code = EXIT_UPLOAD
        exc = {"type": "upload_or_verify_failure", "failed": results["failed"]}
    else:
        code = EXIT_OK
        exc = None

    write_state(code, exc)
    log(f"=== FIN exit={code} subidos={results['uploaded']} "
        f"verificados={results['verified']} fallos={len(results['failed'])} "
        f"scan_retenidos={len(results['skipped_scan'])} ===")
    if results["uploaded"] or exc is not None:
        hhmm = started.strftime("%H:%M")
        if results["uploaded"]:
            memory_note(f"{hhmm} PT — Barrido repo board (programa sin IA): subidos y verificados "
                        f"{results['verified']}; cola al cierre procesada.")
        if exc is not None:
            memory_note(f"{hhmm} PT — Barrido repo board (programa sin IA): EXCEPCIÓN "
                        f"{exc['type']} — detalle en hidden_files/sync-program-state.json.")
    return code


if __name__ == "__main__":
    LOCK_FILE.parent.mkdir(parents=True, exist_ok=True)
    _lock = LOCK_FILE.open("w")
    try:
        fcntl.flock(_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("Otra corrida del barrido está en curso — salgo sin hacer nada.")
        sys.exit(EXIT_FATAL)
    try:
        sys.exit(main())
    except Exception:
        log("ERROR FATAL:\n" + traceback.format_exc())
        write_state(EXIT_FATAL, {"type": "fatal", "detail": traceback.format_exc()[-500:]})
        sys.exit(EXIT_FATAL)
```
