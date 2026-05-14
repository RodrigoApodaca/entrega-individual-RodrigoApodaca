#!/usr/bin/env python3

# José Rodrigo Apodaca Álvarez 178261
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose 
import math

class TurtleControllerMetrics(Node):
    def __init__(self):
        super().__init__('turtle_controller_metrics')
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.pose_subscription = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.timer = self.create_timer(0.1, self.control_loop)

        # META
        self.goal_x, self.goal_y = 8.0, 8.0
        self.goal_theta = 1.57
        
        # GANANCIAS
        # CASO A: 0.2, 1.0 | CASO B: 0.5, 2.5 | CASO C: 1.0, 4.5
        # CASO D: 2.0, 8.0 | CASO E: 4.0, 15.0
        self.kp_linear = 0.2   
        self.kp_angular = 1.0  
        
        # Variables de estado
        self.current_pose = None
        self.prev_pose = None
        self.init_pose = None
        self.start_clock = None
        self.goal_reached = False

        # Métricas
        self.metrics = {
            "dist_recorrida": 0.0,
            "error_max": 0.0,
            "vel_max": 0.0,
            "oscilaciones": 0,
            "prev_angular_vel": 0.0,
            "suma_errores": 0.0,
            "num_muestras": 0
        }

    def pose_callback(self, msg):
        if self.init_pose is None:
            self.init_pose = msg
            self.start_clock = self.get_clock().now()
            self.get_logger().info("¡Trayectoria iniciada!")
        
        if self.prev_pose is not None:
            diff = math.sqrt((msg.x - self.prev_pose.x)**2 + (msg.y - self.prev_pose.y)**2)
            self.metrics["dist_recorrida"] += diff
            
        self.current_pose = msg
        self.prev_pose = msg

    def control_loop(self):
        if self.current_pose is None: return

        curr_x, curr_y, curr_theta = self.current_pose.x, self.current_pose.y, self.current_pose.theta
        error_x, error_y = self.goal_x - curr_x, self.goal_y - curr_y
        dist_error = math.sqrt(error_x**2 + error_y**2)

        if not self.goal_reached:
            self.metrics["suma_errores"] += dist_error
            self.metrics["num_muestras"] += 1
            if dist_error > self.metrics["error_max"]:
                self.metrics["error_max"] = dist_error

        msg = Twist()

        if dist_error > 0.1:
            angle_to_goal = math.atan2(error_y, error_x)
            angle_error = math.atan2(math.sin(angle_to_goal - curr_theta), math.cos(angle_to_goal - curr_theta))
            msg.linear.x = self.kp_linear * dist_error
            msg.angular.z = self.kp_angular * angle_error
        else:
            final_angle_error = math.atan2(math.sin(self.goal_theta - curr_theta), math.cos(self.goal_theta - curr_theta))
            if abs(final_angle_error) > 0.01:
                msg.linear.x = 0.0
                msg.angular.z = self.kp_angular * final_angle_error
            else:
                msg.linear.x, msg.angular.z = 0.0, 0.0
                if not self.goal_reached:
                    self.finish_experiment()
                    self.goal_reached = True

        if abs(msg.linear.x) > self.metrics["vel_max"]:
            self.metrics["vel_max"] = abs(msg.linear.x)
        
        if (msg.angular.z * self.metrics["prev_angular_vel"]) < -0.01:
            self.metrics["oscilaciones"] += 1
        self.metrics["prev_angular_vel"] = msg.angular.z

        self.publisher_.publish(msg)

    def finish_experiment(self):
        end_time = self.get_clock().now()
        total_time = (end_time - self.start_clock).nanoseconds / 1e9
        error_ini = math.sqrt((self.goal_x - self.init_pose.x)**2 + (self.goal_y - self.init_pose.y)**2)
        error_fin = math.sqrt((self.goal_x - self.current_pose.x)**2 + (self.goal_y - self.current_pose.y)**2)
        error_prom = self.metrics["suma_errores"] / self.metrics["num_muestras"] if self.metrics["num_muestras"] > 0 else 0.0
        
        print("\n" + "="*45)
        print("         MÉTRICAS DE DESEMPEÑO")
        print(f"Configuración: Kp_L={self.kp_linear}, Kp_A={self.kp_angular}")
        print("-" * 45)
        print(f"Error inicial:       {error_ini:.2f}")
        print(f"Error final:         {error_fin:.4f}")
        print(f"Tiempo de llegada:   {total_time:.2f} s")
        print(f"Distancia recorrida: {self.metrics['dist_recorrida']:.2f}")
        print(f"Error máximo:        {self.metrics['error_max']:.2f}")
        print(f"Error promedio:      {error_prom:.2f}")
        print(f"Oscilaciones:        {self.metrics['oscilaciones']}")
        print(f"Velocidad máxima:    {self.metrics['vel_max']:.2f}")
        print("="*45 + "\n")

def main():
    rclpy.init()
    node = TurtleControllerMetrics()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt: pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()