"""Propeller RPM, tip speed, pitch speed and thrust estimates."""
import math
RHO=1.225

def rpm(kv, voltage, throttle=1.0, load_factor=0.82):
    return kv*voltage*throttle*load_factor

def tip_speed_ms(rpm_val, diameter_in):
    return math.pi*(diameter_in*0.0254)*rpm_val/60

def pitch_speed_kmh(rpm_val, pitch_in):
    return rpm_val*pitch_in*0.0254*60/1000

def static_thrust_n(rpm_val, diameter_in, ct=0.11):
    d=diameter_in*0.0254; n=rpm_val/60
    return ct*RHO*n**2*d**4

def main():
    print("DroneLab Propeller RPM Estimator"); print("="*72)
    setups=[("5x4.3 tri-blade",5,4.3,1750,6),("7x4 bi-blade",7,4.0,1300,6),
            ("10x4.5",10,4.5,920,4),("15x5.5",15,5.5,380,6),("22x7.2",22,7.2,170,12)]
    for name,d,p,kv,cells in setups:
        v=cells*4.2; r=rpm(kv,v); ts=tip_speed_ms(r,d)
        print(f"{name:<16} {kv:>4} KV {cells:>2}S | {r:>6.0f} RPM | tip {ts:5.0f} m/s "
              f"(Mach {ts/343:.2f}) | pitch speed {pitch_speed_kmh(r,p):5.0f} km/h "
              f"| thrust ~{static_thrust_n(r,d):5.1f} N/motor")
    print("\nThrottle sweep (1750 KV, 6S, 5-inch):")
    for th in (0.3,0.5,0.7,1.0):
        r=rpm(1750,25.2,th)
        print(f"  {int(th*100):>3}% -> {r:>6.0f} RPM, thrust ~{static_thrust_n(r,5):.1f} N")

if __name__ == "__main__":
    main()
