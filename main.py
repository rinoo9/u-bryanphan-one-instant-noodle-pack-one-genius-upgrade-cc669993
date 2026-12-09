import os

ENTRY = "Drop the Indomie seasoning in first, crack one egg on top, lid on for 90 seconds: the yolk turns Rp3,000 instant noodles into carbonara and I eat it standing up like a chef."

# One line, one pack, one upgrade: the raw yolk cooks in the hot
# seasoning and turns a Rp3,000 packet into carbonara.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
