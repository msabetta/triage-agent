import subprocess

# Verbi kubectl ammessi: solo lettura. Aggiungerne uno di scrittura richiede una modifica esplicita.
# Gli eventi si leggono con "get events", non esiste un verbo "events".
ALLOWED_VERBS = {"get", "describe", "logs"}


def run_kubectl(verb: str, args: list[str]) -> str:
    if verb not in ALLOWED_VERBS:
        raise PermissionError(f"Verbo non consentito: {verb}")
    result = subprocess.run(
        ["kubectl", verb, *args],
        capture_output=True, text=True, timeout=30,
    )
    return result.stdout if result.returncode == 0 else result.stderr
