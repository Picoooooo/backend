# hrrn.py
def schedule(tasks):
    remaining = [dict(t) for t in tasks]
    time = 0
    gantt = []
    tat = {}
    wt = {}
    total_busy = 0
    while remaining:
        available = [t for t in remaining if t['arrival'] <= time]
        if not available:
            time = min(t['arrival'] for t in remaining)
            continue
        # 计算 RR = (w + s)/s where w = waiting time, s = service (burst)
        for t in available:
            t['rr'] = (time - t['arrival'] + t['burst']) / t['burst']
        next_task = max(available, key=lambda t: t['rr'])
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
