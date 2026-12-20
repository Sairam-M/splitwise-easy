"""Shared test setup. pytest loads this file before any test.

Tests use their own database file, so running them never touches the trip in trip.db.
"""
import os

os.environ.setdefault("TRIP_DB", "test.db")
