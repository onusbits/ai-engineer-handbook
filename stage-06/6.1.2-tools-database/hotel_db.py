"""Hotel database tools: SQLite file + safe, read-only query functions.

Model SQL ezhudhaadhu. Namma fixed queries-a mattum, arguments-oda nadathum.
"""
import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).parent / "hotel.db"


def seed():
    # DB illana mattum create pannum (practice data)
    if DB_PATH.exists():
        return
    with closing(sqlite3.connect(DB_PATH)) as con:
        con.executescript(
            """
            CREATE TABLE rooms (number TEXT, room_type TEXT, price_inr INTEGER, is_free INTEGER);
            CREATE TABLE bookings (id TEXT, guest_last_name TEXT, room_type TEXT,
                                   check_in TEXT, nights INTEGER, status TEXT);
            """
        )
        con.executemany(
            "INSERT INTO rooms VALUES (?, ?, ?, ?)",
            [("101", "standard", 3500, 1), ("102", "standard", 3500, 0),
             ("201", "deluxe", 6500, 1), ("202", "deluxe", 7200, 1), ("203", "deluxe", 6800, 0),
             ("301", "family", 8000, 1)],
        )
        con.executemany(
            "INSERT INTO bookings VALUES (?, ?, ?, ?, ?, ?)",
            [("HB-1001", "Kumar", "standard", "2026-12-24", 2, "confirmed"),
             ("HB-1002", "Iyer", "deluxe", "2026-12-25", 3, "pending payment")],
        )
        con.commit()


def read_db():
    # Read-only connection: model eppadi kettaalum data maaraadhu
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def list_available_rooms(room_type, max_price_inr=None):
    # "?" placeholder: value-a SQL-oda serkkaama thaniyaa anuppum (SQL injection thadukkum)
    sql = "SELECT number, room_type, price_inr FROM rooms WHERE is_free = 1 AND room_type = ?"
    params = [room_type]
    if max_price_inr is not None:
        sql += " AND price_inr <= ?"
        params.append(max_price_inr)
    sql += " ORDER BY price_inr LIMIT 5"          # row limit: periya result varaadhu
    with closing(read_db()) as con:
        return {"rooms": [dict(row) for row in con.execute(sql, params)]}


def get_booking(booking_id, last_name):
    # Booking id + guest name rendum match aanaa mattum data; matha guest data kidaikkaadhu
    sql = ("SELECT id, room_type, check_in, nights, status FROM bookings "
           "WHERE id = ? AND lower(guest_last_name) = lower(?)")
    with closing(read_db()) as con:
        row = con.execute(sql, (booking_id, last_name)).fetchone()
    return dict(row) if row else {"error": "no booking found for this id and name"}


DECLARATIONS = [
    {
        "type": "function",
        "name": "list_available_rooms",
        "description": "List up to 5 free rooms of one type, cheapest first. Optionally limit the price in INR.",
        "parameters": {
            "type": "object",
            "properties": {
                "room_type": {"type": "string", "enum": ["standard", "deluxe", "family"]},
                "max_price_inr": {"type": "integer", "description": "Maximum price per night in INR"},
            },
            "required": ["room_type"],
        },
    },
    {
        "type": "function",
        "name": "get_booking",
        "description": "Get one booking. Needs the booking id (like HB-1001) and the guest's last name.",
        "parameters": {
            "type": "object",
            "properties": {
                "booking_id": {"type": "string"},
                "last_name": {"type": "string"},
            },
            "required": ["booking_id", "last_name"],
        },
    },
]

FUNCTIONS = {"list_available_rooms": list_available_rooms, "get_booking": get_booking}
