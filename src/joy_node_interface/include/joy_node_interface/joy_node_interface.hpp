#include <iostream>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "sensor_msgs/msg/joy.hpp"
#include <std_msgs/msg/float64_multi_array.hpp>

class CommandInterface : public rclcpp::Node
{
public:
  CommandInterface();
private:
  void joyCallback(const sensor_msgs::msg::Joy & joy_cmd);
  void timerCallback();

  // pub
  rclcpp::Publisher<std_msgs::msg::Float64MultiArray>::SharedPtr ee_vel_pub_;


  // sub
  rclcpp::Subscription<sensor_msgs::msg::Joy>::SharedPtr joy_sub_;


  // timer
  rclcpp::TimerBase::SharedPtr timer_;

  sensor_msgs::msg::Joy input_joy_cmd;

};