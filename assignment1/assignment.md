1
1.1 
A robot is a machine that can sense its environment, plan its actions, and execute its planned actions, manipulating the physical environment during the process. 
A car with adaptive cruise control senses the environment and changes it velovity, heading direction etc to physically execute its planned actions. 
However, humans are still the ultimate control method due to safety reasons, etc.
Therefore, it is not a robot.

A room thermostat senses a changing temperature and acts on it without human intervention
However, it can only react to situations where it was directly coded to do so. In other words, it's more of a rule based action, not autonomous actions. 
Therfore it is not a robot.

A robot vavuum senses obstacles, decides its path, and moves along its planned path. 
Therefore, it could be classified as a robot.

An industrial arm acts and manipulated on the physical environment.
However, it only executed precoded moves.
Therefore, it is not a robot. 

1.2
Body - what is the maximum weight it can lift(kg)
Space - What is the maximum reach of the arm from the mobile base(m)
Motion - what is the maximum speed of the mobile base(m/s)
Control - what is the arm's positioning error when placing an item on the shelf(mm)

2
2.1
a: 6000/20 = 200rpm. 
(200/60)*33*0.001*2pi =  0.691 m/s

b: 0.02*30*0.8 = 0.480N*m

c: A gearbox trades speed for torque. With a 10:1 ratio, the top speed would triple to 2.07m/s at 600 rpm, but the torque would drop to 0.160N*m, reducing the robot's acceleration and ability to carry weight.

2.2
Structure/Body: Chassis, Wheels

Actuators: Motors

Sensors: Wheel Encoders, Sensors

Power: Battery

Control/Brain: Controller board

Communication/Interface: Motor driver

Dual Role: The wheels act as both structural support and actuators physically moving the robots.

Safety Consequence: The motor driver failure is the most dangerous. If a driver has an error, the motors will not be controllable, which means that the robot is out of control.

2.3
Universal Joint - Built from 2 joints intersecting at one point. It is described by two variables and is used with drive shafts.

Ball Joint - Built from 3 joints intersecting at one point. It is described by three variables and is commonly used in camera mounts.

3
3.1
a: 3(4-1-3)+3=3 needs 3 motors
b: 3(4-1-4)+4=1 needs 1 motor
c:  3(5-1-5)+5=2 needs 2 motor
d: 3(4-1-4)+4=1 needs 1 motor

3.2
links: 1 base+ 1 top plate + 12 leg halves = 14 links
joints: 6legs*3joints = 18 joints
freedoms: 6(2+1+3DOF) = 36 freedom
mobility: 6(14-1-18)+36=6

The result of mobility(6) matches the flight simulator's need to move a plane through surge, sway, heave and 3 rotations, including roll, pitch and yaw.

3.3
In a plane, it takes 2 coordinates (x,y) to fix a position and 1 angle for orientation, totaling 3 DOF. In space, it takes 3 coordinates (x, y, z) for position and 3 angles (roll, pitch, yaw) for orientation, totaling 6 DOF. Industrial arms need 6 joints to place a tool. A 7th joint gives redundancy, allowing the arm to choose among multiple shapes for the exact same hand pose. This is essential for tasks like reaching around obstacles with the elbow while keeping the tool perfectly stationary.   

4
4.1
(a) q = (90, -90)

x = cos(90) + cos(0) = 1.00 m
y = sin(90) + sin(0) = 1.00 m

Hand position: (1.00, 1.00) m

(b) q = (30, 60)

x = cos(30) + cos(90) = 0.866 m
y = sin(30) + sin(90) = 1.50 m

Hand position: (0.866, 1.50) m

General forward kinematics:

x = L1 cos(θ1) + L2 cos(θ1 + θ2)
y = L1 sin(θ1) + L2 sin(θ1 + θ2)

4.2
Planners normalise angles because angles such as 370° and 10° represent the same direction. Normalising prevents the planner from treating them as different positions.

Python function:

