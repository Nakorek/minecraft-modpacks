"""Część uruchamiana przez SSH w kontenerze Crafty. Bez trybu dla pojedynczej instancji."""
from contextlib import ExitStack
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import sqlite3
import sys

BASE = Path("/crafty/servers")
SERVERS = {
    "Roshar": ("ffe9fc17-84bf-4077-941b-00d485b44682", 25570),
    "QuestionMark": ("fc17ba3e-b41b-4fd3-b012-52749bd58833", 25568),
}
SCRIPTS = "kubejs/server_scripts/modpack/"


def log(message):
    print(message, file=sys.stderr, flush=True)


def validate(files):
    if not any(key.startswith("mods/") for key in files):
        raise ValueError("Pusta lista modów")
    for key, (algo, digest) in files.items():
        name = Path(key).name
        if not (key == "mods/" + name and name.endswith(".jar") or
                key == SCRIPTS + name and name.endswith(".js")):
            raise ValueError(f"Niedozwolony cel {key}")
        if name.startswith(".") or "\\" in name or any(ord(c) < 32 for c in name):
            raise ValueError(f"Niedozwolona nazwa {key}")
        if (algo not in ("sha1", "sha256", "sha512") or
                len(digest) != 2 * hashlib.new(algo).digest_size or
                any(c not in "0123456789abcdef" for c in digest)):
            raise ValueError(f"Nieprawidłowa suma {key}")


def check_file(path, digest):
    if not path.is_file() or path.is_symlink():
        raise ValueError(f"Brak zwykłego pliku {path}")
    checksum = hashlib.new(digest[0])
    with path.open("rb") as src:
        for chunk in iter(lambda: src.read(1024 * 1024), b""):
            checksum.update(chunk)
    if checksum.hexdigest() != digest[1]:
        raise ValueError(f"Niezgodna suma pliku {path}")


def check_tree(root, files):
    for directory in (root, root / "mods", root / SCRIPTS):
        if not directory.is_dir() or directory.resolve() != directory:
            raise ValueError(f"Nieprawidłowy katalog {directory}")
    jars = {str(f.relative_to(root)) for f in (root / "mods").iterdir()
            if f.suffix.lower() == ".jar"}
    extra = jars - files.keys()
    if extra:
        raise ValueError(f"Mod spoza ostatniego wdrożenia w {root}: {sorted(extra)}")
    for key in files:
        check_file(root / key, files[key])


def targets():
    roots = {}
    db = sqlite3.connect("file:/crafty/app/config/db/crafty.sqlite?mode=ro", uri=True)
    try:
        for name, (uid, port) in SERVERS.items():
            root = BASE / uid
            row = db.execute("SELECT server_name, path, server_port, execution_command FROM servers "
                             "WHERE server_id=?", (uid,)).fetchone()
            if not row or row[:3] != (name, str(root), port) or "neoforge/21.1.250/unix_args.txt" not in row[3]:
                raise ValueError(f"Niezgodna konfiguracja Crafty dla {name}")
            props = (root / "server.properties").read_text().splitlines()
            if f"server-port={port}" not in props or "level-name=world" not in props:
                raise ValueError(f"Sprawdź port i świat {name}")
            roots[name] = root
    finally:
        db.close()
    return roots


def require_stopped(roots):
    for proc in Path("/proc").glob("[0-9]*/comm"):
        try:
            if proc.read_text().strip() == "java":
                cwd = (proc.parent / "cwd").readlink()
                for name, root in roots.items():
                    if cwd == root:
                        raise ValueError(f"Serwer {name} działa. Zatrzymaj oba w Crafty.")
        except (FileNotFoundError, ProcessLookupError):
            continue
    for name in roots:
        with socket.socket() as sock:
            try:
                sock.bind(("0.0.0.0", SERVERS[name][1]))
            except OSError as ex:
                raise ValueError(f"Port {name} jest zajęty. Zatrzymaj oba serwery.") from ex


def lock_worlds(stack, roots):
    require_stopped(roots)
    for name, root in roots.items():
        path = root / "world/session.lock"
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Brak pliku blokady świata {name}")
        lock = stack.enter_context(path.open("r+b"))
        # FileChannel.tryLock() z Javy i blokada POSIX obejmują ten sam zakres.
        fcntl.lockf(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)


