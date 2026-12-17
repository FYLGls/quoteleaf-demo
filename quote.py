from decimal import Decimal as D, ROUND_CEILING
import argparse

def quote(cost, margin):
    if not cost.is_finite() or not margin.is_finite() or cost < 0 or not 0 <= margin < 100:
        raise ValueError('Expected cost >= 0 and margin in [0, 100)')
    return (cost * 100 / (100 - margin)).quantize(D('0.01'), rounding=ROUND_CEILING)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Minimum pre-tax price for a target gross margin')
    parser.add_argument('cost', type=D)
    parser.add_argument('margin', type=D)
    args = parser.parse_args()
    print(quote(args.cost, args.margin))