def normalise_angle(angle):
        result = (angle + 180) % 360 - 180
        if result == -180:
            return 180
        return result

Shortest rotation from 350° to 20°:

20 - 350 = -330°
Normalised result = 30°

The shortest rotation is 30° anticlockwise.

4.4
Each joint angle wraps on a circle. When both axes wrap, the 2D plot's left edge joins its right, and the top joins its bottom, forming a torus.Planning consequence: The shortest mathematical path may disappear off one edge of the map and reappear on the opposite side.Interpolation consequence: A naive straight line from 350 to 10 will force the physical arm to violently swing backward across 340 of space, rather than taking the safe 20 shortcut.

5.1
The robot's base, elbow, and hand form a triangle with sides L1, L2, and reach distance d. By the triangle inequality, the third side d is at most the sum of the others(d <= L1+L2>) and at least their difference(d>= |L1-L2|)

5.2
L1 = 2 m
L2 = 1 m
Target = (2.5, 0)

Using the law of cosines:

cos(θ2) = (x² + y² - L1² - L2²) / (2L1L2)

cos(θ2) = (2.5² - 2² - 1²) / (2 × 2 × 1)

cos(θ2) = 0.3125

θ2 = ±71.8°

Using inverse kinematics:

θ1 = atan2(y,x) - atan2(L2 sin(θ2), L1 + L2 cos(θ2))

Solution 1:
θ1 = -22.3°
θ2 = 71.8°

Solution 2:
θ1 = 22.3°
θ2 = -71.8°

Both solutions give approximately (2.50, 0) m when checked using forward kinematics.

5.3
The minimum reach happens when angle2 is as large as possible. With angle2 limited to 150 degrees, minimum distance is 1.24m. The inner workspace hole expands to 1.24 m, and the entire elbow down solution is lost, leaving only one valid IK solution per point.   

6.1
The forward speed is the average of the two wheel speeds:

v = (vR + vL) / 2

The turning rate is:

ω = (vR - vL) / b

Given:
b = 0.15 m
vL = 0.10 m/s
vR = 0.20 m/s

v = (0.20 + 0.10) / 2 = 0.150 m/s

ω = (0.20 - 0.10) / 0.15 = 0.667 rad/s

Turning radius:

R = v / ω

R = 0.150 / 0.667 = 0.225 m

6.2


ẋ = v cos(θ)
ẏ = v sin(θ)
ẋ sin(θ) - ẏ cos(θ) = 0
= v cos(θ)sin(θ) - v sin(θ)cos(θ)
= 0

A sideways velocity is perpendicular to the robot's heading, so it does not satisfy this constraint.

This happens because normal wheels can move forward and backward but cannot move sideways.


6.3

A train has a holonomic constraint because its position is restricted to its track. It cannot reach positions outside the track.

A differential drive robot has a nonholonomic constraint because its velocity is restricted, but it can still reach different positions through a sequence of movements.

For example, it can parallel park by moving forward, turning, reversing, and turning again. It can end up beside its starting position while facing the same direction.


6.4

Advantages of mecanum wheels:

- They allow sideways movement, making it easier to move into tight spaces.
- They allow movement in almost any direction without turning first.

Disadvantages:

- They lose more energy because of friction between the rollers and floor.
- They are more likely to slip, making odometry less accurate.

For a warehouse robot, I would choose mecanum wheels if it needs to move through narrow paths and dock precisely. Otherwise, differential drive is better for efficiency and reliability.


7.1

Proprioceptive sensors measure the robot itself, while exteroceptive sensors measure the outside environment.
Active sensors emit energy, while passive sensors only receive energy.
Wheel encoder: Proprioceptive and usually passive. It can give incorrect readings when the wheels slip.
Distance sensor: Exteroceptive and active. It can give incorrect readings when the surface is transparent or reflective.
IMU: Proprioceptive and passive. It can develop errors due to noise and sensor drift.

I do not yet have the robot kit in my house, so I can't really use the course robot as example.

