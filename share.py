"""카드 이미지를 인스타그램이 가져가는 동안만 공개 주소로 연다 (Cloudflare 임시 터널).

폴더를 여는 것이 아니라, 메모리에 올린 이미지만 추측할 수 없는 주소로 내준다.
그 밖의 주소는 모두 404다. with 블록이 끝나면 터널과 서버를 닫는다.
"""
import contextlib, http.server, os, pathlib, re, secrets, shutil, subprocess, threading, time, urllib.request

READY_SECONDS = 60


class ShareError(Exception):
    """공개 주소를 열지 못함."""


def find_cloudflared():
    found = shutil.which("cloudflared")
    if found: return found
    for root in filter(None, map(os.environ.get, ("ProgramFiles(x86)", "ProgramFiles"))):
        p = pathlib.Path(root) / "cloudflared" / "cloudflared.exe"
        if p.exists(): return str(p)
    return None


@contextlib.contextmanager
def local_server(images):
    """images [(이름, 내용)] → (포트, 경로 목록). 이 PC 안에서만 열린다."""
    key = secrets.token_urlsafe(24)
    paths = [f"/{key}/{i}.jpg" for i in range(1, len(images) + 1)]
    table = {p: b for p, (_, b) in zip(paths, images)}

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def reply(self, body):
            b = table.get(self.path)
            self.send_response(200 if b else 404)
            self.send_header("Content-Type", "image/jpeg" if b else "text/plain")
            self.send_header("Content-Length", str(len(b or b""))); self.send_header("Cache-Control", "no-store")
            self.end_headers()
            if body and b: self.wfile.write(b)
        def do_GET(self): self.reply(True)
        def do_HEAD(self): self.reply(False)

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try: yield srv.server_port, paths
    finally: srv.shutdown(); srv.server_close()


@contextlib.contextmanager
def share(images):
    """공개 https 주소 목록을 내준다. 실제로 열리는 것을 확인한 뒤에 넘긴다."""
    exe = find_cloudflared()
    if not exe: raise ShareError("cloudflared가 설치돼 있지 않습니다.")
    with local_server(images) as (port, paths):
        proc = subprocess.Popen([exe, "tunnel", "--no-autoupdate", "--url", f"http://127.0.0.1:{port}"],
                                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
                                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        host, connected = [], threading.Event()

        def read():
            for line in proc.stderr:
                m = re.search(r"https://[a-z0-9]+(?:-[a-z0-9]+)+\.trycloudflare\.com", line)
                if m and not host: host.append(m.group())
                if "Registered tunnel connection" in line: connected.set()
        threading.Thread(target=read, daemon=True).start()
        try:
            end = time.monotonic() + READY_SECONDS
            while not (host and connected.is_set()):
                if proc.poll() is not None: raise ShareError("cloudflared가 바로 꺼졌습니다.")
                if time.monotonic() > end: raise ShareError("공개 주소를 받지 못했습니다.")
                time.sleep(.3)
            urls, last = [host[0] + p for p in paths], ""
            time.sleep(5)  # 새 주소가 퍼지기 전에 찾으면 '없음'이 한동안 기억된다
            while time.monotonic() < end + 30:
                try:
                    with urllib.request.urlopen(urls[0], timeout=15) as r:
                        if r.read() == images[0][1]: break
                except (OSError, ValueError) as err: last = str(err)
                time.sleep(3)
            else: raise ShareError(f"공개 주소가 열리지 않습니다. {last}")
            yield urls
        finally:
            proc.terminate()
            try: proc.wait(10)
            except subprocess.TimeoutExpired: proc.kill()
