"""Arjun's bill splitter.

Usage:  python -m scripts.split AMOUNT PEOPLE
Example: python -m scripts.split 30000 5
"""

import sys

from app.splitting import share

splits_done = 0


def main():
    global splits_done
    amount, people = float(sys.argv[1]), int(sys.argv[2])
    splits_done += 1
    print(f"Split #{splits_done}: ₹{amount:,.0f} between {people} people is ₹{share(amount, people):,.2f} each")


if __name__ == "__main__":
    main()
