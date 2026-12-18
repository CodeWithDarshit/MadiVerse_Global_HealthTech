# Practical Computational Lab

import math

distance = 10.0
u_distance = 0.1

time = 2.0
u_time = 0.02

speed = distance / time 

relative_uncertinaly = math.sqrt(
  (u_distance / distance)**2
  +(u_time/time)**2
)

u_speed = speed * relative_uncertinaly

print("Speed", speed,"m/s")
print("standard uncetinly ", u_speed, "m/s")