from datetime import datetime, timedelta
from tempfile import TemporaryDirectory
from pathlib import Path
import unittest
from concurrent.futures import ThreadPoolExecutor
from tracker import run, IST


class TrackerTest(unittest.TestCase):
    def setUp(self):
        directory=TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root=Path(directory.name)
        (self.root/"logs").mkdir()
        (self.root/"report.md").write_text("fixture")
        self.now=datetime(2026,1,1,1,tzinfo=IST)
        self.data=dict(name="test",milestone="unique",evidence="test",tests=1,
                       report="report.md",local_sha="fixture",verified=True)

    def call(self,action,*args):
        return run(self.root,action,self.now,*args)

    def test_race(self):
        with ThreadPoolExecutor(8) as pool:
            values=list(pool.map(self.call,["claim"]*8))
        self.assertEqual(values.count("busy"),7)

    def test_recovery(self):
        old=self.call("claim")
        self.now+=timedelta(hours=7)
        new=self.call("claim")
        self.assertEqual(old["day"],new["day"])
        with self.assertRaises(ValueError):
            self.call("finish",old["run"],self.data)
        self.call("finish",new["run"],self.data)
        self.assertEqual(self.call("claim"),"already recorded")
        (self.root/"progress.json").unlink()
        self.call("repair")
        self.assertEqual(self.call("check"),"consistent")

    def test_failure(self):
        claim=self.call("claim")
        with self.assertRaises(ValueError):
            self.call("finish",claim["run"],{})
        self.call("fail",claim["run"],{"reason":"interruption"})
        self.now+=timedelta(days=1)
        self.assertEqual(self.call("claim")["day"],1)

    def test_separate_repositories(self):
        self.call("finish",self.call("claim")["run"],self.data)
        self.now+=timedelta(days=1)
        token=self.call("claim")["run"]
        for name in ["test","TEst","Advanced-Engineering-365"]:
            with self.assertRaisesRegex(ValueError,"separate project repository"):
                self.call("finish",token,dict(self.data,name=name,milestone="second"))
        self.call("finish",token,dict(self.data,name="new-project",milestone="second"))
        self.assertEqual(self.call("check"),"consistent")

    def test_duplicate(self):
        self.call("finish",self.call("claim")["run"],self.data)
        self.now+=timedelta(days=1)
        with self.assertRaises(ValueError):
            self.call("finish",self.call("claim")["run"],self.data)


if __name__=="__main__":
    unittest.main()
