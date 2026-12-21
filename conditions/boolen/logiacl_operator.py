#Create a script that defines two variables, battery_level (integer) and wifi_connected (boolean). Define a variable can_stream that is True only if battery_level is greater than 20 AND wifi_connected is True.

bettery_level = 60
wifi_connected = True

can_stream = bettery_level > 20 and  wifi_connected

print(can_stream)

#Rewrite the can_stream logic to include a third condition: power_saver_mode (boolean). The user should be able to stream if they are on Wi-Fi regardless of battery, OR if they are not in power saver mode and have more than 50% battery.

power_save_mode = True

can_stream = wifi_connected or (not power_save_mode and bettery_level > 50)

print(can_stream)

title = "Python"
lug = title
print(lug is title)

print("my age is " +str(23))
  
