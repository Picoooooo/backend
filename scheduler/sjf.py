# sjf.py
def schedule(tasks):
    tasks_copy = [dict(t) for t in tasks]
    time = 0
    gantt = []
    tat = {}
    wt = {}
    total_busy = 0
    remaining = tasks_copy[:]
    while remaining:
        # 找到已到达中 burst 最短的
        available = [t for t in remaining if t['arrival'] <= time]
        if not available:
            time = min(t['arrival'] for t in remaining)
            continue
        next_task = min(available, key=lambda t: t['burst'])
        start = max(time, next_task['arrival'])
        finish = start + next_task['burst']
        gantt.append({'id': next_task['id'], 'start': start, 'end': finish})
        tat[next_task['id']] = finish - next_task['arrival']
        wt[next_task['id']] = start - next_task['arrival']
        total_busy += next_task['burst']
        time = finish
        remaining.remove(next_task)
    makespan = time
    cpu_util = total_busy / max(makespan, 1)
    return {'gantt': gantt, 'tat': tat, 'wt': wt, 'cpu_util': cpu_util}
