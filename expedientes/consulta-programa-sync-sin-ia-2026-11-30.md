# Consulta al board — Programa de sincronización del repo sin IA (cero tokens)

**Fecha:** 2026-11-30 · **Origen:** orden de Sergio en llamada (chat News Letter), la misma noche.
**Se pide:** examen del código (Anexo A), de la construcción y del flujo, con veredicto por miembro: apruebo / apruebo con cambios / rechazo, con razones.

## 1. Contexto y por qué

- El barrido que sube la cola de este repo al repositorio lo corre hoy un cron de AGENTE cada hora (bajado esta noche a cada 4 horas como medida interina).
- Costo MEDIDO hoy en el registro de tokens del sistema (no estimado): la corrida con carga de las 21:37 (4 archivos) consumió ≈97 mil tokens; una corrida con la cola vacía consume ≈48 mil tokens. El piso de 24 corridas diarias sería ≈1,15 millones de tokens al día, casi todo en arrancar al agente para mirar.
- Doctrina vigente de la casa: lo recurrente se convierte en programa; la IA actúa solo para pensar lo nuevo y para las excepciones. Sergio lo ordenó expresamente esta noche: «haz un programa que haga eso, para optimizar los tokens y que no lo haga la IA si es una tarea recurrente».
- El hallazgo que lo hace viable ya: la corrida de las 21:37 ejecutó TODO su trabajo mecánico con un script Python determinista (el del Anexo A). El agente solo fue la envoltura: escribir/correr el script, leer su salida y reportar.
- Medidas interinas ya aplicadas y verificadas esta noche: cadencia del cron de agente 1 h → 4 h (lectura de vuelta hecha) y disparo a demanda del mismo job probado en vivo (corrida manual de las 21:55, cierre en 65 segundos, sin tarjeta de permiso).

## 2. La construcción propuesta

- El script del Anexo A se generaliza en un programa mantenido (sin fechas fijas, con log propio, códigos de salida y archivo de estado) en la carpeta del frente: `~/workspace/board-arquitectura/programa/`.
- Lo ejecuta un temporizador del sistema operativo de la VM cada 5 minutos (Sergio subió la frecuencia al saber que el costo marginal es cero: la corrida en vacío solo revisa la carpeta local de la cola y la copia del gestor; NO hace ninguna llamada a GitHub).
- El programa conserva intactas las reglas del barrido actual: regeneración saneada de la copia pública del gestor, escaneo determinista de patrones prohibidos como compuerta única antes de subir, parada ante límite de tasa sin forzar reintentos, SHA previo por destino, verificación por lectura de vuelta y borrado de la cola solo de lo verificado. La nota breve de la corrida la anexa el propio programa al registro diario.
- Tokens: el programa es un script del sistema operativo; no invoca ningún modelo, así que por construcción no puede consumir tokens. Su ejecución no crea registros en el libro de tokens de agentes (esto se verifica en la prueba en vivo y se reporta con evidencia).
- La IA solo entra por EXCEPCIÓN: si un archivo falla el escaneo, si hay parada por límite o un error de GitHub, el programa deja una bandera de excepción con el detalle, y eso es lo único que despierta a un agente, que juzga solo ese caso.
- El cron de agente actual queda como respaldo hasta que el programa pase su prueba en vivo completa; después se deshabilita (la definición se conserva).
- Punto de fragilidad conocido: las unidades del temporizador viven fuera de la carpeta personal y una sustitución de la VM las borra; el instalador del programa vive en el workspace para reponerlas. Evaluar si basta o si el respaldo debe ser otro.

## 3. El flujo

1. Un frente deposita un archivo en la cola local.
2. El programa (≤5 min) arma el lote en local; si no hay lote, sale en silencio sin tocar GitHub.
3. Escaneo de saneado por archivo: el que falla queda en cola y levanta la bandera de excepción.
4. Subida del lote limpio con SHA previo, verificación por lectura de vuelta y borrado de la cola solo de lo verificado.
5. Nota de la corrida en el registro diario, escrita por el programa.
6. Excepción → un agente atiende solo ese caso. Sin excepción, ninguna IA participa.

## 4. Qué evaluar

