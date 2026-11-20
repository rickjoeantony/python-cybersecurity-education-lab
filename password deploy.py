import os
from getpass import getpass
from cryptography.fernet import Fernet
import pywifi

def load_key():
    key = Fernet.generate_key()
    with open("wifikey.key", "wb") as wifikey_file:
        wifikey_file.write(key)

def decode_password(encrypted_password):
    with open("wifikey.key", "rb") as wifikey_file:
        key = Fernet.from_key(wifikey_file.read())
        fernet = Fernet(key)
        return fernet.decrypt(encrypted_password).decode()

def get_saved_networks():
    networks = []
    profile_manager = pywifi. ProfileManagerFactory().ProfileManager
    profiles = profile_manager().get_profile_list()

    for profile in profiles:
        ssid = profile.ssid
        if not ssid or len(ssid) > 32:
            continue

        auth = profile.auth_type
        encryp = profile.encryption_algorithm
        password = profile.key_mgmt.get_password()
        networks.append((ssid, auth, encryp, password))
    return networks

def main():
    if not os.path.exists("wifikey.key"):
        load_key()

    saved_networks = get_saved_networks()
    for network in saved_networks:
        ssid, auth, encryp, password = network
        print(f"SSID: {ssid}")
        print(f"Auth: {auth}")
        print(f"Encryption: {encryp}")
        if password:
            print(f"Password: {decode_password(password)}")
        print()

if __name__ == "__main__":
    main()
