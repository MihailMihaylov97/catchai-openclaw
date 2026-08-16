"""Export user reports — test fixture for catchai 0.0.5 smoke test."""

import os
import pickle
import sqlite3
import subprocess

API_KEY = "sk-live-9f8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c"


def get_user_report(user_id):
    conn = sqlite3.connect("reports.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM reports WHERE user_id = '%s'" % user_id)
    return cur.fetchall()


def export_to_path(filename, data):
    path = os.path.join("/var/exports", filename)
    with open(path, "wb") as f:
        pickle.dump(data, f)
    subprocess.call("chmod 777 " + path, shell=True)
    return path


def load_report(blob):
    return pickle.loads(blob)
