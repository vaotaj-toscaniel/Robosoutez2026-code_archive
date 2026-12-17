import brian.sensors as sensors
from brian.motors import NXTMotor, MotorPort
from time import sleep

L_motor = NXTMotor(MotorPort.B)
R_motor = NXTMotor(MotorPort.C)
L_motor.wait_until_ready()
R_motor.wait_until_ready()

GS = sensors.EV3.GyroSensorEV3(sensors.SensorPort.S2)
GS.set_mode(GS.Mode.ANGLE)
GS.wait_until_ready()
sleep(0.5)

WHEEL_CIRCUMFERENCE = 176.0  # Obvod kola v mm

def stop_all_motors():
    L_motor.brake()
    R_motor.brake()

def turn_by_angle(deg):
    goal_angle = GS.angle() + deg
    kp = 2.5          # Síla zpomalování (čím vyšší, tím rychlejší otáčení)
    min_speed = 40    # Minimální rychlost, aby se motory nezastavily před cílem
    max_speed = 200   # Maximální rychlost otáčení

    while True:
        error = goal_angle - GS.angle()
        
        # Ukončení, jakmile jsme na cílovém úhlu (nebo ho těsně překročíme)
        if (deg > 0 and error <= 0) or (deg < 0 and error >= 0):
            break

        # Výpočet rychlosti úměrné zbývajícímu úhlu
        speed = error * kp

        # Omezení minimální a maximální rychlosti
        if speed > 0:
            speed = max(min_speed, min(max_speed, speed))
        else:
            speed = min(-min_speed, max(-max_speed, speed))

        L_motor.run_at_speed(int(speed))
        R_motor.run_at_speed(int(-speed))
        sleep(0.005) # Kontrola 200x za sekundu místo 10x

    stop_all_motors()

def drive_distance(distance_mm, base_speed=250):
    # Vynulování čítačů otáček u obou motorů
    L_motor.reset_angle(0)
    R_motor.reset_angle(0)
    
    # Výpočet cílového natočení motorů ve stupních
    target_deg = (distance_mm / WHEEL_CIRCUMFERENCE) * 360.0
    
    # Uložení počátečního směru pro jízdu rovně
    start_heading = GS.angle()
    
    kp_dist = 1.5    # Plynulé zpomalování před cílem
    kp_gyro = 3.0    # Síla korekce směru (aby robot neuhýbal)
    min_speed = 50   # Minimální rychlost před zastavením

    while True:
        # Průměrná ujetá dráha obou kol ve stupních
        current_deg = (L_motor.current_angle() + R_motor.current_angle()) / 2.0
        error_deg = target_deg - current_deg
        
        # Ukončení po dosažení vzdálenosti
        if (distance_mm > 0 and error_deg <= 0) or (distance_mm < 0 and error_deg >= 0):
            break

        # Výpočet základní rychlosti (zpomalování ke konci trasy)
        speed = error_deg * kp_dist
        if speed > 0:
            speed = max(min_speed, min(base_speed, speed))
        else:
            speed = min(-min_speed, max(-base_speed, speed))

        # Korekce odchylky ze směru pomocí gyroskopu
        heading_error = start_heading - GS.angle()
        steer = heading_error * kp_gyro

        # Aplikace rychlosti s korekcí směru
        L_motor.run_at_speed(int(speed + steer))
        R_motor.run_at_speed(int(speed - steer))
        
        sleep(0.005)

    stop_all_motors()
    
    
def drive():
    drive_distance(370)
    sleep(0.5)
    turn_by_angle(90)
    sleep(0.5)
    drive_distance(480)
    sleep(0.5)
    drive_distance(-480)
    sleep(0.5)
    turn_by_angle(-90)
    sleep(0.5)
    drive_distance(540)
    sleep(0.5)
    turn_by_angle(135)
    sleep(0.5)
    drive_distance(600)
    sleep(0.5)
    drive_distance(-600)
    sleep(0.5)
    turn_by_angle(-135)
    sleep(0.5)
    
drive()