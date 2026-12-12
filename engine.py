def run(data):
    catalog = data['catalog']
    hours = data['hours']
    if min(hours,data['peak_cores'],data['margin']) < 0:
        raise ValueError('Use nonnegative inputs')
    needed = data['peak_cores']*(1+data['margin'])
    candidates = [(cost,name) for name,(size,cost) in catalog.items() if size>=needed]
    if not candidates:
        return dict(summary='No instance fits',metrics={'Required cores':needed},details={})
    price, name = min(candidates)
    current = catalog[data['current']][1]
    return dict(summary=f'Suggested size · {name}',
                metrics={'Current USD':round(current*hours,2),'Proposed USD':round(price*hours,2)},
                details=dict(monthly_savings=round((current-price)*hours,2),required_cores=needed))