7.2

(a) Distance error: 10 × 0.01 = 0.10 m

(b) Heading error: 10 × sin(1) = 0.175 m

The heading error produces a larger position error.

This shows that even a small heading error can cause significant drift over long distances.


7.3
Wheel odometry = 5.0 m, σ = 0.2 m
Distance sensor = 5.3 m, σ = 0.1 m
w1 = 1 / 0.2² = 25
w2 = 1 / 0.1² = 100
x = (25 × 5.0 + 100 × 5.3) / (25 + 100)
x = 5.24 m
σ = 1 / √125
σ = 0.0894 m
The result is closer to the distance sensor because it has a smaller uncertainty. Combining both sensors makes the estimate more certain.


8.1
Speed = 0.5 m/s
Sensor update rate = 10 Hz
Software delay = 0.1 s
Braking acceleration = 2 m/s²
Sensor waiting time:
1 / 10 = 0.1 s

Total reaction time:
0.1 + 0.1 = 0.2 s

Stopping distance:
d = vt + v² / (2a)
d = (0.5 × 0.2) + (0.5² / (2 × 2))
d = 0.10 + 0.0625
d = 0.163 m

I would recommend a safety threshold of around 0.25 m to provide extra room for sensor errors and changes in floor conditions.


8.2

Cutting motor power directly is safer because it does not depend on the ESP32 or its software working correctly.

Sending a signal to the ESP32 is easier to implement, but it may fail if the controller freezes or the software crashes.

I would use both methods together. The hardware emergency stop should directly disable motor power, while the ESP32 can also receive the signal and stop its software processes.


8.3
-Floor friction: The simulator may not accurately represent the real floor. This can be fixed by measuring friction and updating the simulation.

-Motor response: Real motors may have different speeds and delays. This can be fixed by measuring their performance and adding it to the simulation.

=Sensor noise: Real sensors may have inaccurate readings. This can be fixed by adding realistic sensor noise to the simulator.


9.1

A world model can be written as:
Predicted next state = f(current state, observations, action)

A world model learns its predictions from data, while a physics simulator uses rules created by humans.

A simulator can be wrong if its physics are not accurate A world model can be wrong if it encounters situations that were not included in its training data.


9.2

Prediction errors compound because each prediction becomes the starting point for the next prediction.

For example, if a model makes a small error in its first prediction, the second prediction uses an already incorrect state. This can make the error increase over time.

One solution is to regularly compare predictions with real sensor readings and update the model.


9.3

I would test the world model using real recordings from the delivery robot.

measurable criterias would be
-Collision accuracy: Measure how often the model correctly predicts collisions with walls and objects.
-Movement accuracy: Compare predicted robot positions with actual positions and calculate the average position error.

Real robot recordings would act as the reference. The model would receive the same starting conditions and actions, and its predictions would be compared with the recorded results.

10.3
Vectorised NumPy is faster because it performs calculations on entire arrays instead of using a Python loop for every reading.

11.1

R(θ) = [[cosθ, -sinθ], [sinθ, cosθ]]
RᵀR = I
This follows from cos²θ + sin²θ = 1.
It means rotation preserves lengths and distances.

det(R) = cos²θ + sin²θ = 1
This means rotation does not reflect or flip the object.

R(α)R(β) = R(α + β)
This follows from the angle addition identities for sine and cosine.
It means two rotations can be combined into one rotation by adding their angles.


11.2
T(x,y,θ) =
[[cosθ, -sinθ, x],
 [sinθ, cosθ, y],
 [0, 0, 1]]

The robot transform is:
T_world_robot = T(2, 1, 90°)

The LiDAR transform is:
T_robot_lidar = T(0.10, 0, 0°)

The complete transformation is:
T_world_lidar = T_world_robot × T_robot_lidar

The LiDAR is located at (2, 1.1) in the world frame.

