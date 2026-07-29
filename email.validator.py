def validate_email(email: str) -> bool:
  if '@' not in email:
    return False
  if ' ' in email:
    return False
  local,domain=email.split("@")
  if len(local)==0:
    return False
  if "." not in domain:
    return False
  if email.count("@")!=1:
    return False
  return True
print(validate_email("test@gmail.com"))
print(validate_email("testgmail.com"))
print(validate_email("Qwertygmail.com"))
print(validate_email("aoaoao@gmail.com"))  
print(validate_email("testernum123@gmail.com"))
print(validate_email("toshkagmail.com"))
print(validate_email("uiuiui@gmailcom"))
print(validate_email("aoaoao @gmail.com")) 
print(validate_email("test@gmail.com"))
print(validate_email("87071734500@gmail.com"))
