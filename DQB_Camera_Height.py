import os
import shutil
import struct
import sys

if getattr(sys, "frozen", False):
    SCRIPT_DIR = os.path.dirname(sys.executable)
else:
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

DLL_PATH = os.path.join(SCRIPT_DIR, "GameAssembly.dll")
BACKUP_PATH = os.path.join(SCRIPT_DIR, "GameAssembly.dll.vanilla.bak")

# Exact byte patterns isolated in BOX.FpsCameraBase
GET_EYE_ORIGINAL = bytes.fromhex("0fc6f655f30f587744f30f114c2420")
GET_EYE_PATCHED  = bytes.fromhex("0fc6f655f30f58771cf30f114c2420")

ACTIVATE_PREFIX  = bytes.fromhex("c7471c")
ACTIVATE_SUFFIX  = bytes.fromhex("4885db0f84ef020000")

MAXSS_ORIGINAL   = bytes.fromhex("f30f5c05b3a47401f30f5ff0f30f10ce")
MAXSS_PATCHED    = bytes.fromhex("f30f5c05b3a47401f30f10f6f30f10ce")


def main():
    if not os.path.exists(DLL_PATH):
        print(f"ERROR: Could not find '{DLL_PATH}' in the current folder.")
        print("Place this tool inside your 'DRAGON QUEST BUILDERS' folder next to GameAssembly.dll.")
        input("\nPress Enter to exit...")
        return

    # Create a one-time backup of the unedited DLL if one doesn't exist
    if not os.path.exists(BACKUP_PATH):
        print(f"Creating backup: {BACKUP_PATH}...")
        shutil.copy2(DLL_PATH, BACKUP_PATH)

    with open(DLL_PATH, "rb") as f:
        data = bytearray(f.read())

    # Check current state
    eye_idx = data.find(GET_EYE_PATCHED)
    if eye_idx == -1:
        eye_idx = data.find(GET_EYE_ORIGINAL)
        if eye_idx == -1:
            print("ERROR: Could not locate getEyePosition signature in GameAssembly.dll.")
            input("\nPress Enter to exit...")
            return

    # Locate activate() height slot [rdi+1C]
    act_idx = -1
    search_pos = 0
    while True:
        idx = data.find(ACTIVATE_PREFIX, search_pos)
        if idx == -1:
            break
        if data[idx + 7 : idx + 7 + len(ACTIVATE_SUFFIX)] == ACTIVATE_SUFFIX:
            act_idx = idx
            break
        search_pos = idx + 1

    if act_idx == -1:
        print("ERROR: Could not locate activate() offset signature in GameAssembly.dll.")
        input("\nPress Enter to exit...")
        return

    current_val = struct.unpack("<f", data[act_idx + 3 : act_idx + 7])[0]
    is_patched = data[eye_idx : eye_idx + len(GET_EYE_PATCHED)] == GET_EYE_PATCHED

    print("=== Dragon Quest Builders First-Person Camera Height Tool ===")
    if is_patched:
        print(f"Current Camera Height: {current_val:.3f} blocks (Patched)")
    else:
        print("Current Camera Height: 2.000 blocks (Vanilla Default)")
    print("Suggested values: 1.15 (Eye-level), 1.25 (Forehead), 2.0 (Vanilla)")
    print("Type 'restore' to revert back to 100% vanilla.\n")

    choice = input("Enter new camera height (e.g. 1.15): ").strip().lower()

    if choice == "restore":
        try:
            if os.path.exists(BACKUP_PATH):
                shutil.copy2(BACKUP_PATH, DLL_PATH)
                print("\nRestored GameAssembly.dll from backup!")
            else:
                data[eye_idx : eye_idx + len(GET_EYE_ORIGINAL)] = GET_EYE_ORIGINAL
                data[act_idx + 3 : act_idx + 7] = struct.pack("<f", 0.01)
                maxss_idx = data.find(MAXSS_PATCHED)
                if maxss_idx != -1:
                    data[maxss_idx : maxss_idx + len(MAXSS_ORIGINAL)] = MAXSS_ORIGINAL
                with open(DLL_PATH, "wb") as f:
                    f.write(data)
                print("\nReverted instructions back to vanilla values!")
        except PermissionError:
            print("\nERROR: GameAssembly.dll is currently in use.")
            print("Please close Dragon Quest Builders completely and try again.")
        input("\nPress Enter to exit...")
        return

    try:
        new_height = float(choice)
        if not (0.01 <= new_height <= 10.0):
            raise ValueError
    except ValueError:
        print("\nInvalid input. Please enter a number between 0.01 and 10.0.")
        input("\nPress Enter to exit...")
        return

    # Apply the 3 patches cleanly
    data[eye_idx : eye_idx + len(GET_EYE_PATCHED)] = GET_EYE_PATCHED
    data[act_idx + 3 : act_idx + 7] = struct.pack("<f", new_height)

    maxss_idx = data.find(MAXSS_ORIGINAL)
    if maxss_idx != -1:
        data[maxss_idx : maxss_idx + len(MAXSS_PATCHED)] = MAXSS_PATCHED

    try:
        with open(DLL_PATH, "wb") as f:
            f.write(data)
    except PermissionError:
        print("\nERROR: GameAssembly.dll is currently in use.")
        print("Please close Dragon Quest Builders completely and try again.")
        input("\nPress Enter to exit...")
        return

    print(f"\nSuccess! First-Person Camera Height permanently set to {new_height:.3f} blocks.")
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()