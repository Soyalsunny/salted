import hashlib

def sha1(s):
    return hashlib.sha1(s).hexdigest()

hashes = {
    "Tomtom": "06f6fe0f73c6e197ee43eff4e5f7d10fb9e438b2",
    "security": "fafa4483874ec051989d53e1e432ba3a6c6b9143"
}

# Test salt candidates
salt_candidates = [
    "CommonHash",
    "exploringsecurity.com",
    "www.exploringsecurity.com",
    "2009-06-07",
    "Sparky",
    "2834da08d58330d8dafbb2ac1c0f85f6b3b135ef",
    "Admin",
    "user"
]

for salted in salt_candidates:
    for length in [5,6,7]:
        for num in range(10**length):
            pwd = str(num).zfill(length)
            h = sha1((salted + pwd).encode())
            if h in hashes.values():
                print(f"Found: salt='{salted}', password='{pwd}', hash={h}")
                for user, hval in hashes.items():
                    if hval == h:
                        print(f"  User: {user}")
                break