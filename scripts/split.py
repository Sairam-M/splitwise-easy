"""Arjun's bill splitter.

Usage:  python -m scripts.split AMOUNT PEOPLE
Example: python -m scripts.split 30000 5
"""

import sys

from app.splitting import share


def main():
    amount, people = float(sys.argv[1]), int(sys.argv[2])
    print(f"₹{amount:,.0f} between {people} people is ₹{share(amount, people):,.2f} each")


if __name__ == "__main__":
    main()
