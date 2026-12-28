"""publish.py를 로컬 가짜 서버로 시험한다. 인터넷에는 연결하지 않는다."""
import contextlib, http.server, subprocess, importlib.util, io, json, pathlib, sys, tempfile, threading, unittest, urllib.parse
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(ROOT)); sys.dont_write_bytecode = True
import share, urllib.request, urllib.error
spec = importlib.util.spec_from_file_location("publish", ROOT / "publish.py")
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
TOKEN = "SECRET-TOKEN-123"
S = {}


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def send(self, code, obj, loc=None):
        b = obj if isinstance(obj, bytes) else json.dumps(obj).encode()
        self.send_response(code)
        if loc: self.send_header("Location", loc)
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def handle_any(self):
        u = urllib.parse.urlsplit(self.path); n = int(self.headers.get("Content-Length") or 0)
        q = dict(urllib.parse.parse_qsl(u.query)); q.update(urllib.parse.parse_qsl(self.rfile.read(n).decode()))
        path = urllib.parse.unquote(u.path); auth = self.headers.get("Authorization")
        S["calls"].append((self.command, path, q, auth))
        if path.startswith("/img/"):
            f = P.OUT / path[5:]
            return self.send(200, S.get("img") or f.read_bytes()) if f.exists() else self.send(404, {})
        if path == "/elsewhere": return self.send(200, {})
        if S.get("redirect"): return self.send(302, {}, "/elsewhere")
        if auth != "Bearer " + TOKEN: return self.send(401, {"error": {"message": "bad " + str(auth), "code": 190}})
        if path == "/v/me/assigned_instagram_accounts":
            return self.send(200, {"data": S.get("accounts", [{"id": "5", "username": "other"}, {"id": "77", "username": "haru.story.log"}])})
        if path.endswith("/content_publishing_limit"):
            return self.send(200, {"data": [{"quota_usage": S.get("used", 1), "config": {"quota_total": 50}}]})
        if path == "/v/77/media":
            S["n"] += 1; return self.send(200, {"id": "CAR" if q.get("media_type") else f"i{S['n']}"})
        if path == "/v/CAR": return self.send(200, {"status_code": S["status"].pop(0) if len(S["status"]) > 1 else S["status"][0]})
        if path == "/v/77/media_publish":
            if S.get("pubfail"): return self.send(500, {"error": {"message": "oops " + TOKEN, "code": 2}})
            return self.send(200, {"id": "M1"})
        self.send(404, {"error": {"message": "no " + path, "code": 1}})
    do_GET = do_POST = handle_any


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); BASE = f"http://127.0.0.1:{srv.server_port}"
threading.Thread(target=srv.serve_forever, daemon=True).start()
REAL = P.WEB


class Local:
    """https 이미지 주소만 가짜 서버로 돌린다. 여는 동작은 진짜 그대로."""
    def open(self, r, timeout=None):
        if isinstance(r, str): r = r.replace("https://img.test", BASE + "/img")
        return REAL.open(r, timeout=timeout)


P.WEB = Local(); P.API = BASE + "/v"; P.time.sleep = lambda s: S["sleeps"].append(s)


def jpeg(color, size=(1080, 1350)):
    b = io.BytesIO(); Image.new("RGB", size, color).save(b, "JPEG"); return b.getvalue()


