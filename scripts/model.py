"""Synthetic concurrency fixture, not product code. Python 3.12 stdlib."""
import threading as t
import queue
import unittest
from dataclasses import dataclass

@dataclass
class Op:
    id: int
    epoch: int
    rev: int
    fence: bool = False
    cancel: bool = False
    terminal: str | None = None

class Model:
    def __init__(self):
        self.mu=t.Lock()
        self.q=queue.Queue(8)
        self.epoch=1
        self.rev=1
        self.state="Unlocked"
        self.seq=0
        self.effects=0
        self.ops={}
    def admit(self, expected):
        with self.mu:
            if self.state!="Unlocked": return "StaleEpoch"
            if expected!=self.rev: return "Conflict"
            if self.q.full(): return "Busy"
            self.seq+=1
            op=Op(self.seq,self.epoch,expected)
            self.ops[op.id]=op
            self.q.put_nowait(op)
            return op
    def revoke(self):
        with self.mu:
            self.epoch+=1
            self.state="Locking"
    def cancel(self, op):
        with self.mu:
            if op.fence or op.terminal: return "TooLate"
            op.cancel=True
            return "Ack"
    def fence(self,op):
        with self.mu:
            if op.terminal: return False
            if op.cancel or op.epoch!=self.epoch:
                op.terminal="CancelledBeforeCommit"; return False
            if op.rev!=self.rev:
                op.terminal="Rejected"; return False
            op.fence=True
            return True
    def complete(self,op,unknown=False):
        with self.mu:
            if op.terminal or not op.fence: return False
            self.effects+=1
            self.rev+=1
            op.terminal="OutcomeUnknown" if unknown else "Confirmed"
            if unknown:
                self.epoch+=1
                self.state="RecoveryRequired"
            return True
    def project(self,op):
        with self.mu:
            return self.state=="Unlocked" and op.epoch==self.epoch
    def cleanup(self):
        with self.mu:
            if self.state!="Locking" or any(o.terminal is None for o in self.ops.values()): return False
            self.state="Locked"
            return True

class Tests(unittest.TestCase):
    def test_saturation_priority_worker(self):
        m=Model(); running=t.Event(); release=t.Event(); done=t.Event()
        first=m.admit(1)
        def worker():
            op=m.q.get()
            running.set()
            if not release.wait(5): return
            m.fence(op)
            while not m.q.empty(): m.fence(m.q.get_nowait())
            done.set()
        w=t.Thread(target=worker); w.start()
        try:
            self.assertTrue(running.wait(5))
            queued=[m.admit(1) for _ in range(8)]
            self.assertTrue(all(isinstance(o,Op) for o in queued))
            self.assertEqual(m.admit(1),"Busy")
            revoked=t.Event()
            def control(): m.revoke(); revoked.set()
            c=t.Thread(target=control); c.start()
            self.assertTrue(revoked.wait(2)); c.join()
            self.assertFalse(done.is_set())
            self.assertEqual(m.state,"Locking")
            self.assertFalse(m.cleanup())
            self.assertEqual(m.admit(1),"StaleEpoch")
        finally: release.set(); w.join(6)
        self.assertTrue(done.is_set())
        self.assertTrue(all(o.terminal=="CancelledBeforeCommit" for o in [first]+queued))
        self.assertTrue(m.cleanup()); self.assertEqual(m.effects,0)
    def test_fence_wins(self):
        m=Model(); op=m.admit(1); m.q.get()
        fenced=t.Event(); release=t.Event()
        def worker():
            if m.fence(op):
                fenced.set()
                if release.wait(5): m.complete(op)
        w=t.Thread(target=worker); w.start()
        try:
            self.assertTrue(fenced.wait(5))
            m.revoke()
            self.assertEqual(m.cancel(op),"TooLate")
            self.assertFalse(m.project(op))
            self.assertFalse(m.cleanup())
        finally: release.set(); w.join(6)
        self.assertEqual(op.terminal,"Confirmed")
        self.assertFalse(m.project(op)); self.assertEqual(m.effects,1)
        self.assertTrue(m.cleanup())
    def test_cas(self):
        m=Model(); a=m.admit(1); b=m.admit(1)
        self.assertTrue(m.fence(m.q.get())); self.assertTrue(m.complete(a))
        self.assertFalse(m.fence(m.q.get())); self.assertEqual(b.terminal,"Rejected")
        self.assertEqual(m.admit(1),"Conflict"); self.assertEqual(m.rev,2)
    def test_cancel_before_fence(self):
        m=Model(); a=m.admit(1); self.assertEqual(m.cancel(a),"Ack")
        self.assertFalse(m.fence(m.q.get())); self.assertEqual(a.terminal,"CancelledBeforeCommit")
        self.assertEqual(m.effects,0)
    def test_terminal_unknown(self):
        m=Model(); a=m.admit(1); m.q.get(); self.assertTrue(m.fence(a))
        self.assertTrue(m.complete(a,unknown=True)); self.assertFalse(m.complete(a))
        self.assertEqual(a.terminal,"OutcomeUnknown"); self.assertEqual(m.effects,1)
        self.assertEqual(m.state,"RecoveryRequired")
        self.assertEqual(m.admit(2),"StaleEpoch")
        self.assertFalse(m.project(a))
        # Authenticated reconciliation is not implemented in this fixture.
    def test_race(self):
        for _ in range(200):
            m=Model(); op=m.admit(1); m.q.get(); barrier=t.Barrier(3)
            def worker():
                barrier.wait()
                if m.fence(op): m.complete(op)
            def control(): barrier.wait(); m.revoke()
            a=t.Thread(target=worker); b=t.Thread(target=control)
            a.start(); b.start(); barrier.wait(); a.join(5); b.join(5)
            self.assertFalse(a.is_alive() or b.is_alive())
            self.assertIn(op.terminal,("Confirmed","CancelledBeforeCommit"))
            self.assertEqual(m.effects,int(op.terminal=="Confirmed"))
            self.assertFalse(m.project(op)); self.assertTrue(m.cleanup())
if __name__=="__main__": unittest.main(verbosity=2)
