# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Tool contributors
import json,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
from ascii_raster_stats import core
ROOT=Path(__file__).resolve().parents[1]

class CoreTests(unittest.TestCase):
    def test_nodata_and_statistics(self):
        value=core.statistics('ncols 2\nnrows 2\nxllcorner 0\nyllcorner 0\ncellsize 1\nNODATA_value -9999\n1 2\n3 -9999\n')
        self.assertEqual(value['count'],3);self.assertEqual(value['nodata_count'],1);self.assertEqual(value['mean'],2)
    def test_inconsistent_row_is_rejected(self):
        with self.assertRaises(ValueError):core.statistics('ncols 2\nnrows 1\nxllcorner 0\nyllcorner 0\ncellsize 1\n1\n')

class CLITests(unittest.TestCase):
    def test_help(self):
        result=subprocess.run([sys.executable,"-m",'ascii_raster_stats',"--help"],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn("--output",result.stdout)

    def test_documented_example(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory=Path(temporary)
            for item in (ROOT/"examples").iterdir():
                if item.is_file():shutil.copy2(item,directory/item.name)
                else:shutil.copytree(item,directory/item.name)
            arguments=['grid.asc', '--output', 'statistics.json']
            result=subprocess.run([sys.executable,"-m",'ascii_raster_stats',*arguments],cwd=directory,capture_output=True,text=True,env={**__import__("os").environ,"PYTHONPATH":str(ROOT)})
            self.assertEqual(result.returncode,0,result.stderr)
            output=directory/arguments[arguments.index("--output")+1]
            self.assertTrue(output.exists())