def request(key):
    print(json.dumps(key), flush=True)


def receive(key, path):
    request(key)
    size = int(sys.stdin.buffer.readline())
    if size < 0 or size > 1024**3:
        raise ValueError(f"Nieprawidłowy rozmiar {key}")
    with path.open("xb") as dst:
        while size:
            block = sys.stdin.buffer.read(min(size, 1024 * 1024))
            if not block:
                raise ValueError(f"Przerwany transfer {key}")
            dst.write(block)
            size -= len(block)


def deploy(roots, state, old, new, apply, fetch=receive):
    if set(roots) != set(SERVERS) or len(set(roots.values())) != 2:
        raise ValueError("Wymagane są dwa różne katalogi Roshar i QuestionMark.")
    validate(old)
    validate(new)
    changes = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    scripts = sum(k.startswith(SCRIPTS) for k in new)
    for name, root in roots.items():
        check_tree(root, old)
        for key in new.keys() - old.keys():
            if os.path.lexists(root / key):
                raise ValueError(f"Kolizja z własnym plikiem {name} {key}")
        log(f"{name} — zgodny z ostatnim wdrożeniem.")
    log(f"Wspólny zestaw — mody {len(new) - scripts}, skrypty KubeJS {scripts}.")
    if not changes:
        log("Brak zmian na obu serwerach.")
        return
    for key in changes:
        log(("+ " if key not in old else "- " if key not in new else "~ ") + key)
    if not apply:
        for key in changes:
            if key in new:
                request(key)
        log("Tryb kontroli. Nic nie zapisano na serwerach.")
        return

    with ExitStack() as stack:
        lock_worlds(stack, roots)
        state.mkdir(mode=0o700, exist_ok=True)
        run = state / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        run.mkdir()
        (run / "previous.json").write_text(json.dumps(old, sort_keys=True))
        (run / "next.json").write_text(json.dumps(new, sort_keys=True))
        # Najpierw przygotuj i sprawdź oba zestawy poza katalogami instancji.
        for key in changes:
            for name, root in roots.items():
                if key in old:
                    backup = run / "old" / name / key
                    backup.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(root / key, backup)
                    check_file(backup, old[key])
                if key in new:
                    dst = run / "new" / name / key
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    if name == "Roshar":
                        fetch(key, dst)
                    else:
                        shutil.copy2(run / "new" / "Roshar" / key, dst)
                    check_file(dst, new[key])
        for name, root in roots.items():
            for key in changes:
                if key in old:
                    check_file(root / key, old[key])
                elif os.path.lexists(root / key):
                    raise ValueError(f"W trakcie przygotowania pojawił się plik {name} {key}")
        require_stopped(roots)
        pending = state / "pending"
        pending.write_text(run.name)
        touched = []
        try:
            for name, root in roots.items():
                for key in changes:
                    dest = root / key
                    if key in new:
                        os.replace(run / "new" / name / key, dest)
                    else:
                        dest.unlink()
                    touched.append((name, key))
            for root in roots.values():
                check_tree(root, new)
            require_stopped(roots)
            os.replace(run / "next.json", state / "current.json")
        except BaseException:
            for name, key in reversed(touched):
                dest = roots[name] / key
                if key in old:
                    os.replace(run / "old" / name / key, dest)
                else:
                    dest.unlink()
            for root in roots.values():
                check_tree(root, old)
            pending.unlink()
            log("Przywrócono poprzednie pliki obu serwerów.")
            raise
        pending.unlink()
        log(f"Oba serwery zaktualizowane i sprawdzone. Poprzednie pliki w {run}.")


def main():
    job = json.loads(sys.stdin.buffer.readline())
    state = BASE / ".atm10a-pair"
    if state.resolve() != state:
        raise ValueError("Nieprawidłowy katalog historii")
    fd = os.open(BASE, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if (state / "pending").exists():
            raise ValueError(f"Przerwane wdrożenie. Sprawdź {state}/pending przed uruchomieniem serwerów.")
        if (state / "current.json").exists():
            old = json.loads((state / "current.json").read_text())
        else:
            request("initial")
            old = json.loads(sys.stdin.buffer.readline())
        deploy(targets(), state, old, job["files"], job["apply"])
    finally:
        os.close(fd)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, sqlite3.Error) as error:
        sys.exit(f"Błąd na QNAP — {error}")
