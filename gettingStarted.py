#Questions:
#"In Slack, what is the secret passphrase posted in the #lab-python-getting-started channel posted by a TA?":
user_input = input("What is the secret passphrase posted by a Technical Assistant?: ")
secret = "pcap"
if user_input == secret:
    print("Correct! Access granted.")
else:
    print("Incorrect passphrase. Please check the TA's post again.")
    
#"Are encoding and encryption the same? - Yes/No":
answer = input("Are encoding and encryption the same? - Yes/No: ")
answer = answer.strip().lower()
if answer == "yes":
    print("Incorrect. Encoding is for data formatting, while encryption is for security.")
elif answer == "no":
    print("Correct! They are different: encoding is for readability, encryption is for secrecy.")
else:
    print("Please answer with 'Yes' or 'No'.")

#"Is it possible to decrypt a message without a key? - Yes/No":
answer = input("Is it possible to decrypt a message without a key? - Yes/No: ").strip().lower()
if answer == "no":
        print("it is mathematically impossible to decrypt a message without the key.")

elif answer == "yes":
        print("Messages can be decrypted without a key if the encryption is weak, ")
else:
        print("Please answer with 'Yes' or 'No'.")

#"Is it possible to decode a message without a key? - Yes/No":
answer = input("Is it possible to decode a message without a key? - Yes/No: ").strip().lower()
if answer == "no":
        print("it is mathematically impossible to decode a message without a key.")
elif answer == "yes":
        print("Messages can be decrypted without a key if the encryption is weak, ")
else:
        print("Please answer with 'Yes' or 'No'.")
    
#"Is a hashed message supposed to be un-hashed? - Yes/No":
answer = input("s a hashed message supposed to be un-hashed? - Yes/No: ").strip().lower()

if answer == "no":
        print("Correct: Hashing is a one-way process used for data integrity, ")

elif answer == "yes":
        print("Explanation: No, hashing is designed to be irreversible. ")
else:
        print("Please answer with 'Yes' or 'No'.")

#"What is the SHA256 hashing value of your NYU email and use the answer in your code - ":
import hashlib
email = "mnm9803@nyu.edu"
print(hashlib.sha256(email.encode()).hexdigest())

#"Is MD5 a secured hashing algorithm? - Yes/No":
answer = input("Is MD5 a secured hashing algorithm? - Yes/No: ").strip().lower()

if answer == "no":
        print("Correct Answer.")
        
elif answer == "yes":
        print("Wrong Answer. Collision Vulnerability: Attackers can create different files with the same MD5 hash.")
        
else:
        print("Please answer with 'Yes' or 'No'.")

#"What layer of the TCP/IP model does the protocol DNS belong to? - The answer should be an integer number":
answer = input("What layer of the TCP/IP model does the protocol DNS belong to? - The answer should be an integer number: ")
layer_of_dns = 4

if answer == "dns":
    print(layer_of_dns)

#"What layer of the TCP/IP model does the protocol ICMP belong to? - The answer should be an integer number":
answer = input("What layer of the TCP/IP model does the protocol ICMP belong to? - The answer should be an integer number: ")
layer_of_icmp = 3

if answer == "icmp":
    print(layer_of_icmp)