Using the centroids from 10.2:
Obstacle 1: World position = (1.313, 2.081) m
Obstacle 2: World position = (2.000, -0.897) m
Obstacle 3: World position = (2.796, 1.030) m


11.3

The inverse transform is:
T⁻¹ = [[Rᵀ, -Rᵀt],
       [0, 0, 1]]

If:
Robot position = (2, 1)
Heading = 90°
World point = (3, 1)

(3, 1) - (2, 1) = (1, 0)
Robot frame position = (0, -1) m

The point is 1 m to the right of the robot.

12.1

(a) If main.cpp does not include motor.hpp, the compiler may not know what the Motor class is. This causes a compilation error.

(b) If motor.cpp is missing from the build, the compiler may succeed, but the linker cannot find the function definitions. This causes a linker error.

12.3

1. The problem is a memory leak because the program creates 1000 motors using new but never deletes them.
solution:
for (int i = 0; i < 1000; ++i) {
    Motor m(25, 26, 27);
    m.setSpeed(0.5);
}

2. unique_ptr cannot be copied because it allows only one owner.
solution:
auto a = std::make_unique<Motor>(25, 26, 27);
auto b = std::move(a);

1. The two shared_ptr objects create a circular reference. Neither object gets deleted because they keep each other's reference count above zero.

struct Node {
    std::weak_ptr<Node> peer;
};

Using weak_ptr prevents the circular reference from causing a memory leak.


13.1

An H-bridge uses four switches to control the direction of current through a motor.

For forward movement, one diagonal pair of switches is activated.

For reverse movement, the opposite diagonal pair is activated.

Shoot-through happens when the upper and lower switches on the same side are activated at the same time. This creates a direct path from power to ground.

Dead time is added to make sure one switch turns off before the other turns on. This prevents short circuits.


13.2

Given:

Battery voltage = 8.4 V
Required average voltage = 6 V

Duty cycle = V_average / V_supply

Duty cycle = 6 / 8.4

Duty cycle = 0.714 = 71.4%

As the battery drains, the duty cycle must increase to maintain the same average voltage.

A speed feedback loop uses encoder readings to measure actual speed and automatically adjusts the PWM duty cycle.


13.3

PWM is usually set around 20 kHz because it is above the normal human hearing range, reducing audible motor noise.

At 100 Hz, the motor may produce noticeable noise and vibrations.

At 1 MHz, switching losses become higher and the motor driver may not support the frequency.

20 kHz provides a reasonable balance between noise, efficiency and motor performance.


13.4

TB6612 truth table:

HL: Forward
LH: Reverse
LL: Stop (coast)
HH: Short brake

For stopping precisely on a line at 0.3 m/s, I would use short brake because it stops the motor more quickly.

Coasting allows the motor to slow down naturally, while braking actively slows it down.


14.1

The branch should be named assignment1.

Example commit messages:

1. Add forward kinematics calculations
2. Implement angle normalisation
3. Add collision detection
4. Build C-space grid
5. Implement BFS path planning
6. Add sensor data filtering
7. Implement coordinate transforms
8. Add unit tests

14.3
A PR description must include: scope/why, exact run commands, test results, and known limitations. Never merge your own PR before approval.

15.1
(a) Wheel speed:

3000 / 20 = 150 rpm

(b) Linear speed:

v = 2πr × rpm / 60

v = 2π × 0.05 × 150 / 60

v = 0.785 m/s

(c) Time to travel 5 m:

t = distance / speed

t = 5 / 0.785

t = 6.37 s


15.2

(a) Planar mechanism:

M = 3(N - 1 - J) + Σf

M = 3(6 - 1 - 7) + 7

M = 1 DOF

It needs 1 motor to control its movement.

(b) Spatial serial arm:

N = 7 + 1 = 8

M = 6(N - 1 - J) + Σf

M = 6(8 - 1 - 7) + 7

M = 7 DOF

It needs 7 motors. It is a redundant arm because it has more joints than the 6 needed to control a full 3D pose.


