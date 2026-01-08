
movie = {"name": "moana", "seats": 150, "price": 2300}
members = {"id1", "id2"}
history = []

while True:
    print("Movie:", movie["name"], "| Seats:", movie["seats"])
    
    m= input("Enter y to buy and f to  : ")
    if m == "f":
        break
    if movie["seats"] > 0:
        age = int(input("Enter Age: "))
    member_id = input("Enter Member ID: ")
        
    cost = movie["price"]
    if age < 12:
            cost = cost * 0.5
    elif age > 60:
            cost = cost * 0.7
            
    if member_id in members:
            cost = cost - 2
        
            movie["seats"] = movie["seats"] - 1
    record = (movie["name"], cost)
    history.append(record)

    print("ticket booked. Cost:", cost)
else:
        print("No seats.")

print("all Bookings:", history)
