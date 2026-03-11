"""
Password Generator
Generate secure random passwords with customizable options
"""

import random
import string

print("=" * 50)
print("PASSWORD GENERATOR")
print("=" * 50)
print()

while True:
    print("\nMenu:")
    print("1. Generate Password")
    print("2. Generate Multiple Passwords")
    print("3. Exit")
    print()
    
    ch = input("Enter choice (1-3): ")
    
    if ch == '3':
        print("Goodbye! Stay secure!")
        break
    
    if ch in ['1', '2']:
        # Get password length
        ln = int(input("Enter password length (8-32): "))
        if ln < 8:
            ln = 8
            print("Minimum length is 8. Using 8.")
        elif ln > 32:
            ln = 32
            print("Maximum length is 32. Using 32.")
        
        print()
        print("Include:")
        ul = input("Uppercase letters? (y/n): ").lower() == 'y'
        ll = input("Lowercase letters? (y/n): ").lower() == 'y'
        dg = input("Digits? (y/n): ").lower() == 'y'
        sp = input("Special characters? (y/n): ").lower() == 'y'
        
        # Build character pool
        pool = ''
        if ul:
            pool += string.ascii_uppercase
        if ll:
            pool += string.ascii_lowercase
        if dg:
            pool += string.digits
        if sp:
            pool += string.punctuation
        
        if not pool:
            print("\nError: Must select at least one character type!")
            continue
        
        # Number of passwords
        if ch == '2':
            cnt = int(input("\nHow many passwords to generate? "))
        else:
            cnt = 1
        
        print("\n" + "=" * 50)
        print("GENERATED PASSWORD(S)")
        print("=" * 50)
        
        # Generate passwords
        for i in range(cnt):
            pwd = ''.join(random.choice(pool) for _ in range(ln))
            print(f"{i+1}. {pwd}")
        
        print("=" * 50)
        
        # Password strength
        strength = 0
        if ul: strength += 1
        if ll: strength += 1
        if dg: strength += 1
        if sp: strength += 1
        
        if ln >= 16 and strength == 4:
            print("Strength: Very Strong")
        elif ln >= 12 and strength >= 3:
            print("Strength: Strong")
        elif ln >= 8 and strength >= 2:
            print("Strength: Medium")
        else:
            print("Strength: Weak")
        
        print()
        
    else:
        print("Invalid choice! Please enter 1-3.")

print("\nPassword safety tips:")
print("- Never share your passwords")
print("- Use different passwords for different accounts")
print("- Change passwords regularly")
print("- Don't use personal information")
