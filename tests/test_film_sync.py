"""Check the teacher pass, using the same cue/edge/code state as the renderer."""
import importlib.util
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
spec=importlib.util.spec_from_file_location('buffer_movie',ROOT/'scripts/render-film.py')
movie=importlib.util.module_from_spec(spec)
spec.loader.exec_module(movie)

class ScanFilm(unittest.TestCase):
    def setUp(self):
        self.lesson=movie.Lesson(SimpleNamespace(lang='en'))
        for name in ('net','queue','code','lines'):
            setattr(self.lesson,name,Mock())

    def test_passing_edge_skips_append_and_advances(self):
        for scene,unit in [('queue',2),('first',1)]:
            for fraction,edge,line in [(.12,0,3),(.49,0,4),(.92,1,0)]:
                self.lesson.scene(scene,unit,fraction)
                self.assertEqual(self.lesson.net.call_args.args[0],edge)
                self.lesson.queue.assert_called_with(edge,[])
                self.assertEqual(self.lesson.code.call_args.args[0],line)

    def test_violation_appends_then_advances_with_record(self):
        for fraction,edge,line in [(.25,1,5),(.82,2,0)]:
            self.lesson.scene('compare',0,fraction)
            self.assertEqual(self.lesson.net.call_args.args[0],edge)
            self.lesson.queue.assert_called_with(edge,['e1'])
            self.assertEqual(self.lesson.code.call_args.args[0],line)
        self.lesson.scene('compare',1,.88)
        self.lesson.queue.assert_called_with(2,['e1'])
        self.assertEqual(self.lesson.code.call_args.args[0],4)

if __name__=='__main__':
    unittest.main()
