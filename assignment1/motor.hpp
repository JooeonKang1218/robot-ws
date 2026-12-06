#include <algorithm>

class Motor {
private:
    int pin1, pin2, pwm;
public:
    Motor(int p1, int p2, int p) : pin1(p1), pin2(p2), pwm(p) {}
    ~Motor() { setSpeed(0); }
    
    void setSpeed(float speed) {
        speed = std::clamp(speed, -1.0f, 1.0f);
        // hardware specific PWM write here
    }
};
