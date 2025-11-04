import hashlib

def crack_passwords(hash_file_path, wordlist_path):
    target_hashes = set()
    with open(hash_file_path, 'r') as f:
        for line in f:
            target_hashes.add(line.strip())
    with open(wordlist_path, 'r') as f:
        for word in f:
            word = word.strip()
            hashed_word = hashlib.md5(word.encode()).hexdigest()
            if hashed_word in target_hashes:
                print(f"Cracked: {hashed_word} -> {word}")

if __name__ == "__main__":
    ask_hash_file = input("Enter the path to the hash file: ")
    wordlist_file = input("Enter the path to the wordlist file: ")
    crack_passwords(ask_hash_file, wordlist_file)
