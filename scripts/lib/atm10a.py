"""Przygotuj jeden zestaw zmian z packwiz i prześlij go do Crafty przez SSH."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tarfile
import urllib.request

try:
    import tomllib
except ImportError:
    try:
        import tomli as tomllib
    except ImportError:
        try:
            from pip._vendor import tomli as tomllib  # Python 3.9 z narzędzi Xcode
        except ImportError:
            sys.exit("Użyj Python 3.11+ lub zainstaluj tomli w środowisku Python 3.9+.")

from atm10a_pair import validate

ROOT = Path(__file__).resolve().parents[2]
PACK = ROOT / "neoforge/atm10a"
PRISM = Path.home() / "Library/Application Support/PrismLauncher/instances/ATM10AERO-0.7.1/minecraft/mods"
# Ostatni wspólny zestaw sprzed wprowadzenia skryptu. Późniejsze wersje zapisuje QNAP.
INITIAL = "cd2ab0ca0a01b95738ed11e18ead5bb14b772ff5"
# W imporcie z CurseForge mają side=both, ale nie występują w pakiecie serwerowym.
EXCLUDED = {
    394468,  # Sodium
    447673,  # Sodium Extra
    455508,  # Iris Shaders
    574123,  # Dark Mode Everywhere
    511770,  # Drippy Loading Screen
    433760,  # Not Enough Animations
    583228,  # Simple Backups
}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"))


def require_published():
    head = git("rev-parse", "HEAD").decode().strip()
    if git("status", "--porcelain", "--", "neoforge/atm10a", "scripts"):
        raise ValueError("Niezatwierdzone zmiany paczki lub skryptów. Sprawdź git status.")
    if git("remote", "get-url", "origin").decode().strip().removesuffix(".git") not in (
        "https://github.com/Nakorek/minecraft-modpacks", "git@github.com:Nakorek/minecraft-modpacks"
    ):
        raise ValueError("Origin nie wskazuje na repozytorium paczki Prism.")
    if git("ls-remote", "--exit-code", "origin", "refs/heads/main").decode().split()[0] != head:
        raise ValueError("HEAD różni się od main na GitHubie. Najpierw zsynchronizuj repozytorium.")
    return head


def tracked_files(commit):
    archive = git("archive", "--format=tar", commit + ":neoforge/atm10a")
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        return {f.name: tar.extractfile(f).read() for f in tar if f.isfile()}


def local_file(name):
    path = PACK / name
    if not path.is_file() or path.resolve() != path:
        raise ValueError(f"Brak pliku paczki lub nieprawidłowa ścieżka {name}")
    return path.read_bytes()


def manifest(read):
    """Przetwarzamy wyłącznie mody i własne skrypty serwerowe z indeksu."""
    pack = tomllib.loads(read("pack.toml").decode())
    if (pack["name"], pack["version"], pack["versions"]["minecraft"],
            pack["versions"]["neoforge"]) != ("ATM10AERO", "0.7.1", "1.21.1", "21.1.250"):
        raise ValueError("Zmiana paczki lub loadera wymaga sprawdzenia oficjalnego pakietu serwera.")
    index = read("index.toml")
    if (pack["index"]["file"] != "index.toml" or pack["index"]["hash-format"] != "sha256"
            or hashlib.sha256(index).hexdigest() != pack["index"]["hash"]):
        raise ValueError("Niezgodny index.toml. Wykonaj packwiz refresh.")
    listing = tomllib.loads(index.decode())
    files, sources = {}, {}
    for entry in listing["files"]:
        path = entry["file"]
        if not path.startswith(("mods/", "kubejs/server_scripts/")):
            continue
        if ".." in Path(path).parts:
            raise ValueError(f"Nieprawidłowa ścieżka w indeksie {path}")
        data = read(path)
        if (entry.get("hash-format", listing["hash-format"]) != "sha256"
                or hashlib.sha256(data).hexdigest() != entry["hash"]):
            raise ValueError(f"Niezgodny indeks dla {path}. Wykonaj packwiz refresh.")
        if entry.get("metafile"):
            if not path.startswith("mods/") or not path.endswith(".pw.toml"):
                raise ValueError(f"Nieobsługiwane metadane {path}")
            mod = tomllib.loads(data.decode())
            project = mod.get("update", {}).get("curseforge", {}).get("project-id")
            if mod["side"] == "client" or project in EXCLUDED:
                continue
            if mod["side"] not in ("both", "server"):
                raise ValueError(f"Nieznana strona instalacji {path}")
            path = "mods/" + mod["filename"]
            dl = mod["download"]
            digest = [dl["hash-format"], dl["hash"]]
            source = dl.get("url")
        else:
            digest = ["sha256", entry["hash"]]
            source = data
        if path in files:
            raise ValueError(f"Powtórzony cel {path}")
        files[path], sources[path] = digest, source
    validate(files)
    return files, sources


def payload(name, source, digest, mods_dir):
    if isinstance(source, bytes):
        data = source
    else:
        jar = mods_dir / Path(name).name
        if jar.is_file() and not jar.is_symlink():
            data = jar.read_bytes()
            if hashlib.new(digest[0], data).hexdigest() == digest[1]:
                return data
        if not source or not source.startswith("https://"):
            raise ValueError(f"Brak zgodnego {jar}. Odśwież paczkę w Prism lub użyj --mods-dir.")
        print(f"Pobieram {name}", file=sys.stderr)
        with urllib.request.urlopen(source, timeout=60) as response:
            data = response.read()
    if hashlib.new(digest[0], data).hexdigest() != digest[1]:
        raise ValueError(f"Niezgodna suma źródła {name}")
    return data


def deploy(apply, mods_dir):
    revision = require_published() if apply else None
    files, sources = manifest(tracked_files(revision).__getitem__ if apply else local_file)
    program = Path(__file__).with_name("atm10a_pair.py").read_bytes()
    # Kod i pliki płyną jednym połączeniem. Kontener działa jako użytkownik crafty.
    loader = f"import sys;exec(compile(sys.stdin.buffer.read({len(program)}),'atm10a_pair.py','exec'))"
    remote = shlex.join([os.environ["QNAP_DOCKER_BIN"], "exec", "-i", "--user", "crafty",
                         os.environ["QNAP_DOCKER_CONTAINER"], "python3", "-B", "-u", "-c", loader])
    cmd = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10",
           "-o", "StrictHostKeyChecking=yes", os.environ["QNAP_SSH_HOST"], remote]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        with proc.stdin as stream:
            stream.write(program)
            stream.write(json.dumps({"apply": apply, "files": files}).encode() + b"\n")
            stream.flush()
            # Zdalna strona zgłasza tylko potrzebne pliki, w tym mody o zmienionej nazwie.
            for line in proc.stdout:
                request = json.loads(line)
                if request == "initial":
                    original, _ = manifest(tracked_files(INITIAL).__getitem__)
                    stream.write(json.dumps(original).encode() + b"\n")
                elif request in files:
                    data = payload(request, sources[request], files[request], mods_dir)
                    if apply:
                        stream.write(str(len(data)).encode() + b"\n")
                        stream.write(data)
                else:
                    raise ValueError(f"Nieznane żądanie {request}")
                stream.flush()
        if proc.wait():
            raise ValueError("Operacja przerwana. Sprawdź komunikaty powyżej.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(prog="scripts/update-atm10a.sh", allow_abbrev=False,
                                  description="Roshar i QuestionMark zawsze razem. Domyślnie tylko kontrola.")
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="sprawdź plan i pliki bez zapisu")
    mode.add_argument("--apply", action="store_true", help="wdróż opublikowaną paczkę na obu zatrzymanych serwerach")
    cli.add_argument("--mods-dir", type=Path, default=PRISM, help="źródło JAR-ów (domyślnie Prism ATM10AERO-0.7.1)")
    args = cli.parse_args()
    try:
        deploy(args.apply, args.mods_dir)
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"Błąd ATM10A — {error}")
