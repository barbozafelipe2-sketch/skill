from decimal import Decimal, InvalidOperation

def run(data):
    try:
        revenue = Decimal(str(data['revenue']))
        variable_cost = Decimal(str(data['variable_cost']))
        if not revenue.is_finite() or not variable_cost.is_finite(): raise ValueError()
        return {'contribution': str(revenue-variable_cost)}
    except (KeyError, InvalidOperation, ValueError) as e:
        raise ValueError('invalid financial inputs') from e
