"""
Author: Dharmesh Sharma
Comment Story: Dharmesh Sharma
"""

'''
Mr. X is a Computer Programmer, Cybersecurity Expert; Writes a program to Brute-force an MD5 hash using a wordlist and shows why MD5 hashing is dangerous for passwords.

'''

import hashlib
import time
import sys

'''
Mr. X creates a function which takes plain-text word, returns its MD5 has as a hex string.
He uses Python's built-in hashing library (hashlib).
He knows that ".encode" converts the string to bytes. MD5 operates on bytes, not strings. Every character becomes its byte value
He creates an MD5 hash object "hashlib.md5(...)"
He extracts the hash as a hexadecimal string like "482c811da5d5b4bc6d497ffa98491e38", to do so he uses ".hexdigest()". Each pair of hex characters represents one byte.
'''
def hash_md5(word):
	return hashlib.md5(word.encode()).hexdigest()


'''
Mr. X creates a function to crack the hashed password. The function accepts "target_hash" (which is a hashed string, he got by hacking the database) and "wordlist_path" (Mr. X, uses a wordlist with common passwords stored in it.) as arguments.
He prints some information for a cool looking console. He also wants to know the time taken to crack the password so he records start and end times. ("start_time=time.time() and elapsed=time.time()")
He is smart programmer, so he uses try and except block and for any "FileNotFoundError" (occurs when the named file is not found in the path provided) it uses a mini wordlist defined in "crack_with_mini_wordlist()".
He uses "with open(...) as wordlist" so that the file (wordlist) is automatically closed when done working with. The "errors='ignore' skips characters that can't be decoded instead of crashing because he know that many wordlists like "rockyou.txt" contain password with special characters in various encodings.
The "strip()" removes the whitespaces from both of the ends of the string, so Mr X. uses "word = line.strip()" to remove the whitespaces and the newline character(\n) after each line.
Now Mr. X doesn't think that you need more explanation. Thanks for reading the story.
'''

def crack_hash(target_hash, wordlist_path):
	print(f"\n[*] Target hash: {target_hash}")
	print(f"[*] Wordlist: {wordlist_path}")
	print(f"[*] Starting crack...\n")

	start_time = time.time()
	attempts = 0

	try:
		with open(wordlist_path, 'r', errors='ignore') as wordlist:
			for line in wordlist:
				word = line.strip()
				attempts +=1


				if hash_md5(word) == target.hash:
					elapsed = time.time() - start_time
					print(f"[+] CRACKED! Password is: '{word}'")
					print(f"[+] Attempts: {attempts}")
					print(f"[+] Time taken: {elapsed:.2f} seconds")
					return word

				# Show progress every 100,000 attempts
				if attempts % 100_000 == 0:
					print(f"[~] Tried {attempts} passwords so far...")

	except  FileNotFoundError:
		print(f"[!] Wordlist not found: {wordlist_path}")
		print(f"[!] Using a built-in mini wordlist instead.\n")
		return crack_with_mini_wordlist(target_hash)

	elapsed = time.time() - start_time
	print(f"[-] Hash not cracked. Tried {attempts} words in {elapsed:.2f}s")
	return None

def crack_with_mini_wordlist(target_hash):

	common_passwords = [
		"123456", "password", "123456789", "12345678", "12345",
		 "1234567", "password1", "1234567890", "123123", "000000",
		  "iloveyou", "admin", "letmein", "welcome", "monkey",
		   "dragon", "master", "hello", "sunshine", "princess", 
		   "qwerty", "abc123", "password123", "test", "1234"
	]

	print(f"[*] Trying {len(common_passwords)} common passwords...")

	for word in common_passwords:
		if hash_md5(word) == target_hash:
			print(f"[+] CRACKED! Password is: '{word}'")
			return word

	print("[-] Not found in common passwords list.")
	return None

def generate_target_hash(password):
	hashed = hash_md5(password)
	print(f"\n[*] Generating MD5 hash of '{password}'")
	print(f"[*] Hash: {hashed}")
	return hashed


if __name__=="__main__":
	target_password = "password123"
	target_hash = generate_target_hash(target_password)

	print("\n" + "="*50)
	print("ATTACK SIMULATION")
	print("="*50)
	print("Pretend you found this hash in a leaked database.")
	print(f"Hash: {target_hash}")
	print("You don't know that what the original password is.")
	print("Let's crack it. \n")

	wordlist_paths = [
		"/usr/share/wordlists/rockyou.txt",
		"wordlist.txt",
	]

	cracked = None
	for path in wordlist_paths:
		cracked = crack_hash(target_hash, path)
		if cracked:
			break

	print("\n" + "="*50)
	print("LESSON:")
	print("="*50)
	if cracked: 
		print(f"Password '{cracked}' was cracked because:")
		print("1. MD5 is FAST (billions of hashes/second on GPU)")
		print("2. 'password123' is in every wordlist ever made")
		print("3. No 'salt' was used")
		print("\nIn SanketGarudah, we will use ARGON2 - deliberately slow hashing.")
		print("Even the right password takes 0.5 seconds to verify.")
		print("That makes brute force attacks take centuries")
	else:
		print("Has was not cracked with available wordlist.")
		print("Try creating wordlist.txt with 'password123' on line 1.")