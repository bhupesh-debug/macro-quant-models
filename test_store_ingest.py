import os, shutil, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from store import Store
from ingest.nse_bhavcopy import ingest_dir, parse_file

HDR = "SYMBOL,SERIES,DATE1,CLOSE_PRICE,TTL_TRD_QNTY,DELIV_QTY,DELIV_PER\n"
def write(d, name, rows):
    with open(os.path.join(d, name), "w") as f:
        f.write(HDR); f.writelines(rows)

class T(unittest.TestCase):
    def setUp(self):
        self.td = tempfile.mkdtemp()
        self.store = Store(":memory:")
    def tearDown(self):
        self.store.close(); shutil.rmtree(self.td)

    def test_ingest_and_idempotent(self):
        write(self.td, "sec_bhavdata_full_24122026.csv",
              ["AAA,EQ,24-Dec-2026,100,1000,500,50\n",
               "BBB,EQ,24-Dec-2026,200,2000,800,40\n",
               "CCC,BE,24-Dec-2026,50,10,5,50\n"])  # non-EQ skipped
        r1 = ingest_dir(self.store, self.td)
        self.assertEqual((r1["files"], r1["rows"]), (1, 2))
        cov1 = self.store.coverage()
        r2 = ingest_dir(self.store, self.td)          # re-run: identical state
        self.assertEqual(self.store.coverage(), cov1)
        self.assertEqual(self.store.sessions(), ["2026-12-24"])

    def test_holiday_duplicate_guard(self):
        rows = ["AAA,EQ,24-Dec-2026,100,1000,500,50\n"]
        write(self.td, "sec_bhavdata_full_24122026.csv", rows)
        write(self.td, "sec_bhavdata_full_25122026.csv", rows)  # byte-identical
        r = ingest_dir(self.store, self.td)
        self.assertEqual(len(r["duplicates_skipped"]), 1)
        self.assertEqual(r["status"], "partial")
        self.assertEqual(self.store.sessions(), ["2026-12-24"])  # earliest only
        run = self.store.last_ingest_run("nse_full_bhavcopy")
        self.assertEqual(run["status"], "partial")

    def test_missing_column_fails_loudly(self):
        with open(os.path.join(self.td, "sec_bhavdata_full_24122026.csv"), "w") as f:
            f.write("SYMBOL,SERIES\nAAA,EQ\n")
        with self.assertRaises(ValueError):
            ingest_dir(self.store, self.td)
        self.assertEqual(self.store.last_ingest_run("nse_full_bhavcopy")["status"],
                         "failed")

    def test_row_date_mismatch_is_bad_row(self):
        # 1 good + 1 mismatched would breach 1% gate -> use parse_file directly
        write(self.td, "sec_bhavdata_full_24122026.csv",
              ["AAA,EQ,23-Dec-2026,100,1000,500,50\n"])
        rows, bad = parse_file(os.path.join(
            self.td, "sec_bhavdata_full_24122026.csv"))
        self.assertEqual((len(rows), bad), (0, 1))

    def test_panel_point_in_time(self):
        write(self.td, "sec_bhavdata_full_23122026.csv",
              ["AAA,EQ,23-Dec-2026,99,900,450,50\n"])
        write(self.td, "sec_bhavdata_full_24122026.csv",
              ["AAA,EQ,24-Dec-2026,100,1000,500,50\n"])
        ingest_dir(self.store, self.td)
        p = self.store.panel(upto="2026-12-23")
        self.assertEqual([r["date"] for r in p["AAA"]], ["2026-12-23"])
        self.assertEqual(self.store.coverage()["as_of"], "2026-12-24")

    def test_wal_mode(self):
        with tempfile.TemporaryDirectory() as td:
            s = Store(os.path.join(td, "x.db"))
            mode = s.db.execute("PRAGMA journal_mode").fetchone()[0]
            s.close()
            self.assertEqual(mode.lower(), "wal")

if __name__ == "__main__":
    unittest.main()