15.3
(a) Distance per tick:

Distance = 2πr / N

Distance = 2π × 40 / 1024

Distance = 0.245 mm

(b) Distance for 5000 ticks:

5000 × 0.2454 = 1227 mm

Distance = 1.23 m

(c) The encoder is proprioceptive because it measures the robot's own wheel movement.


15.4
(a) Forward speed:

v = (0.2 + 0.4) / 2

v = 0.300 m/s

(b) Turning rate:

ω = (0.4 - 0.2) / 0.30

ω = 0.667 rad/s

(c) Turning radius:

R = v / ω

R = 0.300 / 0.667

R = 0.450 m

(d) Time to turn 90°:

90° = π/2 radians

t = (π/2) / 0.667

t = 2.36 s

Arc length:

s = vt

s = 0.300 × 2.356

s = 0.707 m


15.5

x = L1 cos(θ1) + L2 cos(θ1 + θ2)

x = 0.5cos(30°) + 0.3cos(75°)

x = 0.511 m

y = L1 sin(θ1) + L2 sin(θ1 + θ2)

y = 0.5sin(30°) + 0.3sin(75°)

y = 0.540 m

Hand position = (0.511, 0.540) m


15.6
(a) Workspace radii:

Inner radius = |L1 - L2| = 0.200 m

Outer radius = L1 + L2 = 0.800 m

(b) Workspace area:

A = π(R_outer² - R_inner²)

A = π(0.8² - 0.2²)

A = 1.88 m²

(c) Reachability:

Point (0.7, 0.5):

d = √(0.7² + 0.5²)

d = 0.860 m

This point is unreachable because it is outside the maximum reach of 0.8 m.

Point (0.1, 0.15):

d = √(0.1² + 0.15²)

d = 0.180 m

This point is unreachable because it is inside the minimum reach of 0.2 m.


15.7
Using the law of cosines:

cos(θ2) = (1² + 1² - 1² - 1²) / 2

cos(θ2) = 0

θ2 = ±90°

Using inverse kinematics:

Solution 1:
θ1 = 0°
θ2 = 90°

Solution 2:
θ1 = 90°
θ2 = -90°

Verification:

Both solutions give the hand position (1, 1) m using forward kinematics.


15.8
(a) Transform the points into the world frame.

At 90°, the rotation changes (x, y) into (-y, x).

Point P = (1, 0)

Rotated P = (0, 1)

World P = (2, 4)

Point Q = (0.5, -0.5)

Rotated Q = (0.5, 0.5)

World Q = (2.5, 3.5)

(b) Landmark = (2, 1)

Subtract the robot position:

(2, 1) - (2, 3) = (0, -2)

Rotate by -90°:

Robot frame position = (-2, 0)

The landmark is 2 m behind the robot.


15.9
Weights:

w1 = 1 / 0.5² = 4

w2 = 1 / 0.3² = 11.11

Fused estimate:

x = (4 × 10.0 + 11.11 × 10.6) / (4 + 11.11)

x = 10.44 m

Fused standard deviation:

σ = 1 / √15.11

σ = 0.257 m

The answer is closer to odometry because it has a smaller uncertainty and therefore receives more weight.


15.10

(a) 1° error over 20 m:

Drift = 20 × sin(1°)

Drift = 0.349 m

(b) 2° error over 50 m:

Drift = 50 × sin(2°)

Drift = 1.75 m

This shows that even small heading errors can cause large position errors over long distances. Dead reckoning becomes less accurate as errors build up.


15.11
(a) Stopping distance:

d = vt + v² / (2a)

d = (1.2 × 0.2) + (1.2² / (2 × 2))

d = 0.24 + 0.36

d = 0.600 m

(b) Required sensor range:

0.600 + 0.200 = 0.800 m

The sensor must detect obstacles at least 0.800 m away.


15.12

(a) 2-joint arm:

Cells = 360²

Cells = 129,600

(b) 6-joint arm:

