import hashlib

def crack_passwords(hash_file_path, wordlist_path):
    target_hashes = set()
    cracked_hashes = {}
    
    try:
        with open(hash_file_path, 'r') as f:
            for line in f:
                target_hashes.add(line.strip())
    except FileNotFoundError:
        print(f"Error: Hash file '{hash_file_path}' not found.")
        return {}

    try:
        with open(wordlist_path, 'r') as f:
            for word in f:
                word = word.strip()
                hashed_word = hashlib.md5(word.encode()).hexdigest()
                if hashed_word in target_hashes:
                    print(f"Cracked: {hashed_word} -> {word}")
                    cracked_hashes[hashed_word] = word
    except FileNotFoundError:
        print(f"Error: Wordlist file '{wordlist_path}' not found.")
        return {}
    
    return cracked_hashes

if __name__ == "__main__":
    ask_hash_file = input("Enter the path to the hash file: ")
    wordlist_file = input("Enter the path to the wordlist file: ")
    crack_passwords(ask_hash_file, wordlist_file)