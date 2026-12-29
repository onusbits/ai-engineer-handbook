import time


def fake_model():
    # badhil-a chinna chinna thundaa tharum
    for piece in ["Your ", "room ", "is ", "booked."]:
        time.sleep(0.5)  # model yosikkara maari wait
        yield piece      # oru thunda anuppi, adutha thundu-ku kaathirukkum


for piece in fake_model():
    print(piece, end="", flush=True)  # vandha udane screen-la kaattu

print()