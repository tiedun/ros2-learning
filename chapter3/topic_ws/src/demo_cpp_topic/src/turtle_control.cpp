#include <geometry_msgs/msg/twist.hpp>
#include <rclcpp/rclcpp.hpp>
#include <turtlesim/msg/pose.hpp>
#include <cmath>

class TurtleController : public rclcpp::Node
{
public:
  TurtleController()
  : Node("turtle_controller")
  {
    velocity_publisher_ = this->create_publisher<geometry_msgs::msg::Twist>("/turtle1/cmd_vel", 10);
    pose_subscription_ = this->create_subscription<turtlesim::msg::Pose>(
      "/turtle1/pose", 10, std::bind(
        &TurtleController::on_pose_received_, this, std::placeholders::_1
      )
    );
  }

private:
  double normalize_angle(double angle)
  {
    if (angle > M_PI) {
      angle -= 2.0 * M_PI;
    }
    if (angle < -M_PI) {
      angle += 2.0 * M_PI;
    }
    return angle;
  }

  void on_pose_received_(const turtlesim::msg::Pose::SharedPtr pose)
  {
    // TODO: 收到位置计算误差，发布速度指令
    auto message = geometry_msgs::msg::Twist();

    // 1. 记录当前位置
    double current_x = pose->x;
    double current_y = pose->y;
    RCLCPP_INFO(this->get_logger(), " 当前位置： (x=%f,y=%f)", current_x, current_y);

    // 计算与目标之间的距离，以及与当前海归朝向的角度差
    double distance =
      std::sqrt(
      (this->target_x_ - current_x) * (this->target_x_ - current_x) +
      (target_y_ - current_y) * (target_y_ - current_y));
    // double target_angle = std::atan2((target_y_ - current_y), (target_x_ - current_x));
    // double angle_error = normalize_angle(target_angle - pose->theta);
    double target_angle = std::atan2((target_y_ - current_y), (target_x_ - current_x)) - pose->theta;
    double angle_error = target_angle;

    RCLCPP_INFO(this->get_logger(), "distance： %f, angle_error：%f", distance, angle_error);

    // 控制策略
    if (distance > 0.02) {
      if (std::fabs(angle_error) > 0.02) {
        // message.angular.z = angular_k_ * angle_error;
        message.angular.z = angular_k_ * angle_error;
      } else {
        // 通过比例控制器计算输出速度
        message.linear.x = k_ * distance;
      }
    }

    // 4. 限制最大值并发布消息
    if (message.linear.x > max_speed_) {
      message.linear.x = max_speed_;
    }
    if (message.angular.z > max_angular_speed_) {
      message.angular.z = max_angular_speed_;
    }
    if (message.angular.z < -max_angular_speed_) {
      message.angular.z = -max_angular_speed_;
    }
    velocity_publisher_->publish(message);
  }

  rclcpp::Subscription<turtlesim::msg::Pose>::SharedPtr pose_subscription_;
  rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr velocity_publisher_;
  double target_x_{5.0};
  double target_y_{3.0};
  double k_{1.0};
  double angular_k_{2.0};
  double max_speed_{3.0};
  double max_angular_speed_{2.0};
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  auto node = std::make_shared<TurtleController>();
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}
