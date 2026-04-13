import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,100,200)

# Triangular membership function
def trimf(x,a,b,c):
    return np.maximum(np.minimum((x-a)/(b-a),(c-x)/(c-b)),0)

# Traffic Density Membership Functions
traffic_low = trimf(x,0,20,40)
traffic_medium = trimf(x,30,50,70)
traffic_high = trimf(x,60,80,100)

plt.plot(x,traffic_low,label="Low Traffic")
plt.plot(x,traffic_medium,label="Medium Traffic")
plt.plot(x,traffic_high,label="High Traffic")

plt.xlabel("Traffic Density")
plt.ylabel("Membership Value")
plt.title("Traffic Density Membership Functions")
plt.legend()
plt.show()


# Waiting Time Membership Functions
wait_short = trimf(x,0,10,20)
wait_medium = trimf(x,15,30,45)
wait_long = trimf(x,40,60,80)

plt.plot(x,wait_short,label="Short Wait")
plt.plot(x,wait_medium,label="Medium Wait")
plt.plot(x,wait_long,label="Long Wait")

plt.xlabel("Waiting Time (seconds)")
plt.ylabel("Membership Value")
plt.title("Waiting Time Membership Functions")
plt.legend()
plt.show()