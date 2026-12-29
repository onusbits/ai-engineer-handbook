import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))   # agents_common.py inga irukku
from agents_common import run_agent  # noqa: E402
import user_profile  # noqa: E402

# python run_user_memory.py G-101 "I prefer vegetarian food and a quiet room. Please note it."
# python run_user_memory.py G-101 "Suggest a breakfast for me."
# python run_user_memory.py G-101 "Please forget my food preference."
guest_id = sys.argv[1] if len(sys.argv) > 1 else "G-101"
question = sys.argv[2] if len(sys.argv) > 2 else "I prefer vegetarian food and a quiet room. Please note it."

user_profile.CURRENT["guest_id"] = guest_id
profile = user_profile.load_profile(guest_id)               # step 1: indha guest-oda profile mattum edu

prompt = (                                                  # step 2: profile-a prompt-la kodu
    "You are a hotel assistant. Use the guest profile below to personalise answers. "
    "Save new lasting preferences with update_profile. If the guest asks to forget something, use forget.\n"
    f"Guest profile: {profile or 'nothing saved yet'}\nGuest says: {question}"
)
print(f"Guest {guest_id} | profile before: {profile}")
print("Answer:", run_agent(prompt, user_profile.DECLARATIONS, user_profile.FUNCTIONS))
print("Profile after:", user_profile.load_profile(guest_id))
