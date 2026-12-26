name=input("Enter your real name agent:")
gadget=input("Enter our favourite gadget:")
agent_number=7
speed_rating=9.5
mission_count=12
height_m=1.65
is_active=True
print("Name:", name,"type->",type(name))
print("gadget:", gadget,"type->",type(gadget))
print("agent_number:", agent_number,"type->",type(agent_number))
print("speed_rating:", speed_rating,"type->",type(speed_rating))
print("mission_count:", mission_count,"type->",type(mission_count))
print("height_m:", height_m,"type->",type(height_m))
print("is_active:", is_active,"type->",type(is_active))
agent_number_text=str(agent_number)
speed_rating_text=str(speed_rating)
mission_count_text=str(mission_count)
is_active_text=str(is_active)
print("Agent Number as text:",agent_number_text, "-> type", type(agent_number_text))
print("speed_rating as text:",speed_rating_text, "-> type", type(speed_rating_text))
print("mission_count as text:",mission_count_text, "-> type", type(mission_count_text))
print("is_active as text:",is_active_text, "-> type", type(is_active_text))
first_3=name[0:3]
last=name[-1]
code_name=first_3 + last
print("You need a code name")
print("first_3",first_3)
print("last",last)
print("Your code name is", code_name)
print("======SECRET AGENT BADGE=======")
print("Agent",code_name)
print("ID" + agent_number_text + " Mission: " + mission_count_text)
print("speed: " + speed_rating_text + " Active: " + is_active_text)
print("Secret Gadget Code " + gadget[::-1])
print("======SECRET AGENT BADGE=======")