"""Centralized test data — booking IDs, phone numbers, and copy strings live
here rather than hardcoded inside test bodies."""

LOCATION = {
    "landmark": "Mavoor Road",
    "coordinates": {"latitude": 11.2599, "longitude": 75.7815},
    "booking_query": "lat=11.2588&lng=75.7804&issue=tyre",
}

CATEGORIES = {
    "tyre_puncture": "Tyre Puncture",
}

SHOP = {
    "name": "Calicut Tyre Hub & Puncture Clinic",
    "shop_url_id": "mock-shop-1",
}

BOOKING = {
    "id": "mock-booking-id",
    "guest_token": "knive_shared_guest_token",
    "notes": "Flat bike tyre in Mavoor Road. Need urgent patch.",
}

FEEDBACK = {
    "comment": "Fabulous support. Dilip was very professional.",
}

WORKER = {
    "name": "Dilip Mechanic Calicut",
    "phone": "9876543225",
    "vehicle_type": "Mahindra Bolero",
    "plate": "KL-11-Z-9999",
    "base_price": "350",
}

MEMBERSHIP = {
    "plan_label": "Subscribe Basic",
    "plan_name": "BASIC GUARD",
}

DIAGNOSIS = {
    "image_file": "tyre_crack.jpg",
    "image_defect": "Tyre Puncture defect",
    "audio_defect": "Battery dead",
}

CONTACTS = {
    "name": "Aswathy Nair",
    "phone": "9876543230",
}

TRAVEL = {
    "from_place": "Palayam, Kozhikode",
    "to_place": "Beypore Beach, Calicut",
    "expected_shop": "Beypore Tyre Puncture",
}

FLEET = {
    "plate": "KL-11-CC-7777",
    "make": "Mahindra",
    "model": "Bolero",
    "expiry": "2026-12-31",
}
