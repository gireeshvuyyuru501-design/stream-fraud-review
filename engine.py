from collections import defaultdict, deque


def run(data):
    windows = defaultdict(deque)
    reviews = []
    if data['seconds'] <= 0:
        raise ValueError('Choose a positive window')
    for time, account, amount in sorted(data['events'], key=lambda row: row[0]):
        history = windows[account]
        while history and history[0] <= time-data['seconds']:
            history.popleft()
        history.append(time)
        reasons = []
        if len(history) >= 3:
            reasons.append('velocity')
        if amount >= data['threshold']:
            reasons.append('amount')
        if reasons:
            reviews.append(dict(account=account, second=time, reasons=reasons))
    return dict(summary=f'{len(reviews)} events for review',
                metrics={'Reviewed':len(reviews),'Total':len(data['events'])}, details=reviews)
