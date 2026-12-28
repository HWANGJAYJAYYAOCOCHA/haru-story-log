"""publish_news.py를 test_publish.py의 가짜 서버로 시험한다. 인터넷에는 연결하지 않는다."""
import contextlib, io, pathlib, sys, tempfile, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_publish as TP
P, S = TP.P, TP.S
sys.modules["publish"] = P
import publish_news as N
from PIL import Image


class T(unittest.TestCase):
    NAME = "2026-12-28_뉴스1"

    def setUp(self):
        S.clear(); S.update(calls=[], sleeps=[], n=0, status=["FINISHED"])
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup); self.r = r = pathlib.Path(tmp.name)
        P.HERE, P.DATA, P.OUT, P.ENV_FILE, P.CLOUD = r, r / "data", r / "out", r / ".env", False
        P.ENV_FILE.write_text(f"IG_ACCESS_TOKEN={TP.TOKEN}\nIMAGE_BASE_URL=https://img.test\n", encoding="utf-8")
        self.cap = r / "글.txt"; self.cap.write_text("오늘의 전력 뉴스", encoding="utf-8")
        self.src = []
        for i in range(11):
            p = r / f"c{i:02}.png"; Image.new("RGB", (1080, 1350), (i * 20, 90, 90)).save(p); self.src.append(str(p))

    def run_(self, *args):
        o, old = io.StringIO(), sys.argv; sys.argv = ["publish_news.py", *args]
        try:
            with contextlib.redirect_stdout(o): N.main()
        except P.Stop as err: return o.getvalue(), str(err)
        finally: sys.argv = old
        self.assertNotIn(TP.TOKEN, o.getvalue()); return o.getvalue(), None

    def make(self, name=NAME, n=10):
        o, e = self.run_("make", name, str(self.cap), *self.src[:n]); self.assertIsNone(e); return o.split("확인코드: ")[1].strip()

    def posts(self): return [c for c in S["calls"] if c[0] == "POST"]
    def published(self): return [c for c in S["calls"] if c[1].endswith("media_publish")]

    def test_make_and_check_are_offline(self):
        code = self.make(); self.assertIn(code, self.run_("check", self.NAME)[0]); self.assertEqual(S["calls"], [])

    def test_ten_cards_in_order_once(self):
        code = self.make(); self.assertIsNone(self.run_("post", self.NAME, code)[1])
        self.assertEqual([c[2]["image_url"][-6:] for c in self.posts()[:10]], [f"{i:02}.jpg" for i in range(1, 11)])
        self.assertEqual(self.posts()[10][2]["children"], ",".join(f"i{i}" for i in range(1, 11)))
        self.assertEqual(self.posts()[10][2]["caption"], "오늘의 전력 뉴스"); self.assertEqual(len(self.published()), 1)
        self.assertIsNotNone(self.run_("post", self.NAME, code)[1]); self.assertEqual(len(self.published()), 1)
        other = "2026-12-28_뉴스2"; self.assertIsNone(self.run_("post", other, self.make(other))[1]); self.assertEqual(len(self.published()), 2)

    def test_guards(self):
        self.assertIn("2~10장", self.run_("make", self.NAME, str(self.cap), *self.src)[1])
        self.assertIn("모양", self.run_("check", "2026-12-28")[1])
        code = self.make(); (P.DATA / f"{self.NAME}_글.txt").write_text("바뀐 글", encoding="utf-8")
        self.assertIn("확인코드가 다릅니다", self.run_("post", self.NAME, code)[1]); self.assertEqual(S["calls"], [])

    def test_rehearse_never_publishes(self):
        self.make(); self.assertIsNone(self.run_("rehearse", self.NAME)[1]); self.assertEqual(len(self.posts()), 11); self.assertEqual(self.published(), [])


if __name__ == "__main__": unittest.main()
