```python
from math import cos, radians, sin, sqrt

def travel(angle_deg, radius=60, rod=210):
    angle = radians(angle_deg)
    offset = radius * sin(angle)
    reach = sqrt(rod**2 - offset**2)
    position = radius * cos(angle) + reach
    return radius + rod - position

curve = [travel(deg) for deg in range(361)]
assert curve[0] == curve[360] == 0 and curve[180] == 120
print(f"{curve[60]:.2f} mm")  # 36.53 mm
```