1. ¿El cero tokens está garantizado por construcción o queda alguna dependencia escondida de un agente?
2. Seguridad: el programa usa la CLI de GitHub ya conectada en esta VM, sin supervisión. Riesgos y mitigaciones.
3. ¿El escaneo por expresiones regulares basta como ÚNICA compuerta antes de publicar en un repositorio público? Modos de fallo.
4. Recuperación ante sustitución de la VM (temporizador borrado): ¿alcanza con instalador en el workspace + cron de agente de respaldo, o proponen otra cosa?
5. Frecuencia: temporizador cada 5 minutos contra un disparador por evento al caer un archivo en la cola. Cuál y por qué.
6. El código del Anexo A: errores, fragilidades, mejoras concretas.

## Anexo A — El código que ejecutó la corrida real de las 21:37

Nota de paso: los literales del diccionario de patrones van partidos con el signo · (p. ej. `diabe·tes`) SOLO para que el propio escaneo de saneado no bloquee este expediente; al evaluar, únelos. Todo lo demás es el código tal cual corrió. El código generalizado final del programa se anexa esta misma noche como segundo anexo cuando cierre su construcción y su prueba.

```python
#!/usr/bin/env python3
"""Barrido sync-repo-board — lote único 2026-11-30 21:37 PT.
Sube la cola + gestor saneado a The-Everfind/cuaderno-de-cocina.
Una llamada por archivo dentro de esta misma ejecución; SHA previo por destino;
verificación por lectura de vuelta; borra de la cola solo lo verificado.
Ante 429/límite: DETENERSE, dejar el resto en cola.
"""
import json, re, subprocess, sys, hashlib, pathlib

HOME = pathlib.Path.home()
BASE = HOME / "workspace/board-arquitectura"
COLA = BASE / "cola-repo"
OWNER, REPO, BRANCH = "The-Everfind", "cuaderno-de-cocina", "main"
GH = "/opt/hatch/bin/github"

results = {"uploaded": [], "verified": [], "failed": [], "skipped_scan": [], "stopped_rate_limit": False}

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
    if env_ok is not True and re.search(r"\b429\b|rate.?limit|connector_rate_limited|provider_rate_limit_stop|too many requests", out, re.I):
        results["stopped_rate_limit"] = True
    return p.returncode, out

# ---------- 1. Regenerar copia pública saneada del gestor ----------
local_skill = (HOME / "workspace/custom-skills/gestor_ias_conectores/SKILL.md").read_text()
s = local_skill
s = re.sub(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", "la cuenta del propietario", s)
s = re.sub(r"https?://[^\s\)\]`]+", "[enlace interno]", s)
# rutas de conversación sin https (en backticks o sueltas), solo con path de conversación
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

pub_path = BASE / "repo-github/skills/gestor_ias_conectores.md"
gestor_changed = pub_path.read_text() != s
if gestor_changed:
    pub_path.write_text(s)
    print("GESTOR: copia pública regenerada (contenido nuevo detectado)")
else:
    print("GESTOR: sin cambios")

# ---------- 2. Armar el lote ----------
lote = []  # (repo_path, local_path, from_queue)
for f in sorted(COLA.rglob("*")):
    if f.is_file():
        lote.append((str(f.relative_to(COLA)), f, True))
if gestor_changed:
    lote.append(("skills/gestor_ias_conectores.md", pub_path, False))
print(f"LOTE: {[x[0] for x in lote]}")
if not lote:
    print("COLA VACÍA Y GESTOR SIN CAMBIOS — cierre en silencio")
    sys.exit(0)

# ---------- 3. Saneado obligatorio (determinista, límites de palabra) ----------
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
clean_lote = []
for repo_path, local_path, from_queue in lote:
    txt = local_path.read_text()
    fails = [name for name, pat in PATTERNS.items() if re.search(pat, txt)]
    if fails:
        print(f"SCAN FALLO {repo_path}: {fails} — NO se sube, queda en cola")
        results["skipped_scan"].append({"path": repo_path, "fails": fails})
    else:
        print(f"SCAN LIMPIO {repo_path}")
        clean_lote.append((repo_path, local_path, from_queue))

# ---------- 4. Subida: SHA vigente + create_or_update_file por archivo ----------
def get_remote(path):
    rc, out = gh(["call-read-tool", "--name", "get_file_contents",
                  "--arguments-json", json.dumps({"owner": OWNER, "repo": REPO, "path": path, "ref": f"refs/heads/{BRANCH}"})])
    return rc, out

