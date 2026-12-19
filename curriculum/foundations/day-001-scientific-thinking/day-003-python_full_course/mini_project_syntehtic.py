# Fictional, non-medical supply inventory

items  = [

      {"name": "notebooks", "quantity": 12},
    {"name": "markers", "quantity": 4},
    {"name": "folders", "quantity": 0},
    {"name": "paper packs", "quantity": 9},
]

low_stock_threshold = 5

total_units = 0
zero_stock_items = 0

print("MADI SYNTHETIC INVENTRI REPORT")

for item in items:
  quantiy = item["quantity"]
  total_units+=quantiy

  if quantiy ==0:
    zero_stock_items+=1

    if quantiy<=low_stock_threshold:
      status = "LOW"
    else:
      status = "OK"

      print(
        item["name"],
        quantiy, status
      )

      print("--------------")

      print("Total units", total_units)
      print("zero stock", zero_stock_items)
      print("record item", len(items))