# day = 12

# if day > 10:
#   print("thik thik ")

  # age = 21
  # if age >=12:
  #   print("condtion is good")


  #   print("code exexute")


# age = 12 

# if age >=23:
#   print("that is good")
# else:
#   print("not good")


# score = 30

# if score >=70:
#   print("this is 70 score is good")
# elif score >=60:
#   print("that is all good")
# elif score >= 50:
#   print("that is small good")
# else:
#   print("ok......")

# has_pation = True
# has_health = False

# # if has_health and has_pation

# if has_pation:
#   if has_health:
#     print("goood..... lets go.....")
#   else:
#     print("goood")

# else:
#   print("ok.....")


# if " ":
#   print("all good")
# else:
#   print("nice.....")

# if "madi":
#   print("hello")

# if account_no :
#   print("not active")

raw_score = input("enter score: ")

if not raw_score:
  print("score is required")
elif not raw_score.isdigit():
  print("digit only")
else:
  score = int(raw_score)


  if score>80:
    print('score is good')
  elif score > 70:
    print("good")
  elif score >50:
    print("thik thik...")
  else:
    print("ok.....go")