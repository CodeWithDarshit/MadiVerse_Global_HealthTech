# MADIVERSE x QMI
# DAY 002
# Measurement Intelligence v1

measurments = [20, .25, 30  , 35 , 40]

units = "cm"

if len(measurments)==0:
  print("No Measurments avalabel.")

elif not all(isinstance(x,(int, float)) for x in measurments):
  print("invalid data: measurments must be numbers..")

elif not all(x>=0 for x in measurments):
  print("Invalid data.. negetive values are not allowed hear")


else:
  total = sum(measurments)
  count = len(measurments)

  average = total/count

  maximum = max(measurments)
  minimum = min(measurments)

  data_range = maximum - minimum

  print("Madiverse x QMI")
  print("DAY 002 Measurement Report")
  print("-----------------")

  print("Measurmments", measurments, units)
  print("total", total, units)
  print("Count", count)
  print("Average ", average, units)
  print("Maximum", maximum, units)
  print(minimum, minimum, units)
  print("Range", data_range, units)

  average_in_meters = average / 100

  print("Average in meters ", average_in_meters, "m")

  if average > 30:
    print("Observation average is above 30", units)
  elif average < 30:
    print("Observation average is beloaw 30", units)
  else:
    print("Observation average is exactly 30", units)