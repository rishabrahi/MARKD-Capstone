import sys, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import task_manager

class TaskManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.patch=patch.object(task_manager,"DATA",Path(self.temp.name)); self.patch.start()
        self.manager=task_manager.TaskManager()
    def tearDown(self): self.patch.stop(); self.temp.cleanup()
    def add(self): return self.manager.add_task("Revise Python","Loops and functions","Academic","High","2026-12-10")
    def test_add_and_persist(self): self.assertEqual(self.add()["id"],"1"); self.assertEqual(len(self.manager.get_all_tasks()),1)
    def test_invalid_priority(self):
        with self.assertRaises(ValueError): self.manager.add_task("Task","","Academic","Urgent","2026-12-10")
    def test_invalid_date(self):
        with self.assertRaises(ValueError): self.manager.add_task("Task","","Academic","High","10-12-2026")
    def test_update_completion(self):
        t=self.add(); u=self.manager.update_task(t["id"],status="Completed"); self.assertTrue(u["completed_at"])
    def test_search_delete(self):
        t=self.add(); self.assertEqual(len(self.manager.search_tasks("python")),1)
        self.assertTrue(self.manager.delete_task(t["id"])); self.assertEqual(len(self.manager.get_all_tasks()),0)

if __name__=="__main__": unittest.main()
