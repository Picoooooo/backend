# rr.py
from collections import deque

def schedule(tasks, quantum=2):
    tasks_sorted = sorted(tasks, key=lambda t: t['arrival'])
    q = deque()
    time = 0
    i = 0
    remaining = {t['id']: t['burst'] for t in tasks_sorted}
    start_times = {}
    gantt = []
    total_busy = 0
    completed = set()
    while i < len(tasks_sorted) or q:
        # enqueue arrived tasks
        while i < len(tasks_sorted) and tasks_sorted[i]['arrival'] <= time:
            q.append(tasks_sorted[i])
            i += 1
        if not q:
            if i < len(tasks_sorted):
                time = tasks_sorted[i]['arrival']
                continue
            else:
                break
        task = q.popleft()
        tid = task['id']
        if tid not in start_times:
            start_times[tid] = time
        run = min(quantum, remaining[tid])
        gantt.append({'id': tid, 'start': time, 'end': time + run})
        remaining[tid] -= run
        total_busy += run
        time += run
        # enqueue new arrivals during execution
        while i < len(tasks_sorted) and tasks_sorted[i]['arrival'] <= time:
            q.append(tasks_sorted[i])
            i += 1
        if remaining[tid] > 0:
            q.append(task)  # put back
        else:
            completed.add(tid)
    # compute tat/wt
    finish_times = {}
    for seg in gantt:
        finish_times[seg['id']] = max(finish_times.get(seg['id'], 0), seg['end'])
    tat = {}
    wt = {}
    for t in tasks_sorted:
        tat[t['id']] = finish_times[t['id']] - t['arrival']
        wt[t['id']] = tat[t['id']] - t['burst']
    makespan = max(seg['end'] for seg in gantt) if gantt else 0
    cpu_util = total_busy / max(makespan, 1)
    return {'gantt': gantt, 'tat': tat, 'wt': wt, 'cpu_util': cpu_util}