Cells = 360⁶

Cells = 2.18 × 10¹⁵

(c) Time required:

Time = 2.18 × 10¹⁵ / 10⁹

Time = 2.18 × 10⁶ seconds

Time ≈ 25.2 days

This shows why filling the entire grid becomes impractical for arms with many joints.

RRT uses random sampling instead of checking every possible cell, making it much faster for high-dimensional problems.


16.1

(a) A differential-drive robot cannot move directly sideways because its wheels cannot roll in that direction without slipping. This is caused by the nonholonomic constraint.

(b) A possible movement sequence:

1. Turn 90° to the left.
2. Drive forward 0.3 m.
3. Turn 90° to the right.

The robot will now be 0.3 m to the left of its original position while facing the original direction.

(c) Mecanum wheels would allow direct sideways movement, making docking easier. However, they are more expensive and can have more wheel slip.


16.2

(a) Stopping distance:
d = vt + v² / (2a)
d = (1.0 × 0.25) + (1.0² / (2 × 1.5))
d = 0.25 + 0.333
d = 0.583 m

The robot cannot stop in time because 0.583 m is greater than 0.5 m.

(b) Maximum safe speed:
0.25v + v² / 3 = 0.5
v = 0.906 m/s

The maximum speed is approximately 0.906 m/s.

(c) I would add:
1. LiDAR: Detects obstacles and measures their distance and position, but may have trouble with transparent objects.
2. Ultrasonic sensors: Detect nearby objects using sound waves and can cover areas outside the LiDAR scan plane.

Using both sensors provides better obstacle detection.


16.3
Minimum reach:
r_min = |0.6 - 0.4| = 0.2 m

Maximum reach:
r_max = 0.6 + 0.4 = 1.0 m

(a) Bin A = 1.1 m
Unreachable because it is farther than the maximum reach of 1.0 m.
Bin B = 0.15 m
Unreachable because it is closer than the minimum reach of 0.2 m.

(b) Possible fixes:
Bin A: Move the bin closer to the robot or move the robot closer to the bin.
Bin B: Move the bin farther away from the base or reposition the robot.

(c) The pillar creates blocked areas in C-space. These represent joint angles where the arm would collide with the pillar.
C-space makes planning easier because the entire arm can be represented as one point using its joint angles.


16.4
(a) Sideways drift:
Drift = 50 × sin(2°) = 1.75 m

(b) Available space on each side:
Clearance = (3 - 1) / 2
Clearance = 1.0 m

Since the drift is 1.75 m, the robot will hit the wall.
It reaches the 1.0 m clearance limit after approximately:

Distance = 1 / sin(2°) = 28.6 m

(c) I would use:

1. LiDAR to measure the robot's distance from the tunnel walls.
2. IMU to measure changes in the robot's heading.
3. Wheel encoders to estimate how far the robot has travelled.

These sensors can be combined with odometry to regularly correct the robot's estimated position and reduce drift.


16.5

(a) Four possible physical causes:

1. Different floor friction between the simulation and real floor.
2. Motor differences or uneven motor performance.
3. Battery voltage affecting motor speed.
4. Delays in the real control system.

(b) I would run the same 90° turn multiple times while changing one factor at a time.
For example, I would test different battery levels and floor surfaces while recording the actual turning angle.
This would help identify which factor causes the largest difference.

(c) A better digital twin would include more accurate physical properties, such as friction, motor performance and battery voltage.
A world model could also learn from real robot data to make more accurate predictions.


16.6

(a) The most likely problem is that one motor is physically mounted in the opposite direction.
Even though both drivers receive the forward command, one wheel turns in the opposite direction because of its mounting orientation.

(b) Two possible fixes:
Hardware: Reverse the motor's electrical connections so that it turns in the correct direction.
Software: Reverse the direction command for one motor by switching its input pin pattern from HL to LH.

(c) I would choose the software fix because it is easier to document and repeat when other students rebuild the robot.

