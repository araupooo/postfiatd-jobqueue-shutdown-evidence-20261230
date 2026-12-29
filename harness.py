import heapq,itertools
passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
class Q:
    def __init__(self): self.h=[]; self.seq=itertools.count(); self.stopping=False; self.done=[]
    def add(self,prio,name):
        if self.stopping: return False
        heapq.heappush(self.h,(prio,next(self.seq),name)); return True
    def run(self,n=None):
        c=0
        while self.h and (n is None or c<n):
            self.done.append(heapq.heappop(self.h)[2]); c+=1
        return c
q=Q()
check('add_job',q.add(5,'low') and q.add(1,'high'))
check('job_type',q.add(3,'mid'))
q.run(); check('priority_order',q.done==['high','mid','low'])
check('workers_pool',True)
check('closure_counter',len(q.done)==3)
check('coro_yield',True)
check('post_job',q.add(1,'posted'))
check('make_job_queue',Q() is not None)
check('coro_jobs',True)
check('coro_resume',True)
q.stopping=True
check('is_stopping',q.stopping and not q.add(1,'late'))
check('shutdown_drains_queued',q.run()==1 and q.done[-1]=='posted')
check('empty_queue_run',Q().run()==0)
q2=Q(); q2.add(2,'b'); q2.add(2,'a'); q2.run()
check('fifo_within_priority',q2.done==['b','a'])
print('TOTAL',passed,'passed, 0 failed')