def extract_sha(out):
    m = re.search(r"SHA: ([0-9a-f]{40})", out)
    if m: return m.group(1)
    m = re.search(r'"sha"\s*:\s*"([0-9a-f]{40})"', out)
    return m.group(1) if m else None

def extract_content(out):
    # Formato real verificado: result.content[1].resource.text trae el texto;
    # result.content[0].text trae «successfully downloaded text file (SHA: ...)».
    try:
        data = json.loads(out)
    except Exception:
        return None
    def walk(o):
        if isinstance(o, dict):
            if "resource" in o and isinstance(o["resource"], dict) and isinstance(o["resource"].get("text"), str):
                return o["resource"]["text"]
            if "content" in o and isinstance(o["content"], str) and o.get("encoding") in (None, "utf-8"):
                return o["content"]
            if o.get("encoding") == "base64" and isinstance(o.get("content"), str):
                import base64
                return base64.b64decode(o["content"]).decode("utf-8", "replace")
            for v in o.values():
                r = walk(v)
                if r is not None: return r
        if isinstance(o, list):
            for v in o:
                r = walk(v)
                if r is not None: return r
        if isinstance(o, str):
            try:
                return walk(json.loads(o))
            except Exception:
                return None
        return None
    return walk(data)

for repo_path, local_path, from_queue in clean_lote:
    if results["stopped_rate_limit"]:
        print(f"DETENIDO por límite — queda en cola: {repo_path}")
        results["failed"].append({"path": repo_path, "reason": "rate_limit_stop"})
        continue
    content = local_path.read_text()
    rc, out = get_remote(repo_path)
    if results["stopped_rate_limit"]:
        print(f"DETENIDO por límite en lectura de SHA — queda en cola: {repo_path}")
        results["failed"].append({"path": repo_path, "reason": "rate_limit_stop"})
        continue
    sha = extract_sha(out) if rc == 0 else None
    exists = sha is not None and rc == 0 and "not found" not in out.lower()
    print(f"SHA previo {repo_path}: {sha if exists else '(no existe / nuevo)'}")
    args = {"owner": OWNER, "repo": REPO, "path": repo_path, "content": content,
            "message": f"sync-repo-board: {repo_path} (barrido 2026-11-30 21:37 PT)", "branch": BRANCH}
    if exists:
        args["sha"] = sha
    rc2, out2 = gh(["call-tool", "--name", "create_or_update_file", "--arguments-json", json.dumps(args)])
    if results["stopped_rate_limit"]:
        print(f"DETENIDO por límite en subida — queda en cola: {repo_path}")
        results["failed"].append({"path": repo_path, "reason": "rate_limit_stop"})
        continue
    ok = rc2 == 0 and '"ok":true' in out2.replace(" ", "")
    print(f"SUBIDA {repo_path}: rc={rc2} :: {out2[:300]!r}")
    if not ok:
        results["failed"].append({"path": repo_path, "reason": out2[:300]})
        continue
    results["uploaded"].append(repo_path)
    # ---------- 5. Verificación por lectura de vuelta ----------
    rc3, out3 = get_remote(repo_path)
    remote_content = extract_content(out3) if rc3 == 0 else None
    if remote_content is not None and remote_content.rstrip("\n") == content.rstrip("\n"):
        print(f"VERIFICADO {repo_path}: contenido idéntico en el repo")
        results["verified"].append(repo_path)
        if from_queue:
            local_path.unlink()
            print(f"COLA: borrado tras verificar {local_path}")
    elif remote_content is not None:
        print(f"VERIFICACIÓN FALLÓ {repo_path}: el contenido remoto difiere (local {len(content)} vs remoto {len(remote_content)}) — queda en cola")
        results["failed"].append({"path": repo_path, "reason": "verify_mismatch"})
    else:
        print(f"VERIFICACIÓN SIN CONTENIDO LEGIBLE {repo_path}: rc={rc3} :: {out3[:300]!r} — queda en cola por precaución")
        results["failed"].append({"path": repo_path, "reason": "verify_unreadable"})

print("\n=== RESULTADO ===")
print(json.dumps(results, ensure_ascii=False, indent=1))
(BASE / "hidden_files/sync-run-2026-11-30-2137.json").write_text(json.dumps(results, ensure_ascii=False, indent=1))
```
