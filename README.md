# Jane the Ripper - MD5 Hash Cracker

A Python script for cracking MD5 hashes using dictionary attacks with wordlists.

## Features

- Crack multiple MD5 hashes simultaneously using a wordlist 
- Interactive command-line interface
- Support for custom hash files and wordlists
- Efficient hash comparison using Python's `hashlib` module

## Usage

### Interactive Mode

Run the script directly to use the hash cracker:

```bash
python3 jane.py
```

The program will prompt you to:
1. Enter the path to your hash file (file containing MD5 hashes to crack)
2. Enter the path to your wordlist file (file containing potential passwords)


## Program Flow

```mermaid
flowchart TD
    Start([Start]) --> AskHash[/"Ask user for path to the hash file"/]
    AskHash --> StoreHashVar["Store input as ask_hash_file"]
    StoreHashVar --> AskWordlist[/"Ask user for path to the wordlist file"/]
    AskWordlist --> StoreWordlistVar["Store input as wordlist_file"]
    StoreWordlistVar --> InitFunc["Initialize crack_passwords function"]
    InitFunc --> OpenHashFile["Open hash_file_path for reading"]
    OpenHashFile --> ForEachHash{"For each line in hash file"}
    ForEachHash --> StripHash["Strip whitespace and normalize (lowercase)"]
    StripHash --> AddToSet["Add to target_hashes set"]
    AddToSet --> MoreHashLines{"More lines in hash file?"}
    MoreHashLines -- Yes --> ForEachHash
    MoreHashLines -- No --> CloseHashFile["Close hash file"]
    CloseHashFile --> OpenWordlist["Open wordlist_path for reading"]
    OpenWordlist --> ForEachWord{"For each word in wordlist"}
    ForEachWord --> StripWord["Strip whitespace from word"]
    StripWord --> HashWord["Hash word"]
    HashWord --> CompareHash{"Is hashed_word in target_hashes?"}
    CompareHash -- Yes --> PrintCracked["Print: Cracked: hash -> word"]
    PrintCracked --> MoreWords{"More words in wordlist?"}
    CompareHash -- No --> MoreWords
    MoreWords -- Yes --> ForEachWord
    MoreWords -- No --> CloseWordlist["Close wordlist file"]
    CloseWordlist --> End([End])

```

## Functions

### `crack_passwords(hash_file_path, wordlist_path)`

Attempts to crack MD5 hashes by comparing them against a wordlist.

**Parameters:**
- `hash_file_path` : Path to the file containing MD5 hashes (one per line)





### Hash File Format
The hash file should contain one MD5 hash per line:
```
5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8
098f6bcd4621d373cade4e832627b4f6
```

### Wordlist Format
The wordlist file should contain one potential password per line:
```
password
123456
qwerty
admin
```

## Examples

### Basic Usage
```bash
$ python3 jane.py
Enter the path to the hash file: hashes.txt
Enter the path to the wordlist file: wordlist.txt
Cracked: a53f3929621dba1306f8a61588f52f55 -> password
Cracked: e99a18c428cb38d5f260853678922e03 -> hello
```

### Using Provided Files
The repository includes sample files:
- `hashes.txt` - Contains 15 MD5 hashes to crack
- `wordlist.txt` - Contains common passwords and dictionary words

## Testing

Run the test file:

```bash
python3 janetest.py
```



## Requirements

- Python 3.10
- Any python interpreter

## Installation

1. Clone or download the repository
2. Ensure Python 3 is installed



