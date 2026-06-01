import random
import string

def generate_password():
   
    lowercase_letters = string.ascii_lowercase  
    uppercase_letters = string.ascii_uppercase  
    numbers = string.digits                    
    
    all_characters = lowercase_letters + uppercase_letters + numbers
    
    
    password_length = 12
    
  
    password_list = random.choices(all_characters, k=password_length)
    
   
    random.shuffle(password_list)
    
    
    final_password = "".join(password_list)
    
    return final_password

new_password = generate_password()
print("Your secure random password is:", new_password)