class T(unittest.TestCase):
    N = "2026-12-28"

    def setUp(self):
        S.clear(); S.update(calls=[], sleeps=[], n=0, status=["IN_PROGRESS", "FINISHED"])
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup); r = pathlib.Path(tmp.name)
        P.HERE, P.DATA, P.OUT, P.ENV_FILE, P.CLOUD = r, r / "data", r / "out", r / ".env", False
        self.d = P.OUT / self.N; self.d.mkdir(parents=True); P.DATA.mkdir(); self.js()
        P.ENV_FILE.write_text(f"IG_ACCESS_TOKEN={TOKEN}\nIMAGE_BASE_URL=https://img.test\n", encoding="utf-8")
        for i, c in enumerate(P.CARDS): (self.d / c).write_bytes(jpeg((i * 60, 90, 90)))

    def js(self, **kw): (P.DATA / f"{self.N}.json").write_text(json.dumps({"date": self.N, **kw}), encoding="utf-8")

    def run_(self, *args):
        o, old = io.StringIO(), sys.argv; sys.argv = ["publish.py", self.N, *args]
        try:
            with contextlib.redirect_stdout(o): P.main()
        except P.Stop as err: return o.getvalue(), str(err)
        finally: sys.argv = old
        self.assertNotIn(TOKEN, o.getvalue()); return o.getvalue(), None

    def code(self): return P.code_for(*P.load_post(self.N)[:2])
    def posts(self): return [c for c in S["calls"] if c[0] == "POST"]
    def published(self): return [c for c in S["calls"] if c[1].endswith("media_publish")]

    def test_default_is_offline(self):
        o, e = self.run_(); self.assertIsNone(e); self.assertIn("확인코드: " + self.code(), o); self.assertEqual(S["calls"], [])

    def test_order(self):
        self.assertEqual(P.CARDS, ("1_공부시간과_지출.jpg", "2_하루_일과.jpg", "3_일기.jpg"))
        self.assertIsNone(self.run_("--post", self.code())[1])
        self.assertEqual([c[2]["image_url"].rsplit("/", 1)[1] for c in self.posts()[:3]], [urllib.parse.quote(c) for c in P.CARDS])
        self.assertEqual(self.posts()[3][2]["children"], "i1,i2,i3")

    def test_post_once_and_only_with_code(self):
        self.assertIn("확인코드가 다릅니다", self.run_("--post", "deadbeef")[1]); self.assertEqual(S["calls"], [])
        old = self.code(); (self.d / P.DIARY).write_bytes(jpeg("red"))
        self.assertIn("확인코드가 다릅니다", self.run_("--post", old)[1]); self.assertEqual(S["calls"], [])
        self.assertIn("게시했습니다", self.run_("--post", self.code())[0]); self.assertEqual(len(self.published()), 1)
        self.assertIsNotNone(self.run_("--post", self.code())[1]); self.assertEqual(len(self.published()), 1)

    def test_unclear_result_blocks_retry(self):
        S["pubfail"] = True; e = self.run_("--post", self.code())[1]; self.assertIn("확실하지 않습니다", e); self.assertNotIn(TOKEN, e)
        S["pubfail"] = False; self.assertIsNotNone(self.run_("--post", self.code())[1]); self.assertEqual(len(self.published()), 1)

    def test_rehearse_never_publishes(self):
        o, e = self.run_("--rehearse"); self.assertIsNone(e); self.assertEqual(len(self.posts()), 4); self.assertEqual(self.published(), [])
        self.assertFalse((self.d / "게시기록.json").exists())

    def test_bad_content_blocked(self):
        def blocked(word):
            o, e = self.run_("--post", self.code()); self.assertIn(word, o); self.assertIsNotNone(e); self.assertEqual(S["calls"], [])
        self.js(sample=True); [(self.d / c).touch() for c in P.CARDS]; blocked("예시 데이터"); self.js(); [(self.d / c).touch() for c in P.CARDS]
        d = self.d / P.DIARY; good = d.read_bytes()
        (self.d / P.BLANK_DIARY).write_bytes(good); blocked("빈 바탕"); (self.d / P.BLANK_DIARY).unlink()
        d.write_bytes(jpeg("red", (1080, 1440))); blocked("크기가"); d.write_bytes(b"\x89PNG"); blocked("JPEG가 아닙니다"); d.unlink(); blocked("3_일기.jpg가 없습니다")

    def test_remote_and_account_guards(self):
        S["img"] = b"other"; self.assertIn("다릅니다", self.run_("--post", self.code())[1]); self.assertEqual(self.posts(), []); del S["img"]
        S["accounts"] = [{"id": "5", "username": "other"}]; self.assertIn("연결돼 있지", self.run_("--post", self.code())[1]); self.assertEqual(self.posts(), []); del S["accounts"]
        S["redirect"] = True; self.assertIsNotNone(self.run_("--post", self.code())[1]); self.assertNotIn("/elsewhere", [c[1] for c in S["calls"]]); del S["redirect"]
        S["used"] = 50; self.assertIn("한도", self.run_("--post", self.code())[1]); self.assertEqual(self.posts(), []); del S["used"]
        S["status"] = ["ERROR"]; self.assertIn("이미지 처리 실패", self.run_("--post", self.code())[1]); self.assertEqual(self.published(), [])

    def test_private_words_noted(self):
        (P.DATA / f"{self.N}_글.txt").write_text("오늘 병원", encoding="utf-8"); self.assertIn("넣지 않기로 한", self.run_()[0])

    def test_cloud(self):
        """클라우드: .env 없이, 자리 표시 토큰과 커밋 주소를 쓴다."""
        P.CLOUD = True; P.ENV_FILE.unlink()
        o, e = self.run_("--post", self.code()); self.assertIn("저장소가 연결돼 있지", o); self.assertIsNotNone(e); self.assertEqual(S["calls"], [])
        g = lambda *a: subprocess.run(["git", "-C", str(P.HERE), "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a], check=True, capture_output=True, text=True).stdout.strip()
        g("init"); g("add", "-A"); g("commit", "-m", "x"); sha = g("rev-parse", "HEAD")
        for remote in ("https://github.com/me/haru.log.git", "https://github.com/me/haru.log", "http://x@127.0.0.1:9/git/me/haru.log"):
            subprocess.run(["git", "-C", str(P.HERE), "remote", "remove", "origin"], capture_output=True); g("remote", "add", "origin", remote)
            self.assertEqual(P.cloud_env({}), {"IG_ACCESS_TOKEN": P.CLOUD_TOKEN, "IMAGE_BASE_URL": f"https://raw.githubusercontent.com/me/haru.log/{sha}/out"})


if __name__ == "__main__": unittest.main()
